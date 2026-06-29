# kanzhong-xiaodui
看中小队：用来存项目的仓库

## 环境变量配置

项目使用 `.env` 托管关键配置。建议使用统一根配置：

- 根目录：`/xiaodui/.env`（数据库、微信小程序、部署参数）
- 子目录：`backend/dui-api/.env`、`outputs/kanzhong-uniapp/.env`

你可以先复制示例文件并按实际值填充：

```bash
cp .env.example .env
cp backend/dui-api/.env.example backend/dui-api/.env
cp outputs/kanzhong-uniapp/.env.example outputs/kanzhong-uniapp/.env
```

`deploy.sh` 读取根目录 `.env` 中的部署参数（如 `DEPLOY_HOST`、`DEPLOY_USER`），
`ops.sh` 会自动把根目录的关键配置回填到子模块 `.env`，新手环境可直接一键启动。

## 本地一键开发

在项目根目录执行：

```bash
./tools/ops.sh start
```

会自动完成：

- 按示例补齐子模块 `.env`
- 从根 `.env` 自动回填缺失/占位字段（如 DB、AppID、AppSecret）
- 启动后端 API（8118）与前端 H5（5178）

默认访问：

- H5：`http://localhost:5178/dui/`
- 健康检查：`http://127.0.0.1:8118/api/health`

停止服务：

```bash
./tools/ops.sh stop
```

## 手动启动（备选）

- 后端：`cd backend/dui-api && npm start`
- H5 构建：`cd outputs/kanzhong-uniapp && npm run build:h5`
- 小程序构建：`cd outputs/kanzhong-uniapp && npm run build:mp-weixin`
- 健康检查：`cd backend/dui-api && npm run health`

## 运维命令（推荐）

- `./tools/ops.sh start`：启动本地服务
- `./tools/ops.sh build`：迁移数据库并构建 H5
- `./tools/ops.sh health`：健康检查
- `./tools/ops.sh status`：查看服务状态
- `./tools/ops.sh stop`：停止本地服务
- `./tools/ops.sh release`：生成可发布产物

## 发布产物

`./tools/ops.sh release` 会输出：

- `.artifacts/kanzhong-uniapp-h5-<timestamp>.zip`
- `.artifacts/kanzhong-dui-api-<timestamp>.zip`

> `build` 与 `release` 都会先执行数据库迁移，适合上线前验证。

## 快速验收命令

本地完成开发后建议执行：

```bash
./tools/ops.sh build          # 先执行数据库迁移再构建 H5
node backend/dui-api/scripts/healthcheck.mjs && ./tools/ops.sh smoke
./tools/ops.sh release         # 生成可发布产物
```

`smoke` 命令会依次校验：

- `/api/health`
- 后台团队 / 产品 / 纪念品 / 邀请码 / 用户列表接口
- 普通账号登录与 `bootstrap`

## 部署一键化

在生产环境执行（或本地设置环境变量再执行）：

```bash
DEPLOY_HOST=server.example.com ./tools/deploy.sh --all
DEPLOY_HOST=server.example.com ./tools/deploy.sh --backend
DEPLOY_HOST=server.example.com ./tools/deploy.sh --h5 --skip-release
```

## 部署参数

- `DEPLOY_HOST`：服务器 IP/域名
- `DEPLOY_USER`：ssh 用户（默认 `root`）
- `DEPLOY_API_PATH`：后端路径（默认 `/var/www/kanzhong-douyin/dui/backend/dui-api`）
- `DEPLOY_H5_PATH`：H5 路径（默认 `/var/www/kanzhong-douyin/dui`）
- `DEPLOY_SERVICE_NAME`：服务名（默认 `kanzhong-dui-api.service`）
- `DEPLOY_REMOTE_BASE`：部署根目录（默认 `/var/www/kanzhong-douyin/dui`）

## 上线前必要信息

- 根目录 DB：通过本地 `.env` 配置
- 目标域名：通过本地 `.env` 配置
- 小程序 `AppID`：通过本地 `.env` 配置
- 服务端部署目录：通过本地 `.env` 配置
- 服务名：通过本地 `.env` 配置

如果你要演示“完整项目”，建议至少保留一条：

- `ADMIN2026`：管理员邀请码（项目管理员）
- `CAPTAIN2026`：队长邀请码
- `MEMBER2026`：普通会员邀请码
