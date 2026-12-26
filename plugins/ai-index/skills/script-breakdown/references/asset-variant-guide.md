# 资产状态延展生成指南：GPT-Image / Nano Banana

本文档规定如何基于已有参考图，生成同一角色、场景或道具在不同状态下的新素材。核心原则：**身份锚定不变，状态变量替换**。

> 本指南适用于「资产生成模式」。输入来自 asset-extraction-guide.md 产出的造型明细表、场景状态表和道具状态表。输出为可直接喂给图片生成模型的提示词。

---

## 一、一致性锚定规则

生成变体图时，先明确"什么必须不变"和"什么本次要变"。

### 1.1 角色锚定清单

| 锚定级别 | 元素 | 说明 |
|---|---|---|
| **绝对不变** | 五官结构（眼型/鼻型/唇形/脸型） | 这是"同一个人"的核心标识 |
| **绝对不变** | 体型（高矮胖瘦） | — |
| **绝对不变** | 肤色 / 发色底色 | 染发/挑染算造型变化，不算发色底色变 |
| **尽量保持** | 年龄感 | 不突然变老/变年轻 |
| **可以变化** | 服装 / 发型样式 / 妆容 / 配饰 / 随身物品 / 物理状态（干湿/脏净/受伤） | 这些是"状态变量" |

### 1.2 场景锚定清单

| 锚定级别 | 元素 | 说明 |
|---|---|---|
| **绝对不变** | 空间布局（房间形状/门窗位置/主要家具位置） | 这是"同一个房间"的核心标识 |
| **绝对不变** | 墙面颜色 / 地板材质 | — |
| **尽量保持** | 标志性大件家具（沙发/床/办公桌） | 不突然换成另一种款式 |
| **可以变化** | 光线（日/夜/暖/冷）/ 陈设变化（凌乱/空置/整洁）/ 天气 / 装饰细节 | 这些是"状态变量" |

### 1.3 道具锚定清单

| 锚定级别 | 元素 | 说明 |
|---|---|---|
| **绝对不变** | 整体形状 / 主色调 / 品牌特征 | 这是"同一个东西"的核心标识 |
| **尽量保持** | 材质质感（金属/塑料/皮质） | — |
| **可以变化** | 完好/破损/旧化/沾污/使用痕迹 | 这些是"状态变量" |

---

## 二、GPT-Image 2 / 2.5 提示词模板

### 模型特点
- 指令遵循能力强，擅长"保持 A 的脸，穿 B 的衣服"这类指令
- 支持参考图输入（image prompt）
- 对抽象指令（"保持一致""identical"）响应好

### 2.1 角色变体模板

```
Based on the reference image, generate a new image of the SAME person:

【MUST REMAIN IDENTICAL】
- Face, facial features, eye shape, nose, lips, face shape
- Body type, height proportion
- Skin tone, natural hair color (root color)
- Age appearance

【CHANGE TO】
- Outfit: [上装 + 下装 + 鞋，如 "black formal blazer, white silk shirt, dark trousers, black low-heel pumps"]
- Hair: [发型，如 "hair styled in a neat low bun"]
- Makeup: [妆容，如 "light natural makeup, small pearl stud earrings"]
- Accessories: [配饰，如 "wedding ring on left hand, black leather briefcase"]
- Physical state: [状态，如 "hair slightly damp, fabric slightly wrinkled"]

【SETTING】
- Background: [目标场景，如 "office meeting room, soft daylight from window"]
- Camera: [景别/角度，如 "medium shot, eye level, shallow depth of field"]

【STYLE】
- [参考图风格，如 "photorealistic, cinematic lighting, warm color grade"]

Do NOT alter the person's facial identity. This is the same character in a different outfit.
```

### 2.2 场景变体模板

```
Based on the reference image of [场景名], generate the SAME room in a different state:

【MUST REMAIN IDENTICAL】
- Room layout, window position, wall color, floor material
- Key furniture: sofa, coffee table, TV cabinet (same position and style)
- Camera angle and framing

【CHANGE TO】
- Time of day: [如 "nighttime"]
- Lighting: [如 "warm table lamp light, overall dim, shadows on walls"]
- Set dressing changes: [如 "papers scattered on floor, overturned cup, jacket draped over sofa"]
- Atmosphere: [如 "tense, chaotic aftermath of an argument"]

Same spatial layout as the reference. Only lighting and set dressing changed.
```

### 2.3 道具变体模板

```
Based on the reference image of [道具名], generate the SAME object in a different state:

【MUST REMAIN IDENTICAL】
- Overall shape, main color, brand/design features
- Material texture (metal, plastic, leather)
- Proportions and size

【CHANGE TO】
- Condition: [如 "screen cracked, shattered glass, body dented"]
- Surface details: [如 "smudges, fingerprints, faint bloodstains on corner"]
- Lighting: [如 "dim lighting, cold blue tint"]

Same object as the reference. Only its condition and damage state changed.
```

---

## 三、Nano Banana 2 / Pro 提示词模板

### 模型特点
- 对参考图的视觉保持敏感，擅长细节延续
- 指令遵循不如 GPT-Image，提示词要更**视觉化、少抽象词**
- 多用类比式描述，少用"MUST""identical"这类抽象指令

### 3.1 角色变体模板

```
Reference: same woman as in the input image — same face, same eyes, same nose, same lips, same body shape, same skin tone.

New look:
- Wearing: [直接写看得见的东西，如 "a black blazer over a white blouse, dark trousers, black low heels"]
- Hair: [如 "hair pulled back into a low bun, a few loose strands framing face"]
- Face: [如 "natural makeup, small pearl earrings, wedding ring visible on left hand"]
- Carrying: [如 "a black leather briefcase in her right hand"]
- State: [如 "hair slightly damp at the ends, blouse collar slightly askew"]

Setting: [具体场景，如 "office interior, soft daylight coming from a window on the left"]
Shot: [景别/角度，如 "medium shot, eye level, shallow depth of field, cinematic still look"]

Sister image of the reference — same character, new outfit, new scene.
```

### 3.2 场景变体模板

```
Reference: same living room as in the input image — same wall color, same window on the left, same sofa position, same coffee table.

New state:
- It's nighttime now. Warm light from a table lamp on the right side, overall dim, long shadows on the wall.
- Papers scattered across the floor, a cup overturned on the coffee table, a jacket draped over the sofa arm.
- The room feels messy, like someone left in a hurry after an argument.

Same room, same layout, same camera angle. Only the time of day and set dressing changed.
```

### 3.3 道具变体模板

```
Reference: same smartphone as in the input image — same shape, same color, same camera bump.

New state:
- The screen is cracked, spiderweb glass spreading from the top-left corner.
- The phone body has a dent on the bottom edge.
- Faint smudges and fingerprints on the back.
- Lying on a dark wooden surface, dim cold lighting.

Same phone, only the condition and damage state changed.
```

---

## 四、模型选择建议

| 需求场景 | 推荐模型 | 原因 |
|---|---|---|
| 角色面部一致性要求极高 | GPT-Image 2/2.5 | 指令遵循强，能精准锁定五官 |
| 服装/发型变化复杂 | GPT-Image 2/2.5 | 对抽象指令响应好 |
| 场景细节延续 | Nano Banana 2/Pro | 对参考图的视觉细节保持敏感 |
| 道具材质质感延续 | Nano Banana 2/Pro | 擅长材质和纹理的视觉延续 |
| 快速出多个变体风格 | Nano Banana 2/Pro | 参考图敏感度高，连锁一致性好 |

> **最佳实践**：角色面部锚定用 GPT-Image，场景和道具细节用 Nano Banana。如果同一个角色需要生成多张不同状态的图，建议全程用同一个模型，避免跨模型导致的面部偏移。

---

## 五、批量生成策略

### 5.1 生成顺序原则

一个角色有 N 个状态时，按以下顺序生成：

1. **先生成"基准造型"的高质量参考图**（最清晰、最正面的那张）
2. **从造型变化最小的状态开始**（如只换了上衣的），作为基准图的第一张变体
3. **逐步增加差异**（发型变化 → 妆容变化 → 配饰变化 → 物理状态变化）
4. **每张新生成的图，都可以作为下一张的参考图**，保持连锁一致性

### 5.2 连锁一致性方法

```
基准图（日常装）
    ↓ 作为参考
变体1（只换西装，发型不变）
    ↓ 作为参考
变体2（西装 + 盘发）
    ↓ 作为参考
变体3（西装 + 盘发 + 伤妆）
```

这样每一步的变化都最小，模型更容易保持面部一致性。如果直接从基准图跳到"西装+盘发+伤妆+淋雨"，差异太大，面部容易跑偏。

### 5.3 场景批量生成

- 同一场景的多个状态，先生成"基准态"
- 夜景/凌乱态/空置态等，都以基准态为参考图生成
- 保持相机角度一致，只改光线和陈设

---

## 六、质量检查清单

生成每张变体图后，逐项检查：

**角色类**：
- [ ] 五官是否一致（眼型/鼻型/唇形/脸型）
- [ ] 体型是否一致
- [ ] 肤色是否一致
- [ ] 发型变化是否只改变了样式，发色底色没跑偏
- [ ] 服装/配饰是否按提示词生成

**场景类**：
- [ ] 空间布局是否一致（门窗/大件家具位置）
- [ ] 墙面/地板材质颜色是否一致
- [ ] 相机角度是否与参考图接近
- [ ] 光线/陈设变化是否符合目标状态

**道具类**：
- [ ] 整体形状是否一致
- [ ] 主色调是否一致
- [ ] 标志性设计特征是否保留
- [ ] 破损/旧化状态是否符合目标

---

## 七、与资产提取模块的衔接

### 7.1 输入来源

- **角色变体**：来自 asset-extraction-guide.md 的「造型明细表」，每一行 = 一个待生成的目标状态
- **场景变体**：来自「场景状态表」，每个状态 = 一个待生成的目标
- **道具变体**：来自「道具表」中 S级道具的「状态变化」列

### 7.2 输出用途

生成的变体图可用于：
- 美术参考手册
- 分镜提示词中的角色/场景/道具锚定（作为参考图传入）
- 视频生成的首帧参考
- 概念设计评审
