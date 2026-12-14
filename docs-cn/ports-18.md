# ComfyUI\_Fill-Nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-17.md)　·　[下一页](ports-19.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [FL Show Text](#node-171) | `FL_ShowText` | 1 / 0 | `STRING` |
| [FL String To Lora Name](#node-172) | `FL_StringToLoraName` | 1 / 0 | `COMBO` |
| [FL Switch](#node-173) | `FL_Switch` | 3 / 0 | `*` |
| [FL Switch Big](#node-174) | `FL_Switch_Big` | 7 / 5 | `*` |
| [FL System Check](#node-175) | `FL_SystemCheck` | 0 / 0 | 执行终点 |
| [FL Unload All Models](#node-176) | `FL_UnloadAllModels` | 1 / 0 | `*` |
| [FL Unload Model](#node-177) | `FL_UnloadModel` | 1 / 1 | `*` |
| [FL Video CropMask](#node-178) | `FL_VideoCropMask` | 6 / 0 | `IMAGE` · `CROP_DATA` |
| [FL Ascii](#node-179) | `FL_Ascii` | 6 / 4 | `IMAGE` |
| [FL Depth Blur](#node-180) | `FL_DepthBlur` | 17 / 1 | `IMAGE` · `MASK` |

<a name="node-171"></a>

### FL Show Text

工作流标识 `FL_ShowText`　·　菜单 `🏵️Fill Nodes/Utility`

```mermaid
flowchart LR
    N["FL Show Text"]
    A["text · STRING"] -->|必填| N
    N -->|输出| Z["text · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 接线输入 |
| 输出 1 | `text` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-172"></a>

### FL String To Lora Name

工作流标识 `FL_StringToLoraName`　·　菜单 `🏵️Fill Nodes/Utility`

```mermaid
flowchart LR
    N["FL String To Lora Name"]
    A["lora_name · STRING"] -->|必填| N
    N -->|输出| Z["lora_name · COMBO"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `lora_name` | `STRING` | 文本 |
| 输出 1 | `lora_name` | `COMBO` | 下拉选项 |

<a name="node-173"></a>

### FL Switch

工作流标识 `FL_Switch`　·　菜单 `🏵️Fill Nodes/Utility`

```mermaid
flowchart LR
    N["FL Switch"]
    A["switch · BOOLEAN<br/>on_false · *<br/>on_true · *"] -->|必填| N
    N -->|输出| Z["*"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `switch` | `BOOLEAN` | 布尔值 |
| 必填 | `on_false` | `*` | 通配类型 |
| 必填 | `on_true` | `*` | 通配类型 |
| 输出 1 | `*` | `*` | 通配类型 |

<a name="node-174"></a>

### FL Switch Big

工作流标识 `FL_Switch_Big`　·　菜单 `🏵️Fill Nodes/Utility`

```mermaid
flowchart LR
    N["FL Switch Big"]
    A["switch_condition · STRING<br/>case_1 · STRING<br/>case_2 · STRING<br/>case_3 · STRING<br/>另有 3 项"] -->|必填| N
    B["input_1 · *<br/>input_2 · *<br/>input_3 · *<br/>input_4 · *<br/>另有 1 项"] -->|可选| N
    N -->|输出| Z["output · *"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `switch_condition` | `STRING` | 文本 |
| 必填 | `case_1` | `STRING` | 文本 |
| 必填 | `case_2` | `STRING` | 文本 |
| 必填 | `case_3` | `STRING` | 文本 |
| 必填 | `case_4` | `STRING` | 文本 |
| 必填 | `case_5` | `STRING` | 文本 |
| 必填 | `input_default` | `*` | 通配类型 |
| 可选 | `input_1` | `*` | 通配类型 |
| 可选 | `input_2` | `*` | 通配类型 |
| 可选 | `input_3` | `*` | 通配类型 |
| 可选 | `input_4` | `*` | 通配类型 |
| 可选 | `input_5` | `*` | 通配类型 |
| 输出 1 | `output` | `*` | 通配类型 |

<a name="node-175"></a>

### FL System Check

工作流标识 `FL_SystemCheck`　·　菜单 `🏵️Fill Nodes/Utility`

```mermaid
flowchart LR
    N["FL System Check"]
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

可作为工作流执行终点。

<a name="node-176"></a>

### FL Unload All Models

工作流标识 `FL_UnloadAllModels`　·　菜单 `🏵️Fill Nodes/Utility`

```mermaid
flowchart LR
    N["FL Unload All Models"]
    A["value · *"] -->|必填| N
    N -->|输出| Z["*"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `value` | `*` | 通配类型 |
| 输出 1 | `*` | `*` | 通配类型 |

<a name="node-177"></a>

### FL Unload Model

工作流标识 `FL_UnloadModel`　·　菜单 `🏵️Fill Nodes/Utility`

```mermaid
flowchart LR
    N["FL Unload Model"]
    A["value · *"] -->|必填| N
    B["model · *"] -->|可选| N
    N -->|输出| Z["*"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `value` | `*` | 通配类型 |
| 可选 | `model` | `*` | 通配类型 |
| 输出 1 | `*` | `*` | 通配类型 |

<a name="node-178"></a>

### FL Video CropMask

工作流标识 `FL_VideoCropMask`　·　菜单 `🏵️Fill Nodes/Utility`

```mermaid
flowchart LR
    N["FL Video CropMask"]
    A["video · IMAGE<br/>mask · IMAGE<br/>output_width · INT<br/>output_height · INT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["cropped_video · IMAGE<br/>mask · IMAGE<br/>original_video · IMAGE<br/>crop_data · CROP_DATA"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `video` | `IMAGE` | 图像批次 |
| 必填 | `mask` | `IMAGE` | 图像批次 |
| 必填 | `output_width` | `INT` | 64 ～ 2048 |
| 必填 | `output_height` | `INT` | 64 ～ 2048 |
| 必填 | `padding` | `INT` | 0 ～ 100 |
| 必填 | `smoothing_factor` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `cropped_video` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `IMAGE` | 图像批次 |
| 输出 3 | `original_video` | `IMAGE` | 图像批次 |
| 输出 4 | `crop_data` | `CROP_DATA` | — |

<a name="node-179"></a>

### FL Ascii

工作流标识 `FL_Ascii`　·　菜单 `🏵️Fill Nodes/VFX`

```mermaid
flowchart LR
    N["FL Ascii"]
    A["image · IMAGE<br/>spacing · INT<br/>font_size · INT<br/>characters · STRING<br/>另有 2 项"] -->|必填| N
    B["envelope · FL_AUDIO_ENVELOPE<br/>blend_intensity · FLOAT<br/>invert · BOOLEAN<br/>mask · IMAGE"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `spacing` | `INT` | 整数 |
| 必填 | `font_size` | `INT` | 整数 |
| 必填 | `characters` | `STRING` | 文本 |
| 必填 | `font` | `COMBO` | 下拉选项 |
| 必填 | `sequence_toggle` | `BOOLEAN` | 布尔值 |
| 可选 | `envelope` | `FL_AUDIO_ENVELOPE` | — |
| 可选 | `blend_intensity` | `FLOAT` | 0.0 ～ 2.0 |
| 可选 | `invert` | `BOOLEAN` | 布尔值 |
| 可选 | `mask` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-180"></a>

### FL Depth Blur

工作流标识 `FL_DepthBlur`　·　菜单 `🏵️Fill Nodes/VFX`

```mermaid
flowchart LR
    N["FL Depth Blur"]
    A["image · IMAGE<br/>depth_map · IMAGE<br/>focal_depth · FLOAT<br/>focal_range · FLOAT<br/>另有 13 项"] -->|必填| N
    B["protect_mask · MASK"] -->|可选| N
    N -->|输出| Z["image · IMAGE<br/>blur_amount_viz · IMAGE<br/>in_focus_mask · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `depth_map` | `IMAGE` | 图像批次 |
| 必填 | `focal_depth` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `focal_range` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `max_blur` | `FLOAT` | 0.0 ～ 64.0 |
| 必填 | `depth_invert` | `BOOLEAN` | 布尔值 |
| 必填 | `falloff_curve` | `COMBO` | 下拉选项 |
| 必填 | `near_blur_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `far_blur_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `blur_mode` | `COMBO` | 下拉选项 |
| 必填 | `quality_steps` | `INT` | 4 ～ 24 |
| 必填 | `depth_smoothing` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `depth_remap_low` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `depth_remap_high` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `bokeh_brightness_boost` | `FLOAT` | 1.0 ～ 4.0 |
| 必填 | `mask_feather` | `FLOAT` | 0.0 ～ 32.0 |
| 必填 | `show_preview` | `BOOLEAN` | 布尔值 |
| 可选 | `protect_mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `blur_amount_viz` | `IMAGE` | 图像批次 |
| 输出 3 | `in_focus_mask` | `MASK` | 遮罩 |

可作为工作流执行终点。

[返回节点索引](../README.md#catalog)　·　[上一页](ports-17.md)　·　[下一页](ports-19.md)
