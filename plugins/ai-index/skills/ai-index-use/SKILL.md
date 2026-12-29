---
name: ai-index-use
description: 在 Codex 中使用 AI Index 完成项目读取、模型发现、剧本拆解、角色场景道具资产生产、视频生成、画布编排和交付。优先使用统一 ai_index_production 入口，并根据用户意图分流到剧本拆解、资产生产或专项 Skill。
---

# AI Index 通用创作入口

当用户希望在 AI Index 中读取项目、生成图片或视频、使用剧本拆解结果、管理画布节点、复用项目变量或导出创作结果时，调用本 Skill。

## 运行时规则

- 以当前 AI Index MCP 的 `initialize` instructions 和实时工具 schema 为准，不猜模型 ID、项目 ID、参数名或媒体角色。
- 首先使用 `ai_index_doctor` 检查当前账号和连接状态。
- 云端支持 OAuth PKCE，并保留 Bearer Session 兼容。先用 `ai_index_doctor` 检查当前实际模式；不要在对话中索取或回显任何 Token。
- 选择新模型前优先调用 `ai_index_get_model_input_contract`；它返回统一的 `inputContract.model` 和 `parameterSchemas`。旧模型契约仍可用 `ai_index_get_model_contract` 读取。
- 项目、画布和模型名称必须精确匹配；重名或近似匹配时展示候选，不默认选第一项。
- 当项目/画布不存在且用户要求新建时，先检查 `ai_index_ensure_production_workspace` 是否已由云端 Bridge 开启。该工具只复用唯一精确名称匹配或新建缺失资源；必须使用同一幂等键续跑，且需明确确认项目/画布写入。若工具未暴露，不要猜接口或回退到私有 API。
- 每次按当前账号可见且已启用的图片/视频模型动态解析；先读 input contract 与实时报价。模型可见不等于契约完整或有权提交，不能把旧的固定 ID allowlist 当作永久模型清单。
- 生成前必须完成参数校验和实时报价。无固定积分上限的动态生产模式应确认当前批次精确报价与冻结计划 hash；不得把请求参数当成已生成证据。
- 解释权限时区分 doctor 返回的静态 `canvas_scope.board_ids` 与已开启的动态生产工作流范围。普通单任务工具受静态画布 allowlist 约束；动态 production workflow 可在自身校验通过时使用当前账号拥有的项目画布，不要仅因目标画布不在静态列表就要求管理员扩展 allowlist。动态 workflow 的真实 scope denial 仍必须停止并报告，不能回退绕过。
- 连续剧/多镜头项目先建立项目视觉圣经与稳定资产 ID，再引用资产版本；使用生产契约、审阅反馈和工作流预设作为跨 Skill 交接，不另建与 MCP 冲突的任务状态源。
- 付费生成、画布写入和上传素材都需要明确的当前请求授权；资产默认先生成后人工审阅。

## 主流程

1. 读取项目、画布、共享项目、项目变量和可用模型；按用户意图复用现有资源，或在受控工具可用时确保新项目和标准画布存在。
2. 根据用户指定的 `script-breakdown` 或默认剧本拆解 Skill，输出角色、场景、道具、资产提示词和镜头依赖。
3. 对多镜头场景默认加入空间调度、轴线、站位和前后镜状态继承规则。
4. 使用 `ai_index_production(action="prepare")` 保存不执行的阶段化工作流。
5. 资产批次执行后停在人工审阅点，展示每个资产的版本、真实素材 ID、参考关系和报价。
6. 用户确认后继续视频批次；使用同一生产工作流 ID，不创建重复工作流。
7. 生成成功后核对任务、结果媒体、画布节点、项目变量和参考连线。
8. 用结构化审核反馈驱动局部返工；归档 MCP workflow/plan hash/task/node IDs 与创意版本，保证换会话可恢复。

## 统一入口

优先使用：

```text
ai_index_production(action="inspect", instruction="...")
ai_index_production(action="prepare", instruction="...", breakdown={...})
ai_index_production(action="status", production_workflow_id="...")
ai_index_production(action="preview", production_workflow_id="...", selections={...})
ai_index_production(action="review", production_workflow_id="...", decision="approve", ...)
ai_index_production(action="run", production_workflow_id="...", confirm_total_quote_credits=<当前批次精确报价>, confirm_plan_hash="<当前工作流计划哈希>", confirm_paid_generation=true, confirm_canvas_write=true)
ai_index_production(action="revise_shot", production_workflow_id="...", shot_id="...", revision_key="...", prompt="...")
ai_index_save_production_contract(production_workflow_id="...", production_contract={...})
ai_index_get_production_contract(production_workflow_id="...")
ai_index_record_production_review(production_workflow_id="...", target_id="...", decision="revise", category="...")
ai_index_bind_existing_production_assets(production_workflow_id="...", confirm_existing_asset_binding=true)
```

所有生产状态都包含 `protocol_version=ai-index-production.v1`、`state`、`spend`、`next` 和 `recovery`。等待或中断时恢复原工作流；提交结果不确定时先按原幂等键核对，绝不更换幂等键重试。`confirm_total_quote_credits` 是当前批次实时估价的确认，不是常驻的 300 积分额度；计划 hash 改变后必须重新确认。

## 分流规则

- 只做剧本拆解：使用 `script-breakdown`。
- 需要同一场景空间连续性：叠加 `script-breakdown-spatial-director`。
- 需要从拆解到角色/场景/道具资产：使用 `script-to-assets`。
- 需要付费生产、资产审阅、视频生成和画布写入：使用 `ai-index-production`，不要绕过 Bridge 直接调用网站接口。

## 结果证据

只有同时核对任务终态、实际结果媒体、模型/参数、报价或扣费状态、画布节点以及跨画布变量/参考连线后，才能报告流程完成。没有播放或媒体检查证据时，不能声称视频质量已经通过人工验收。
