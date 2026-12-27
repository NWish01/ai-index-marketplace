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
- 先调用 `ai_index_inspect_production_target` 或 `ai_index_production(action="inspect")`，确认目标和模型能力后再准备工作流。
- 生成前必须完成参数校验和报价。不得把请求参数当成已生成证据。
- 付费生成、画布写入和上传素材都需要明确的当前请求授权；资产默认先生成后人工审阅。

## 主流程

1. 读取项目、画布、共享项目、项目变量和可用模型。
2. 根据用户指定的 `script-breakdown` 或默认剧本拆解 Skill，输出角色、场景、道具、资产提示词和镜头依赖。
3. 对多镜头场景默认加入空间调度、轴线、站位和前后镜状态继承规则。
4. 使用 `ai_index_production(action="prepare")` 保存不执行的阶段化工作流。
5. 资产批次执行后停在人工审阅点，展示每个资产的版本、真实素材 ID、参考关系和报价。
6. 用户确认后继续视频批次；使用同一生产工作流 ID，不创建重复工作流。
7. 生成成功后核对任务、结果媒体、画布节点、项目变量和参考连线。

## 统一入口

优先使用：

```text
ai_index_production(action="inspect", instruction="...")
ai_index_production(action="prepare", instruction="...", breakdown={...})
ai_index_production(action="status", production_workflow_id="...")
ai_index_production(action="preview", production_workflow_id="...", selections={...})
ai_index_production(action="review", production_workflow_id="...", decision="approve", ...)
ai_index_production(action="run", production_workflow_id="...", ...)
```

所有生产状态都包含 `protocol_version=ai-index-production.v1`、`state`、`spend`、`next` 和 `recovery`。等待或中断时恢复原工作流；提交结果不确定时先按原幂等键核对，绝不更换幂等键重试。

## 分流规则

- 只做剧本拆解：使用 `script-breakdown`。
- 需要同一场景空间连续性：叠加 `script-breakdown-spatial-director`。
- 需要从拆解到角色/场景/道具资产：使用 `script-to-assets`。
- 需要付费生产、资产审阅、视频生成和画布写入：使用 `ai-index-production`，不要绕过 Bridge 直接调用网站接口。

## 结果证据

只有同时核对任务终态、实际结果媒体、模型/参数、报价或扣费状态、画布节点以及跨画布变量/参考连线后，才能报告流程完成。没有播放或媒体检查证据时，不能声称视频质量已经通过人工验收。
