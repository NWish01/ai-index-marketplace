# script-breakdown 安装指南（Codex / Agent Skills 标准）

> 版本：v2.11（继承 v2.10 全部功能 + Codex 分阶段执行协议 + 内容追溯验收 + Markdown 结构统计工具）
> 来源：影视剪辑三书方法论编译（《电影镜头设计》《剪辑的语法》《剪辑之道》）+ 原有文/武/特效拆解规范 + 万能高速打斗运镜方法论 + Seedance 2.5 打斗推导引擎 + 主流视频模型官方/社区实战
> v2.10 变更（武戏导演级增强·不破坏既有功能）：①新增 references/fight-action-guide.md——武戏画面丰富核心策略（文戏靠"切"、武戏靠"运镜+速度"，单窗一镜到底优先）、六层提示词结构（主体/动作/场景/运镜/光影/声音）、七拍事件链（谁动→往哪→是否接触→结果→反应→后续位置→状态延续）、物理真实五规则（全程直立/左右朝向不变/力线不断/先接触后特效/受力反馈）、10 机位调度库+Swift/Whip/Gentle/Shock 速度档位+拼接公式、命中凝滞与尾帧蓄力、武戏切镜三策略（动作覆盖/物理兜底/分段拼接）、负面约束分层、声音五层、武侠/玄幻/科幻机甲题材分叉、完整示例；②SKILL.md：description 加武戏增强关键词（含"打斗镜头""武戏运镜""动作戏提示词"触发词）、第5步武戏转写引用新规范、质量清单新增武戏增强检查项；③shot-breakdown-guidelines.md 武戏部分 3 处增强（定义与特点/动作四要素事件链扩展/切镜衔接运镜增强）；④prompt-writing-guide.md：武戏覆盖示例标注"一镜到底优先"、武戏负面约束加双胞胎兜底；⑤editing-rules-engine.md C7 运动镜头补武戏运镜规则；⑥全部既有功能（覆盖式分切/三层分离/台词入正文/资产提取/资产生成/输出模板）原样保留，武戏为叠加增强层
> v2.11 变更（Codex 执行稳定性）：①新增 `references/codex-execution-protocol.md`，规定剧本事实账本、参考稿基线、资产映射、逐场拆解、内容追溯和分批交付；②调整 SKILL.md、output-template.md 和 shot-breakdown-guidelines.md，明确模板限制排版、不限制内容密度，区分基础镜头、覆盖切、生成窗；③新增 `scripts/validate_breakdown.py` 及单元测试，以 Python 标准库统计片段/时长/切/窗、发现占位句与时间轴问题，并可比较项目 JSON 基线；④《百年大比》项目基线作为单独文件提供，不放入通用技能包，避免误用于其它剧本。
> v2.9 变更（资产提取与资产生成）：①SKILL.md 升级为"剧本拆解与资产生成技能"——新增第0步运行模式判断（完整拆解/仅资产提取/仅分镜/资产生成四模式）；②新增 2.3 角色主表+造型明细表（角色×场次逐行记录服装/发型/妆容/配饰/状态变化）、2.4 场景主表+场景状态表（同一场景不同状态分别记录）、2.5 道具三级分级（S级剧情关键/A级重要/B级背景，B级归入场景表）；③新增 references/asset-extraction-guide.md——资产提取完整字段规范+140分钟长剧本分块策略+跨块实体归一步骤+一致性校验清单；④新增 references/asset-variant-guide.md——基于参考图的资产状态变体生成（角色/场景/道具锚定清单 + GPT-Image 2/2.5 与 Nano Banana 2/Pro 双模板 + 批量生成连锁策略）；⑤质量清单新增"资产提取类"（9项）与"资产生成类"（6项）检查项；⑥输出交付与分镜拆解/引擎/覆盖式分切/台词入正文/节奏豁免全部规则保持不变（v2.8 基础）
> v2.8 变更（三层分离·防机械强制）：①output-template 新增"二、三层分离与节奏豁免"节——格式强制（时间体系/窗组织/切点语法/M1-M8，契约级）与内容弹性（切数/切长/切点位置由叙事驱动，按 C9 触发条件按需评估）显式分层；②新增三类节奏豁免：单镜段（蓄力/定场/情绪长镜整窗 1 镜不切）、爆发段（每窗 4 切/切长 1s 级）、收束段（末窗 2 切无切回），豁免段在总览节奏功能列与窗标签注明；豁免底线：切长 ≥0.8s、窗长 ≥3s、段内切长之和=段时长；③硬性要求 5 改标"对话段标准范式，非全剧强制"；④editing-rules-engine C9 补充"按需触发+节奏豁免"（来源加《剪辑之道》"不切也是选择"）、shot-breakdown-guidelines 第六节新增"触发条件与节奏豁免"、prompt-writing-guide 新增"豁免段提示词写法"（单镜段/爆发段示例）、SKILL.md 质量清单 C9 项加豁免检查；⑤章节编号顺延（标准骨架=三、成品范例=四、字段规则=五、变体说明=六）
> v2.7 变更（校验修复·消除模板内部矛盾）：①硬性要求 5「窗组织」与成品范例统一——每窗 = 1 对切点（3 个画面切：起始镜→切至镜→切回镜），**段 6 切 = 2 窗**（W1 0-5s / W2 5-10s，窗长 = 段时长÷窗数 ≥3s），6 切段必须 2 窗不得拆 3 窗；非 6 切段按每窗 3 切基准组织、多余切并入首窗并注明。②SKILL.md frontmatter description 清除旧表述"画面层写动作、声音层写台词"，改为"台词写进说话者镜头描述（动作在前+冒号直接跟、禁英文引号），【声音】层只做声音设计"。③prompt-writing-guide 第七节对话覆盖示例同步台词入正文写法。④SKILL.md 质量清单窗组织项同步（6 切=2 窗）
> v2.6 变更（台词入正文·实测定型）：用户多平台（豆包/Codex/WorkBuddy）实测——台词单独放【声音】层（v2.5 DPA 编号式）不如**直接写进提示词正文**直观可靠；Kling 官方 P2（先动作后台词）与 Seedance 官方多人对白（「」括号写法）均为此写法。①prompt-writing-guide 第八节重写：L0 从"声音层隔离"改为"台词入正文·安全标点"（动作在前+冒号直接跟或「」，禁英文直引号）；【声音】层职责回归声音设计（口型同步/无台词段声音/L-cut），不再堆台词；字幕靠写法+【字幕约束】句规避。②第九节 DPA 简化：台词编号 L1/L2 降级为可选（仅跨镜台词延续用），强制保留视觉 ID、先动作后台词、每窗 1 人开口、单句 ≤4s。③output-template 硬性要求 8/9、骨架、成品范例、字段规则全部同步"台词入正文"
> v2.4 变更（模板防漂移修订，基于 Codex 复现比对）：output-template.md 升级——①硬性要求扩至 10 条：时间体系强制段内相对（从 0s 起，禁绝对时间戳）、每窗恰好 2 切（6 切=3 窗/8 切=4 窗）、切点语法固定（Xs处切至/Ys处切回）、覆盖模式八枚举 M1-M8（禁别名）、声音层台词冒号无引号；②新增"三、完整成品范例"（豆包标准版 Seg-02 全文），其它模型逐段照此版式输出；③全局锚定【场景】必写人物初始左右位置与轴线；④SKILL.md 质量清单新增 2 项模板硬规则检查
> v2.3 变更：新增 references/output-template.md「剧本拆解标准输出模板」——板块顺序固定（头部元信息→全局锚定→拆解总览→逐段分镜拆解→引擎校验→可选对比→尾注）、表格字段固定（逐段明细 5 列/总览 5 列）、自包含填写规则+变体说明，任何大语言模型环境（豆包/Codex/GPT/Claude）均输出一致格式；SKILL.md 输出交付改为按模板执行，质量清单新增 2 项模板检查
> v2.2 变更：prompt-writing-guide 新增第八节「台词字幕规避（通用四层）」——画面层写动作、声音层写台词（L0 声音层隔离）+ 中英双语禁字句收尾（L1）+ 正面描述替代（L2）+ 模型标签兜底（L3）+ 垫图治理/抽卡（L4），跨模型通用不依赖单一模型标签语法；负面约束清单强化字幕/水印/Logo 项；文戏提示词模板全面改用安全写法

---

## 一、包内容

```
script-breakdown/
├── SKILL.md
├── INSTALL-CODEX.md
├── references/
│   ├── asset-extraction-guide.md
│   ├── asset-variant-guide.md
│   ├── codex-execution-protocol.md   # Codex分阶段执行、内容追溯、参考基线与交付验收
│   ├── editing-rules-engine.md
│   ├── fight-action-guide.md
│   ├── output-template.md
│   ├── prompt-writing-guide.md
│   ├── shot-breakdown-guidelines.md
│   └── worked-example.md
└── scripts/
    ├── validate_breakdown.py         # 统计时长/段/切/窗并检查时间轴与占位句
    └── test_validate_breakdown.py    # 校验脚本单元测试
```

技能规范与校验代码均位于包内；运行可选校验工具需要 Python 3，无第三方库。`name: script-breakdown`（kebab-case）与目录名完全一致，符合 Agent Skills 规范。

v2.11 新增可选本地校验脚本：

```bash
python scripts/validate_breakdown.py path/to/breakdown.md --baseline path/to/project-baseline.json
python -m unittest discover -s scripts -p "test_*.py" -v
```

脚本输出片段数、标题时长加总、覆盖切数、生成窗数、时间连续性问题和疑似占位句；基线偏差只作为复核警示，不自动判定艺术质量。

v2.11 新增可选本地校验脚本（Python 3，无第三方依赖）：

```bash
python scripts/validate_breakdown.py path/to/breakdown.md --baseline path/to/project-baseline.json
```

脚本输出段数、标题时长加总、切数、生成窗数、时间连续性问题和疑似占位句；基线偏差只作为复核警示，不自动判定艺术质量。

---

## 二、安装（任选一种）

### 方式 A：全局安装（推荐，所有项目可用）

```bash
mkdir -p ~/.agents/skills
cp -r script-breakdown ~/.agents/skills/
```

> 部分 Codex 版本/社区教程使用 `~/.codex/skills/`，如上述路径未被识别，可复制到该目录：
> ```bash
> mkdir -p ~/.codex/skills && cp -r script-breakdown ~/.codex/skills/
> ```

### 方式 B：项目级安装（仅当前项目可用，随仓库提交）

```bash
mkdir -p .agents/skills
cp -r script-breakdown .agents/skills/
```

> Codex 会从当前目录向上扫描 `.agents/skills/` 直至仓库根目录。

### 方式 C：CLI 安装（如已安装 agentskills 工具）

```bash
npx skills add ./script-breakdown -a codex
```

---

## 三、验证

### 1. 标准校验器（推荐）

```bash
npm install -g @agentskills/skills-ref
skills-ref validate ./script-breakdown/
```

应输出通过/无错误的校验结果。

### 2. Codex 内确认

重启 Codex（`codex` 或应用内）后：

- 输入 `/skills` 查看已加载技能列表，应出现 `script-breakdown`
- 或输入 `$script-breakdown` 显式指定

---

## 四、使用

### 显式调用（最稳定）

```
用 script-breakdown 拆解这个剧本：<文件或粘贴文本>
```

### 隐式触发（描述匹配，无需点名）

以下说法会自动命中本技能：

- "拆解剧本" / "做分镜" / "拆场次"
- "剧本转镜头表" / "生成镜头提示词"
- "剪辑规则校验" / "统计角色出场"
- 上传 .txt / .pdf / .docx 剧本并要求拆解

---

## 五、重要提示

1. **修改后重新启动 Codex 或新开会话**，让技能入口重新加载。
2. **目录名与 frontmatter `name` 必须保持 `script-breakdown` 一致**，改名会导致技能无法被识别。
3. `references/codex-execution-protocol.md` 是 Codex 完整拆解的必读流程；规则清单仍需结合剧本人工/模型复核，统计脚本只验证可计算的结构项，不判定叙事质量。
4. 若用于 Codex 桌面应用，可在技能目录内追加 `agents/openai.yaml` 控制显式/隐式调用策略（可选，默认隐式调用已开启）。
5. **同一技能扫描路径只保留一个有效的 `script-breakdown`**；备份放到 `.codex/skills` 目录之外，避免旧副本参与技能发现。

---

## 六、交付物与声明

本技能的方法论为原创归纳，规则来源标注于 `editing-rules-engine.md` 每条规则尾部（对应三本经典书籍章节概念），不复制原书原文。请勿将本书扫描件用于商业传播。
