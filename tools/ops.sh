#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
BACKEND_DIR="$ROOT_DIR/backend/dui-api"
FRONTEND_DIR="$ROOT_DIR/outputs/kanzhong-uniapp"
LOG_DIR="$ROOT_DIR/logs"
ARTIFACT_DIR="$ROOT_DIR/.artifacts"
BACKEND_ENV="$BACKEND_DIR/.env"
FRONTEND_ENV="$FRONTEND_DIR/.env"
BACKEND_ENV_EXAMPLE="$BACKEND_DIR/.env.example"
FRONTEND_ENV_EXAMPLE="$FRONTEND_DIR/.env.example"
BACKEND_PID_FILE="$LOG_DIR/backend.pid"
H5_PID_FILE="$LOG_DIR/h5.pid"
STARTUP_TIMEOUT_SECONDS=20

ensure_env() {
  if [ ! -f "$BACKEND_ENV" ]; then
    cp "$BACKEND_ENV_EXAMPLE" "$BACKEND_ENV"
    echo "[ops] backend .env created from example"
  fi
  if [ ! -f "$FRONTEND_ENV" ]; then
    cp "$FRONTEND_ENV_EXAMPLE" "$FRONTEND_ENV"
    echo "[ops] frontend .env created from example"
  fi

  sync_from_root_env
}

load_root_env() {
  # shellcheck disable=SC1090
  if [ -f "$ROOT_DIR/.env" ]; then
    set -a
    . "$ROOT_DIR/.env"
    set +a
  fi
}

is_placeholder() {
  case "$1" in
    '' | replace-with-* | your-db-password)
      return 0
      ;;
    *)
      return 1
      ;;
  esac
}

upsert_env_value() {
  local file="$1"
  local key="$2"
  local value="$3"

  if [ -z "$value" ]; then
    return
  fi

  local current=""
  current="$(read_env_value "$file" "$key")"
  if is_placeholder "$current"; then
    local temp_file="${file}.tmp"
    awk -v key="$key" -v value="$value" '
      {
        if ($0 ~ ("^" key "=")) {
          if (!printed) {
            print key "=" value
            printed = 1
            next
          }
          next
        }
        print
      }
      END {
        if (!printed) print key "=" value
      }
    ' "$file" > "$temp_file"
    mv "$temp_file" "$file"
  fi
}

sync_from_root_env() {
  load_root_env

  upsert_env_value "$BACKEND_ENV" DB_HOST "$DB_HOST"
  upsert_env_value "$BACKEND_ENV" DB_NAME "$DB_NAME"
  upsert_env_value "$BACKEND_ENV" DB_USER "$DB_USER"
  upsert_env_value "$BACKEND_ENV" DB_PASSWORD "$DB_PASSWORD"
  upsert_env_value "$BACKEND_ENV" DB_PORT "${DB_PORT:-3306}"
  upsert_env_value "$BACKEND_ENV" HEALTH_HOST "${HEALTH_HOST:-127.0.0.1}"
  upsert_env_value "$BACKEND_ENV" DEFAULT_ADMIN_USERNAME "${DEFAULT_ADMIN_USERNAME:-}"
  upsert_env_value "$BACKEND_ENV" DEFAULT_ADMIN_PASSWORD "${DEFAULT_ADMIN_PASSWORD:-}"
  upsert_env_value "$BACKEND_ENV" DEFAULT_CAPTAIN_USERNAME "${DEFAULT_CAPTAIN_USERNAME:-}"
  upsert_env_value "$BACKEND_ENV" DEFAULT_CAPTAIN_PASSWORD "${DEFAULT_CAPTAIN_PASSWORD:-}"
  upsert_env_value "$BACKEND_ENV" DEFAULT_MEMBER_USERNAME "${DEFAULT_MEMBER_USERNAME:-}"
  upsert_env_value "$BACKEND_ENV" DEFAULT_MEMBER_PASSWORD "${DEFAULT_MEMBER_PASSWORD:-}"

  upsert_env_value "$FRONTEND_ENV" VITE_DUI_API_BASE "$VITE_DUI_API_BASE"
  upsert_env_value "$FRONTEND_ENV" VITE_DUI_H5_BASE "$VITE_DUI_H5_BASE"
  upsert_env_value "$FRONTEND_ENV" VITE_DUI_WECHAT_APPID "$VITE_DUI_WECHAT_APPID"
  upsert_env_value "$FRONTEND_ENV" VITE_DUI_WECHAT_APPSECRET "$VITE_DUI_WECHAT_APPSECRET"
}

read_env_value() {
  local file="$1"
  local key="$2"
  local value=""
  if [ -f "$file" ]; then
    value="$(grep -E "^${key}=" "$file" | tail -n 1 | cut -d= -f2- || true)"
  fi
  echo "${value}"
}

find_port_pid() {
  local port="$1"
  if command -v lsof >/dev/null 2>&1; then
    lsof -iTCP:"$port" -sTCP:LISTEN -nP -t 2>/dev/null | head -n 1
    return 0
  fi

  if command -v ss >/dev/null 2>&1; then
    ss -ltnp "sport = :$port" 2>/dev/null | awk 'NR>1 {
      match($0,/pid=([0-9]+)/,m)
      if (m[1] != "") print m[1]
    }' | head -n 1
    return 0
  fi

  if command -v netstat >/dev/null 2>&1; then
    netstat -ltnp 2>/dev/null | awk -v port=":$port" '
      $4 ~ port "$" {
        match($7,/([0-9]+)\//,m)
        if (m[1] != "") print m[1]
      }
    ' | head -n 1
    return 0
  fi

  return 1
}

check_port_free() {
  local port="$1"
  local label="$2"
  local pid
  pid="$(find_port_pid "$port" | tr -d '\n' || true)"
  if [ -n "$pid" ]; then
    echo "[ops] $label port $port is already in use"
    return 1
  fi
  return 0
}

wait_for_port() {
  local port="$1"
  local label="$2"
  local attempts=0
  local max_attempts=$((STARTUP_TIMEOUT_SECONDS * 10))
  while [ $attempts -lt "$max_attempts" ]; do
    if command -v lsof >/dev/null 2>&1 && [ -n "$(find_port_pid "$port" | tr -d '\n' || true)" ]; then
      return 0
    fi

    if [ -n "$(find_port_pid "$port" | tr -d '\n' || true)" ]; then
      return 0
    fi
    attempts=$((attempts + 1))
    sleep 0.1
  done
  echo "[ops] 启动超时：$label 端口 $port 未监听"
  return 1
}

wait_for_http_ok() {
  local url="$1"
  local label="$2"
  local attempts=0
  local max_attempts=$((STARTUP_TIMEOUT_SECONDS * 10))
  while [ $attempts -lt "$max_attempts" ]; do
    if curl -fsS "$url" >/dev/null 2>&1; then
      return 0
    fi
    attempts=$((attempts + 1))
    sleep 0.1
  done
  echo "[ops] 启动超时：$label 未就绪($url)"
  return 1
}

kill_if_running() {
  local pid_file="$1"
  if [ ! -f "$pid_file" ]; then
    return
  fi
  local pid
  pid="$(cat "$pid_file")"
  if [ -n "$pid" ] && kill -0 "$pid" >/dev/null 2>&1; then
    kill "$pid" >/dev/null 2>&1 || true
    wait "$pid" >/dev/null 2>&1 || true
  fi
  rm -f "$pid_file"
}

cleanup_startup() {
  if [ -f "$BACKEND_PID_FILE" ] || [ -f "$H5_PID_FILE" ]; then
    kill_if_running "$BACKEND_PID_FILE"
    kill_if_running "$H5_PID_FILE"
  fi
}

cmd="${1:-}"
case "$cmd" in
  start)
    if ! check_port_free 8118 "backend"; then
      echo "[ops] stop existing process on 8118 or change PORT in backend/.env"
      exit 1
    fi
    if ! check_port_free 5178 "frontend"; then
      echo "[ops] stop existing process on 5178 or change the H5 dev port in outputs/kanzhong-uniapp/vite.config.ts"
      exit 1
    fi

    ensure_env
    mkdir -p "$LOG_DIR"
    today="$(date +%Y%m%d)"
    backend_log="$LOG_DIR/backend-${today}.log"
    h5_log="$LOG_DIR/frontend-h5-${today}.log"

    cd "$BACKEND_DIR"
    backend_port="$(read_env_value "$BACKEND_ENV" PORT)"
    backend_port="${backend_port:-8118}"
    nohup npm run dev >"$backend_log" 2>&1 &
    backend_pid=$!
    echo "$backend_pid" >"$BACKEND_PID_FILE"
    echo "[ops] backend started, pid=$backend_pid"

    if ! wait_for_port "$backend_port" "backend"; then
      echo "[ops] backend 启动失败，日志如下："
      tail -n 40 "$backend_log"
      cleanup_startup
      exit 1
    fi

    cd "$FRONTEND_DIR"
    nohup npm run dev:h5 >"$h5_log" 2>&1 &
    h5_pid=$!
    echo "$h5_pid" >"$H5_PID_FILE"
    echo "[ops] h5 dev server started, pid=$h5_pid"

    if ! wait_for_port 5178 "frontend"; then
      echo "[ops] 前端启动失败，日志如下："
      tail -n 40 "$h5_log"
      cleanup_startup
      exit 1
    fi
    if ! wait_for_http_ok "http://127.0.0.1:5178" "前端 H5 页面"; then
      echo "[ops] 前端 HTTP 就绪检查失败，日志如下："
      tail -n 40 "$h5_log"
      cleanup_startup
      exit 1
    fi
    if ! wait_for_http_ok "http://127.0.0.1:${backend_port}/api/health" "后端健康检查"; then
      echo "[ops] 后端健康检查失败，日志如下："
      tail -n 60 "$backend_log"
      cleanup_startup
      exit 1
    fi

    echo "[ops] logs:"
    echo "  backend:  $backend_log"
    echo "  h5:       $h5_log"
    echo "[ops] access:"
    echo "  http://127.0.0.1:${backend_port}/api/health"
    echo "  http://127.0.0.1:5178"
    ;;

  build)
    ensure_env
    cd "$BACKEND_DIR"
    npm run migrate
    cd "$FRONTEND_DIR"
    npm run build:h5
    echo "[ops] build finished"
    ;;

  health)
    if [ -f "$BACKEND_PID_FILE" ]; then
      backend_pid="$(cat "$BACKEND_PID_FILE")"
      if kill -0 "$backend_pid" >/dev/null 2>&1; then
        echo "[ops] backend process running (pid $backend_pid)"
      else
        echo "[ops] backend pid file exists but process not running (pid $backend_pid)"
      fi
    else
      echo "[ops] backend pid file not found; continue health check by URL"
    fi

    port="$(read_env_value "$BACKEND_ENV" "PORT")"
    host="$(read_env_value "$BACKEND_ENV" "HEALTH_HOST")"
    port="${port:-8118}"
    host="${host:-127.0.0.1}"
    echo "[ops] check health: http://$host:$port/api/health"
    curl -fsS "http://$host:$port/api/health"
    echo
    ;;

  smoke)
    node "$ROOT_DIR/tools/smoke.mjs"
    ;;

  stop)
    if [ -f "$BACKEND_PID_FILE" ]; then
      backend_pid="$(cat "$BACKEND_PID_FILE")"
      if kill -0 "$backend_pid" >/dev/null 2>&1; then
        kill "$backend_pid"
        echo "[ops] stopped backend (pid $backend_pid)"
      else
        echo "[ops] backend pid $backend_pid no longer running"
      fi
      rm -f "$BACKEND_PID_FILE"
    else
      echo "[ops] backend pid file missing"
    fi

    if [ -f "$H5_PID_FILE" ]; then
      h5_pid="$(cat "$H5_PID_FILE")"
      if kill -0 "$h5_pid" >/dev/null 2>&1; then
        kill "$h5_pid"
        echo "[ops] stopped h5 dev server (pid $h5_pid)"
      else
        echo "[ops] h5 pid $h5_pid no longer running"
      fi
      rm -f "$H5_PID_FILE"
    else
      echo "[ops] h5 pid file missing"
    fi
    ;;

  status)
    echo "[ops] status:"
    if [ -f "$BACKEND_PID_FILE" ]; then
      backend_pid="$(cat "$BACKEND_PID_FILE")"
      backend_port_pid="$(find_port_pid 8118 | tr -d '\n' || true)"
      if [ -n "$backend_pid" ] && kill -0 "$backend_pid" >/dev/null 2>&1; then
        if [ -n "$backend_port_pid" ] && [ "$backend_port_pid" = "$backend_pid" ]; then
          echo "  backend pid=$backend_pid (running)"
        else
          echo "  backend pid=$backend_pid (running, not owner of 8118)"
        fi
      else
        echo "  backend pid=$backend_pid (stale)"
      fi
      if [ -z "$backend_pid" ] || ! kill -0 "$backend_pid" >/dev/null 2>&1; then
        if [ -n "$backend_port_pid" ]; then
          echo "  backend port 8118 currently used by pid=$backend_port_pid"
        fi
      fi
    else
      echo "  backend: not started by ops"
      backend_port_pid="$(find_port_pid 8118 | tr -d '\n' || true)"
      if [ -n "$backend_port_pid" ]; then
        echo "  backend port 8118 currently used by pid=$backend_port_pid"
      fi
    fi

    if [ -f "$H5_PID_FILE" ]; then
      h5_pid="$(cat "$H5_PID_FILE")"
      h5_port_pid="$(find_port_pid 5178 | tr -d '\n' || true)"
      if [ -n "$h5_pid" ] && kill -0 "$h5_pid" >/dev/null 2>&1; then
        if [ -n "$h5_port_pid" ] && [ "$h5_port_pid" = "$h5_pid" ]; then
          echo "  h5-dev pid=$h5_pid (running)"
        else
          echo "  h5-dev pid=$h5_pid (running, not owner of 5178)"
        fi
      else
        echo "  h5-dev pid=$h5_pid (stale)"
      fi
      if [ -z "$h5_pid" ] || ! kill -0 "$h5_pid" >/dev/null 2>&1; then
        if [ -n "$h5_port_pid" ]; then
          echo "  h5 port 5178 currently used by pid=$h5_port_pid"
        fi
      fi
    else
      echo "  h5-dev: not started by ops"
      h5_port_pid="$(find_port_pid 5178 | tr -d '\n' || true)"
      if [ -n "$h5_port_pid" ]; then
        echo "  h5 port 5178 currently used by pid=$h5_port_pid"
      fi
    fi
    ;;

  release)
    mkdir -p "$ARTIFACT_DIR"
    ensure_env
    npm_bin="${npm_bin:-npm}"
    package_tag="$(date +%Y%m%d%H%M%S)"
    h5_out="$ARTIFACT_DIR/kanzhong-uniapp-h5-${package_tag}.zip"
    api_out="$ARTIFACT_DIR/kanzhong-dui-api-${package_tag}.zip"

    echo "[ops] release package: $package_tag"
    cd "$BACKEND_DIR"
    $npm_bin run migrate
    cd "$FRONTEND_DIR"
    $npm_bin run build:h5

    (
      cd "$FRONTEND_DIR/dist/build/h5"
      zip -qr "$h5_out" .
    )
    (
      cd "$BACKEND_DIR"
      zip -qr "$api_out" src scripts package.json package-lock.json
    )
    echo "[ops] release artifacts:"
    echo "  - $h5_out"
    echo "  - $api_out"
    ;;

  *)
    echo "Usage: $0 {start|build|health|smoke|stop|status|release}"
    echo
    echo "  start  - prepare env files, start backend + H5 dev server"
    echo "  build  - migrate DB schema and build H5"
    echo "  health - request /api/health"
    echo "  smoke  - run smoke test against running backend"
    echo "  stop   - stop processes started by this script"
    echo "  status - show process status"
    echo "  release- build artifacts for deployment under .artifacts"
    exit 1
    ;;
esac
