# AI Index Marketplace

AI Index 的 Codex 插件包，位于网站目录之外，用于连接 AI Index Remote MCP 和剧本到视频生产 Skills。

## 安装

```bash
codex plugin marketplace add https://github.com/NWish01/ai-index-marketplace.git --ref main
codex plugin add ai-index@ai-index
```

安装后在 Codex 的 MCP 连接管理中完成 AI Index 账号认证。当前 Remote MCP 地址为 `https://mcp.ai.357824.com/mcp`，长视频任务超时设置为 1200 秒。

云端 MCP 已启用 OAuth Authorization Code + PKCE S256，并保留网站 Bearer Token 兼容。Codex 安装后通过网站登录和授权同意页获取短期 OAuth token；Bridge 将 OAuth token 绑定到 MCP Session，并在服务器端通过受保护的 introspection 端点交换短期网站 API token。Refresh Token 会轮换，重放会撤销整个 token family。

`ai_index_doctor` 返回当前会话的 `auth_mode`、`oauth_enabled` 和绑定状态。旧配置的 Bearer Session 仍可继续使用；新连接优先采用 OAuth。OAuth token 不能直接作为普通网站 API JWT 使用。

## 包含内容

- `ai-index-use`：统一创作路由入口；
- `script-breakdown`：剧本、资产和镜头拆解；
- `script-breakdown-spatial-director`：多镜头空间连续性；
- `script-to-assets`：角色、场景、道具资产生产计划；
- `ai-index-production`：阶段化生产、人工审阅、视频生成和画布写回。

插件不内置网站密码、Bearer Token 或 API Key。生产任务仍受 AI Index Bridge 的报价、预算、幂等、权限和人工确认保护。

## 本机素材上传

Remote MCP 不能读取本机文件。需要从本机导入素材时，继续使用已配置的本机 stdio Bridge 和 `ai_index_upload_local_asset`；不要把本地路径发送给云端 MCP。

## 更新

插件版本和 Skill 元数据随 Marketplace 版本发布。当前插件版本为 `0.2.0`。更新后建议新建 Codex 任务，并先执行 `ai_index_doctor`、`ai_index_get_model_input_contract` 和 `ai_index_production(action="inspect")`。

本地包校验：

```powershell
cd E:\ai-index-marketplace
npm run check
```

发布前生成文件清单：

```powershell
npm run release:manifest
```

仓库中的 CI 会自动执行包校验和 SHA-256 发布清单生成。当前正式仓库为 `https://github.com/NWish01/ai-index-marketplace`。
