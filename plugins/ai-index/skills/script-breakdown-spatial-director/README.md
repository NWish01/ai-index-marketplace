# script-breakdown-spatial-director

剧本拆解的空间调度子技能（script-breakdown v2.10+ 增强层）。

在剧本拆解阶段确定人物角色站位，并保证同一场景内视频生成时空间关系不变（Seedance 2.0/2.5 适配）。

## 安装

将本目录（`script-breakdown-spatial-director`）整体复制到技能根目录：

- 豆包办公：`...\agent_mode\workspace\.user_skills\`
- 其他环境：`<skill_root>\` 下任一技能根目录

安装后即可在对话中通过技能名触发。

## 目录结构

```
script-breakdown-spatial-director/
├── SKILL.md                              # 主技能文件（触发词、工作流程、校验清单）
├── README.md                             # 本文件
└── references/
    ├── spatial-blocking-guide.md         # 五步站位确定法（空间事件清单/坐标系/站位图/轴线/运动规则）
    ├── spatial-templates.md              # 模板库（全局空间锁/MANDATORY SPATIAL CONTINUITY/站位JSON/镜头状态继承/负面词库/资产分工）
    ├── spatial-continuity-engine.md      # 六层保障 + L6 校验规则 + v2.10 映射 + 2.0/2.5 适配
    └── worked-example.md                 # 《百年大比》青冥峰完整实例
```

## 与 script-breakdown 的配合

在 script-breakdown 标准流程中插入本技能：

```
第 1 步 剧本导入 → 第 2 步 2.1 场次总表
  → ★ 本技能第 1-5 步（空间调度：站位确定）★
  → 资产提取 2.3-2.6 → 全局锚定【场景】（写入站位+轴线+参照物）
  → 引擎校验（L0-L4 + C9 + ★L6 空间连续性校验★）
```

## 核心认知

- 视频模型**不维护统一虚拟世界坐标系**，每次生成都在重新脑补空间；
- 文字只能提高一致性概率，**视觉依据（俯视站位图/3D Blockout/关键帧）才能锁死空间**；
- 优先级：可视化占位参考 > 结构化空间提示词 > 运镜/轴线约束 > 负面提示词；
- 站位 JSON **不直接喂模型**，需转换成文字约束+参考图+关键帧。

## 版本

v1.0（2026-10）——基于上传文档《空间连续性六层方案》、豆包会话 38448504175539202、Seedance 官方 Prompting Guide 与社区实测（JQ VISIONS / Atlabs），并入 script-breakdown v2.10 武戏增强既有规则。
