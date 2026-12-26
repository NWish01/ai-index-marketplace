# 空间调度模板库（Spatial Templates）

可直接复制的六套模板 + 站位 JSON Schema。与 script-breakdown 输出模板（output-template.md）兼容：本库只做字段增强，不替换既有板块、时间体系与窗组织。

---

## 模板 A · 全局空间基准（全局锚定【空间锁】）

```text
【空间锁】
本场戏所有镜头共享同一套固定场景布局。以场景俯视站位图作为空间关系参考，以双人建立镜头作为画面构图与人物左右关系参考。场景中的门、窗、桌椅及其他固定参照物位置不变。
角色 A 始终位于场景左侧，角色 B 始终位于场景右侧，两人始终面对面。
A 与 B 的视线轴线固定；除非剧情明确安排人物或摄影机越轴，否则摄影机始终在轴线同一侧拍摄。
所有正反打镜头遵循同一套空间关系：A 看向画面右侧的 B，B 看向画面左侧的 A；过肩镜头中前景肩膀属于对应观察者，背景人物是其对话对象。
不得因切换景别而让人物无故换位、瞬间穿越参照物或改变身体朝向。
若剧情需要人物移动，必须先表现完整的移动过程，并在后续镜头继承移动后的新位置。
```

## 模板 B · MANDATORY SPATIAL CONTINUITY（长视频/同场景回切实测模板）

```text
MANDATORY SPATIAL CONTINUITY
The space never changes nor is it mirrored. CHARACTER A stands on the LEFT/RIGHT side of the frame and sits next to VISUAL FRAMEWORK. CHARACTER B occupies the opposite side. The window is behind CHARACTER. The door is at the bottom in DIRECTION. The camera remains on the same side of the 180 degree axis. Reverse shots maintain correct eyelines and background. Do not change seats, table orientation, direction of light or location of entrances.
```

中文对照：空间永不改变、不镜像；A 站在画面左/右侧、挨着某视觉框架；B 在对侧；窗在谁身后；门在底部哪个方向；相机保持在 180° 轴线同侧；反打保持正确视线与背景；不换座位、桌子朝向、光向、入口位置。

适用：长视频 beta（30s+）、多场次同场景回切、宣传片/短剧单场景。

## 模板 C · 机器可读站位 JSON（Schema）

```json
{
  "scene_id": "SCENE_012",
  "coordinate_system": { "origin": "room_center", "x_axis": "screen_right", "z_axis": "room_depth", "unit": "normalized" },
  "anchors": [
    { "id": "desk", "position": [0.0, 0.0, 0.0], "fixed": true },
    { "id": "door", "position": [0.0, 0.0, -0.9], "fixed": true }
  ],
  "characters": [
    { "id": "A", "position": [-0.65, 0.0, 0.0], "facing": "toward_B", "screen_side": "left" },
    { "id": "B", "position": [0.65, 0.0, 0.0], "facing": "toward_A", "screen_side": "right" }
  ],
  "continuity_rules": {
    "preserve_character_positions": true,
    "preserve_screen_direction": true,
    "preserve_180_degree_axis": true,
    "movement_requires_explicit_action": true
  }
}
```

**使用边界（必须写明）**：坐标仅用于示范数据结构，**Seedance 不读 JSON**。JSON 只做拆解端/平台端状态管理；喂模型前必须转换：①文字约束（模板 A/B）；②俯视站位图参考图；③关键帧。

字段说明：

| 字段 | 类型 | 说明 |
|---|---|---|
| scene_id | string | 场景唯一标识 |
| coordinate_system.origin | string | 原点参照物 |
| coordinate_system.x_axis | string | 画面左右轴（screen_right 为 +X） |
| coordinate_system.z_axis | string | 场景纵深轴 |
| coordinate_system.unit | string | 归一化坐标（normalized） |
| anchors[].id / position / fixed | string / number[3] / bool | 固定参照物，fixed=true 禁漂移 |
| characters[].id / position / facing / screen_side | string / number[3] / string / string | 角色站位/朝向/画面侧别 |
| continuity_rules | object | 四条布尔规则（角色位置保持/屏幕方向保持/180° 轴线保持/移动需显式动作） |

## 模板 D · 镜头级状态继承（每窗起止状态）

```text
镜头编号：Shot-04
开始状态：A 位于桌子左侧，站立，面向 B。
主要动作：A 起身，向桌子前方移动两步。
结束状态：A 位于桌子前方，距离 B 约 1.5 米；B 留在原位，持续注视 A。
摄影机：保持轴线同侧，不越轴。
本镜头必须保留的空间关系：A 左 B 右；桌子在两人之间；视线相对。
本镜头允许发生的变化：A 的位置从桌左移动到桌前（距离缩短）。
禁止发生的错误：无故换位、视线错位、瞬移、道具穿插、未经交代的越轴。
```

落地：分镜明细表可新增"结束状态"列（或每窗提示词内以"结束状态："行承载）；切镜延续五要素（位置/朝向/动量/伤势/攻击方向）由该字段直接供给。

## 模板 E · 空间专项负面词库

```text
负面：越轴，人物站位交换，左右反转，前后遮挡错乱，角色穿模，家具漂移，透视突变，空间崩塌，
角色身份互换，人物无理由瞬移，地面比例错乱，凭空多出物体。
```

仙侠/武戏追加（v2.10 既有）：禁止隔空挥拳、拳脚穿透、无接触自行后退、悬浮；画面中只有角色列表，禁止外形一致的分身。

使用纪律：每窗只取 3-5 条高频项 + 本段特例；长负面清单会与主指令竞争（v2.10 规则）。

## 模板 F · 资产映射分工（参考图职责分离）

```text
角色图（@character_a / @character_b）：只负责人物身份、面部、服装——解决"这是谁"。
站位图（@location_map / @ImageN 俯视图）：只负责场景布局、人物位置、朝向与轴线——解决"他站在哪"。
分镜关键帧（@storyboard / @ImageN）：只负责特定镜头构图、景别、摄影机视角——解决"这个镜头怎么拍"。
动作参考视频（@VideoN）：只借动作节奏/摄影机运动，声明不继承其中的人物与场景。
```

官方规则补充：
- blockout 参考须"只用于镜头顺序/机位/运动/时机，不复制 blockout 材质或角色外观"；
- **移除运动路径、轴线、相机锥体**——防止示意图元素（坐标线、箭头、编号）被生成进成片首帧；
- 俯视图与实际电影画面分开使用。

## 组合建议

| 场景类型 | 必用模板 | 追加 |
|---|---|---|
| 双人对话 | A + C + E | D（每镜） |
| 双人对峙/武戏 | A + C + E | D + 武戏物理锁（v2.10） |
| 多人群像（≥3） | A + B + C + E | D + 方案 B 3D Blockout |
| 多场次同场景回切 | A + B + C + E | 每段 prompt 原文复制全局空间约束 |
