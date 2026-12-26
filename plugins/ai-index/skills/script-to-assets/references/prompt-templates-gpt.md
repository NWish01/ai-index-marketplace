# GPT Image 2 / 2.5 提示词模板（英文）

适用：角色肖像/高保真人物。语法用英文；画幅：角色 3:4、场景 16:9、道具 1:1。

## 模板 A：基准图·文生图

```text
[Full-scene / Character / Product shot] of [subject + identity anchors: appearance, costume, props].
[Composition: first visual → secondary → framing, negative space].
[Lighting + palette]. [Style: realistic East Asian xianxia cinematic look, film still, macro detail where applicable].
[Ratio]. Negative: no text, no watermark, no modern elements.
```

示例（角色基准）：
```text
Character concept of a 17-year-old xianxia sword disciple. Sharp eyebrows, black hair in a simple topknot, lean build; faded indigo coarse-cloth robe, cloth belt, an ancient mottled sword at his waist. Standing at a cloud-sea pavilion, looking outward, 3/4 body shot. Soft morning light, grey-blue palette. Style: realistic East Asian xianxia cinematic look, film still, 3:4. Negative: no text, no watermark, no modern elements.
```

示例（道具基准）：
```text
Product shot of an antique Chinese xianxia sword. Mottled, age-worn blade with faint oxidation spots, no ornament; hilt wrapped in old dark cloth, simple and unadorned; slight patina. Lying diagonally on grey stone, sea-of-clouds bokeh background. Soft morning light, grey-blue palette. Realistic metal texture, macro detail, 1:1. Negative: no text, no watermark, no modern elements.
```

## 模板 B：状态变体·图生图

```text
Keep the [identity anchors: face, build, costume, pose, camera] of the reference image unchanged. Only change: [single state variable: wound/blood/sheathed sword/glowing sword intent/…]. Same shot, same lighting direction, realistic texture. [Ratio]. Negative: no text, no watermark.
```

示例：
```text
Keep the boy's face, lean build, topknot and faded indigo robe unchanged. Only change: bloodstains spreading from a torn left shoulder; gritted teeth, sweat on brow; the mottled sword lowered in his hand. Same camera and lighting, realistic xianxia texture, 3:4. No text, no watermark.
```
