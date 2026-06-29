# 看中小队项目交接

## 项目定位

这是看中小队项目仓库，主要包含：

- `backend/dui-api`：Node.js + MySQL 后端 API。
- `outputs/kanzhong-uniapp`：UniApp + Vue 3 前端，同时支持 H5 和微信小程序。
- `tools`：本地启动、构建、打包、部署、冒烟测试脚本。

## 本地环境

真实数据库、微信小程序、部署信息不提交到 GitHub，放在本地 `.env` 文件中：

- `.env`
- `backend/dui-api/.env`
- `outputs/kanzhong-uniapp/.env`

公开仓库只保留 `.env.example`。新机器初始化时可以复制示例文件：

```bash
cp .env.example .env
cp backend/dui-api/.env.example backend/dui-api/.env
cp outputs/kanzhong-uniapp/.env.example outputs/kanzhong-uniapp/.env
```

## 常用命令

项目根目录：

```bash
./tools/ops.sh start
./tools/ops.sh build
./tools/ops.sh health
./tools/ops.sh smoke
./tools/ops.sh release
./tools/ops.sh stop
```

前端目录：

```bash
cd outputs/kanzhong-uniapp
npm run dev:h5
npm run build:h5
npm run dev:mp-weixin
npm run build:mp-weixin
```

后端目录：

```bash
cd backend/dui-api
npm run dev
npm run migrate
npm run health
```

## 小程序预览

小程序产物目录：

```text
outputs/kanzhong-uniapp/dist/dev/mp-weixin
outputs/kanzhong-uniapp/dist/build/mp-weixin
```

微信开发者工具可打开：

```bash
/Applications/wechatwebdevtools.app/Contents/MacOS/cli open --project outputs/kanzhong-uniapp/dist/dev/mp-weixin
```

## 当前页面状态

- “我的”页已回退到稳定版：顶部“我的小队身份”、身份卡、证书区、本月待完成、底部“管理与记录”入口。
- “我的”页不展示“我加入的小队”列表。
- “管理与记录”是二级入口，页面位于 `pages/mine-tools/index`。
- Web 和小程序需要一起修改、一起构建验证。

## 发布流程

本地 `.env` 配置部署参数后：

```bash
./tools/ops.sh release
./tools/deploy.sh --all --skip-release
```

部署后建议检查：

```bash
curl -I https://www.kanzhong.com/dui/
curl -fsS https://www.kanzhong.com/dui/api/health
```

## 注意事项

- 不要提交 `.env`、`.artifacts`、`dist`、`node_modules`。
- 不要把数据库密码、服务器密码、小程序 AppSecret 写入源码或 README。
- 涉及前端页面改动时，至少跑 `npm run build:h5` 和 `npm run build:mp-weixin`。
- 小程序端按钮文字要横竖居中，图标和文字同一行时尺寸要协调。
