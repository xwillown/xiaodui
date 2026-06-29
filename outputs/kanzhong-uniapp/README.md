# 看中小队 uni-app 前端

第一阶段目标：

- uni-app + Vue 3 一套代码适配 H5 与微信小程序
- 迁移 `04-mine-v2` 我的页视觉
- 接入线上 API：`VITE_DUI_API_BASE`（默认 `https://www.kanzhong.com/dui/api`）
- 提供登录/注册入口、我的页 API 汇总数据、四个主 Tab 占位路由

## 开发命令

```bash
pnpm install
pnpm sync:manifest
pnpm dev:h5
pnpm dev:mp-weixin
```

小程序 AppID 通过 `VITE_DUI_WECHAT_APPID` 读取并写入 `src/manifest.json`：

- 未设置时不改动 manifest，保留当前文件值
- 设为 `replace-with-wechat-appid` 时会被视为占位值，不执行覆盖
- 也可以单独运行 `pnpm sync:manifest`

小程序 AppSecret 可通过 `VITE_DUI_WECHAT_APPSECRET` 进行配置（用于服务端签名逻辑）：

- 未设置时使用空值，不影响编译

微信小程序构建产物在 `dist/dev/mp-weixin`。
