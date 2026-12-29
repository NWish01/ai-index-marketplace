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
- `ai-index-production`：阶段化生产、人工审阅、逐镜头生成次数边界、人工审阅后的镜头修订、视频生成和画布写回。

工作区创建由云端 Bridge 的 `ai_index_ensure_production_workspace` 提供：精确唯一匹配时复用；缺失时可创建项目和资产/镜头画布；重名则停止并展示歧义。创建操作需显式确认且使用稳定幂等键。Bridge 默认关闭此工具，只有服务端开启 `AI_INDEX_ENABLE_PROJECT_CREATION=true` 且 canvas-write gate 已开启时才注册。

动态生产模式允许选择当前账号可见、启用且契约可校验的图片/视频模型；不使用临时验收项目或固定 300 积分作为日常默认。生成前展示当前批次实时报价，执行调用绑定计划 hash；模型、报价或计划变化就停下重新确认。此模式由云端 `AI_INDEX_ENABLE_DYNAMIC_WORKFLOW_WRITES=true` 单独开启，默认关闭。“每镜头最多生成 N 次”只设上限，不会自动生成 N 次；首轮默认一次，人工审阅后用镜头修订工具明确准备下一次，仍按上限和报价约束。

每个 AI Index 项目可持久保存项目视觉圣经和稳定资产/镜头 ID；同项目后续 workflow 会继承契约快照。结构化审核反馈与执行台账也会持久保存。台账只作审阅索引；任务、账单、画布与变量状态始终以 MCP/网站当前记录为准。保存契约或审阅记录只改变 Bridge 私有数据，不创建生成任务或写网站画布。

插件不内置网站密码、Bearer Token 或 API Key。生产任务仍受 AI Index Bridge 的实时报价、计划任务数、幂等、权限和人工确认保护。每批确认的是当批精确报价，不是固定月额度；动态执行不改变网站钱包按实际任务扣费。

## 本机素材上传

Remote MCP 不能读取本机文件。需要从本机导入素材时，继续使用已配置的本机 stdio Bridge 和 `ai_index_upload_local_asset`；不要把本地路径发送给云端 MCP。

## 更新

插件版本和 Skill 元数据随 Marketplace 版本发布。当前源码版本为 `0.6.0`，需要 Bridge `1.5.0` 或更新版本。新建 Codex 任务后先执行 `ai_index_doctor`、`ai_index_get_model_input_contract` 和 `ai_index_production(action="inspect")`；doctor 应确认项目/画布创建和动态生产闸门状态，不要把“工具未注册”误判成项目名称解析失败。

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
