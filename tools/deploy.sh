#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
ARTIFACT_DIR="$ROOT_DIR/.artifacts"

load_dotenv() {
  if [ -f "$ROOT_DIR/.env" ]; then
    set -a
    # shellcheck disable=SC1090
    . "$ROOT_DIR/.env"
    set +a
  fi
}

load_dotenv

HOST="${DEPLOY_HOST:-}"
USER="${DEPLOY_USER:-root}"
API_PATH="${DEPLOY_API_PATH:-/var/www/kanzhong-douyin/dui/backend/dui-api}"
H5_PATH="${DEPLOY_H5_PATH:-/var/www/kanzhong-douyin/dui}"
SERVICE_NAME="${DEPLOY_SERVICE_NAME:-kanzhong-dui-api.service}"
REMOTE_BASE="${DEPLOY_REMOTE_BASE:-/var/www/kanzhong-douyin/dui}"
BACKUP_DIR="${DEPLOY_BACKUP_DIR:-${REMOTE_BASE}/.deploy_backups}"
HEALTH_URL="${DEPLOY_HEALTH_URL:-http://127.0.0.1:8118/api/health}"

print_usage() {
  cat <<'USAGE'
Usage: ./tools/deploy.sh [--host host] [--user user] [--h5 | --backend | --all]
       [--artifact-dir path] [--skip-release]
       [--rollback --stamp <YYYYMMDDHHMMSS>]

Environment overrides:
  DEPLOY_HOST              目标服务器 IP/域名
  DEPLOY_USER              ssh 登录用户，默认 root
  DEPLOY_API_PATH          服务器端后端路径
  DEPLOY_H5_PATH           服务器端 H5 路径
  DEPLOY_REMOTE_BASE       服务器端项目根目录（默认 /var/www/kanzhong-douyin/dui）
  DEPLOY_SERVICE_NAME      systemd 服务名，默认 kanzhong-dui-api.service
  DEPLOY_HEALTH_URL        部署后健康检查 URL

Examples:
  DEPLOY_HOST=server.example.com ./tools/deploy.sh --all --skip-release
  ./tools/deploy.sh --host server.example.com --backend
  ./tools/deploy.sh --host server.example.com --rollback --stamp 20260220093015
  ./tools/deploy.sh --host server.example.com --rollback --all --stamp 20260220093015
  ./tools/deploy.sh --host server.example.com --rollback --all
USAGE
}

need_command() {
  command -v "$1" >/dev/null 2>&1 || {
    echo "[deploy] missing command: $1"
    exit 1
  }
}

find_latest_artifact() {
  local pattern="$1"
  ls -1t "$ARTIFACT_DIR"/$pattern 2>/dev/null | head -n 1 || true
}

run_remote() {
  ssh "$USER@$HOST" "$1"
}

if [ "$#" -eq 0 ]; then
  print_usage
  exit 1
fi

scope="all"
skip_release="false"
rollback="false"
rollback_stamp=""

while [ "$#" -gt 0 ]; do
  case "${1:-}" in
    --host)
      HOST="${2:-}"
      shift 2
      ;;
    --user)
      USER="${2:-}"
      shift 2
      ;;
    --h5)
      scope="h5"
      shift
      ;;
    --backend)
      scope="backend"
      shift
      ;;
    --all)
      scope="all"
      shift
      ;;
    --artifact-dir)
      ARTIFACT_DIR="${2:-}"
      shift 2
      ;;
    --skip-release)
      skip_release="true"
      shift
      ;;
    --rollback)
      rollback="true"
      shift
      ;;
    --stamp)
      rollback_stamp="${2:-}"
      shift 2
      ;;
    -h|--help)
      print_usage
      exit 0
      ;;
    *)
      echo "[deploy] unknown argument: ${1}"
      print_usage
      exit 1
      ;;
  esac
done

if [ -z "$HOST" ]; then
  echo "[deploy] DEPLOY_HOST is required (or use --host)"
  exit 1
fi

need_command ssh
need_command scp
need_command unzip

mkdir -p "$ARTIFACT_DIR"

if [ "$rollback" = "true" ] && [ "$rollback_stamp" = "" ]; then
  echo "[deploy] rollback mode: no stamp provided, listing backups:"
  run_remote "ls -1 '$BACKUP_DIR' 2>/dev/null || true"
  exit 0
fi

if [ "$rollback" != "true" ] && [ "$skip_release" != "true" ]; then
  "$ROOT_DIR/tools/ops.sh" release
fi

h5_artifact="$(find_latest_artifact 'kanzhong-uniapp-h5-*.zip')"
backend_artifact="$(find_latest_artifact 'kanzhong-dui-api-*.zip')"

if [ "$rollback" = "true" ]; then
  run_remote "if [ ! -d '$BACKUP_DIR/$rollback_stamp' ]; then echo \"rollback failed: backup $rollback_stamp not found\"; exit 1; fi"

  if [ "$scope" = "backend" ] || [ "$scope" = "all" ]; then
    echo "[deploy] rollback backend: $rollback_stamp"
    run_remote "[ -d '$BACKUP_DIR/$rollback_stamp/api' ] && mkdir -p '$BACKUP_DIR/$rollback_stamp/api'" 
    run_remote "rm -rf '$API_PATH/src' '$API_PATH/scripts' '$API_PATH/package.json' '$API_PATH/package-lock.json' '$API_PATH/node_modules' 2>/dev/null || true"
    run_remote "[ -d '$BACKUP_DIR/$rollback_stamp/api/src' ] && cp -a '$BACKUP_DIR/$rollback_stamp/api/src' '$API_PATH'/ || true"
    run_remote "[ -d '$BACKUP_DIR/$rollback_stamp/api/scripts' ] && cp -a '$BACKUP_DIR/$rollback_stamp/api/scripts' '$API_PATH'/ || true"
    run_remote "if [ -f '$BACKUP_DIR/$rollback_stamp/api/package.json' ]; then cp -a '$BACKUP_DIR/$rollback_stamp/api/package.json' '$API_PATH'/; fi"
    run_remote "if [ -f '$BACKUP_DIR/$rollback_stamp/api/package-lock.json' ]; then cp -a '$BACKUP_DIR/$rollback_stamp/api/package-lock.json' '$API_PATH'/; fi"
  fi

  if [ "$scope" = "h5" ] || [ "$scope" = "all" ]; then
    echo "[deploy] rollback h5: $rollback_stamp"
    run_remote "if [ -d '$H5_PATH' ]; then find '$H5_PATH' -mindepth 1 -maxdepth 1 -exec rm -rf {} +; fi"
    run_remote "if [ -d '$BACKUP_DIR/$rollback_stamp/h5' ]; then mkdir -p '$H5_PATH'; cp -a '$BACKUP_DIR/$rollback_stamp/h5/.' '$H5_PATH/'; fi"
  fi

  if [ "$scope" = "backend" ] || [ "$scope" = "all" ]; then
    run_remote "cd '$API_PATH' && if [ -f package-lock.json ]; then npm ci --omit=dev; fi || true"
    run_remote "if command -v systemctl >/dev/null 2>&1; then systemctl restart '$SERVICE_NAME' || true; fi"
  fi

  if [ "$scope" = "backend" ] || [ "$scope" = "all" ]; then
    remote_health_url="$(printf '%s' "$HEALTH_URL")"
    if command -v curl >/dev/null 2>&1; then
      run_remote "if command -v curl >/dev/null 2>&1; then curl -fsS '$remote_health_url' >/dev/null && echo '[deploy] remote health check ok' || echo '[deploy] remote health check failed'; fi"
    fi
  fi

  echo "[deploy] rollback done: scope=$scope stamp=$rollback_stamp host=$HOST"
  exit 0
fi

if [ "$scope" = "h5" ] && [ -z "$h5_artifact" ]; then
  echo "[deploy] h5 artifact not found in $ARTIFACT_DIR"
  exit 1
fi

if [ "$scope" = "backend" ] && [ -z "$backend_artifact" ]; then
  echo "[deploy] backend artifact not found in $ARTIFACT_DIR"
  exit 1
fi

if [ "$scope" = "all" ] && ( [ -z "$h5_artifact" ] || [ -z "$backend_artifact" ] ); then
  echo "[deploy] release artifacts incomplete. h5=$h5_artifact backend=$backend_artifact"
  exit 1
fi

remote_tmp="/tmp/kanzhong-deploy-$(date +%s)"
ssh "$USER@$HOST" "mkdir -p \"$remote_tmp\" \"$API_PATH\" \"$H5_PATH\" \"$BACKUP_DIR\""

stamp="$(date +%Y%m%d%H%M%S)"
if [ "$scope" = "all" ] || [ "$scope" = "backend" ]; then
  run_remote "mkdir -p '$BACKUP_DIR/$stamp/api' && \
    if [ -d '$API_PATH/src' ]; then cp -a '$API_PATH/src' '$BACKUP_DIR/$stamp/api/'; fi && \
    if [ -d '$API_PATH/scripts' ]; then cp -a '$API_PATH/scripts' '$BACKUP_DIR/$stamp/api/'; fi && \
    if [ -f '$API_PATH/package.json' ]; then cp -a '$API_PATH/package.json' '$BACKUP_DIR/$stamp/api/'; fi && \
    if [ -f '$API_PATH/package-lock.json' ]; then cp -a '$API_PATH/package-lock.json' '$BACKUP_DIR/$stamp/api/'; fi"
fi
if [ "$scope" = "all" ] || [ "$scope" = "h5" ]; then
  run_remote "mkdir -p '$BACKUP_DIR/$stamp/h5' && [ -d '$H5_PATH' ] && find '$H5_PATH' -mindepth 1 -maxdepth 1 ! -name backend ! -name .deploy_backups -exec cp -a {} '$BACKUP_DIR/$stamp/h5/' \\; || true"
fi

if [ "$scope" = "backend" ] || [ "$scope" = "all" ]; then
  echo "[deploy] upload backend artifact: $backend_artifact"
  scp "$backend_artifact" "$USER@$HOST:$remote_tmp/backend.zip"
  run_remote "unzip -oq '$remote_tmp/backend.zip' -d '$remote_tmp/backend' && \
    if [ -d '$remote_tmp/backend/src' ]; then cp -a '$remote_tmp/backend/src' '$API_PATH'/; fi && \
    if [ -d '$remote_tmp/backend/scripts' ]; then cp -a '$remote_tmp/backend/scripts' '$API_PATH'/; fi && \
    if [ -f '$remote_tmp/backend/package.json' ]; then cp -a '$remote_tmp/backend/package.json' '$API_PATH'/; fi && \
    if [ -f '$remote_tmp/backend/package-lock.json' ]; then cp -a '$remote_tmp/backend/package-lock.json' '$API_PATH'/; fi"
fi

if [ "$scope" = "h5" ] || [ "$scope" = "all" ]; then
  echo "[deploy] upload h5 artifact: $h5_artifact"
  scp "$h5_artifact" "$USER@$HOST:$remote_tmp/h5.zip"
  run_remote "unzip -oq '$remote_tmp/h5.zip' -d '$remote_tmp/h5' && \
    mkdir -p '$H5_PATH' && find '$H5_PATH' -mindepth 1 -maxdepth 1 ! -name backend ! -name .deploy_backups -exec rm -rf {} + && \
    cp -a '$remote_tmp/h5/.' '$H5_PATH/'"
fi

if [ "$scope" = "backend" ] || [ "$scope" = "all" ]; then
  run_remote "cd '$API_PATH' && if [ -f package-lock.json ]; then npm ci --omit=dev; fi || true; if command -v systemctl >/dev/null 2>&1; then systemctl restart '$SERVICE_NAME' || true; fi"
fi

run_remote "rm -rf '$remote_tmp'"
run_remote "if command -v systemctl >/dev/null 2>&1; then systemctl is-active '$SERVICE_NAME' || true; fi"

if [ "$scope" = "backend" ] || [ "$scope" = "all" ]; then
  remote_health_url="$(printf '%s' "$HEALTH_URL")"
  echo "[deploy] checking health: $remote_health_url"
  if command -v curl >/dev/null 2>&1; then
    run_remote "curl -fsS '$remote_health_url' >/dev/null && echo '[deploy] remote health check ok' || echo '[deploy] remote health check failed'"
  fi
fi

echo "[deploy] done: scope=$scope host=$HOST"
