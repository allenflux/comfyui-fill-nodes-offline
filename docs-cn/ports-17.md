# ComfyUI\_Fill-Nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-16.md)　·　[下一页](ports-18.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [FL JavaScript](#node-161) | `FL_JS` | 2 / 0 | 无输出端口 |
| [FL Math](#node-162) | `FL_Math` | 4 / 0 | `INT` · `FLOAT` |
| [FL Model Inspector](#node-163) | `FL_ModelInspector` | 4 / 0 | `STRING` · `MODEL` |
| [FL Padding](#node-164) | `FL_Padding` | 9 / 0 | `IMAGE` |
| [FL Paste By Mask](#node-165) | `FL_PasteByMask` | 6 / 1 | `IMAGE` |
| [FL Paste On Canvas](#node-166) | `FL_PasteOnCanvas` | 11 / 2 | `IMAGE` |
| [FL Path Type Checker](#node-167) | `FL_PathTypeChecker` | 1 / 0 | `PATH` |
| [FL Random Number](#node-168) | `FL_RandomNumber` | 0 / 3 | `INT` · `FLOAT` |
| [FL SDUltimate Slices](#node-169) | `FL_SDUltimate_Slices` | 3 / 0 | `IMAGE` · `INT` · `FLOAT` |
| [FL Separate Mask Components](#node-170) | `FL_SeparateMaskComponents` | 1 / 0 | `IMAGE` · `MASK_MAPPING` |

<a name="node-161"></a>

### FL JavaScript

工作流标识 `FL_JS`　·　菜单 `🏵️Fill Nodes/Utility`

```mermaid
flowchart LR
    N["FL JavaScript"]
    A["event · COMBO<br/>javascript · STRING"] -->|必填| N
    N --> Z["无数据输出端口"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `event` | `COMBO` | 下拉选项 |
| 必填 | `javascript` | `STRING` | 文本 |

<a name="node-162"></a>

### FL Math

工作流标识 `FL_Math`　·　菜单 `🏵️Fill Nodes/Utility`

```mermaid
flowchart LR
    N["FL Math"]
    A["A · FLOAT<br/>B · FLOAT<br/>C · FLOAT<br/>equation · STRING"] -->|必填| N
    N -->|输出| Z["INT<br/>FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `A` | `FLOAT` | -1000000 ～ 1000000 |
| 必填 | `B` | `FLOAT` | -1000000 ～ 1000000 |
| 必填 | `C` | `FLOAT` | -1000000 ～ 1000000 |
| 必填 | `equation` | `STRING` | 文本 |
| 输出 1 | `INT` | `INT` | 整数 |
| 输出 2 | `FLOAT` | `FLOAT` | 浮点数 |

<a name="node-163"></a>

### FL Model Inspector

工作流标识 `FL_ModelInspector`　·　菜单 `🏵️Fill Nodes/Utility`

```mermaid
flowchart LR
    N["FL Model Inspector"]
    A["ckpt_path · STRING<br/>include_state_dict · BOOLEAN<br/>include_layer_details · BOOLEAN<br/>show_all_keys · BOOLEAN"] -->|必填| N
    N -->|输出| Z["model_info · STRING<br/>model · MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `ckpt_path` | `STRING` | 文本 |
| 必填 | `include_state_dict` | `BOOLEAN` | 布尔值 |
| 必填 | `include_layer_details` | `BOOLEAN` | 布尔值 |
| 必填 | `show_all_keys` | `BOOLEAN` | 布尔值 |
| 输出 1 | `model_info` | `STRING` | 文本 |
| 输出 2 | `model` | `MODEL` | 扩散模型 |

<a name="node-164"></a>

### FL Padding

工作流标识 `FL_Padding`　·　菜单 `🏵️Fill Nodes/Utility`

```mermaid
flowchart LR
    N["FL Padding"]
    A["image · IMAGE<br/>padding_left · INT<br/>padding_right · INT<br/>padding_top · INT<br/>另有 5 项"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `padding_left` | `INT` | 0 ～ 4096 |
| 必填 | `padding_right` | `INT` | 0 ～ 4096 |
| 必填 | `padding_top` | `INT` | 0 ～ 4096 |
| 必填 | `padding_bottom` | `INT` | 0 ～ 4096 |
| 必填 | `red` | `INT` | 0 ～ 255 |
| 必填 | `green` | `INT` | 0 ～ 255 |
| 必填 | `blue` | `INT` | 0 ～ 255 |
| 必填 | `include_alpha` | `BOOLEAN` | 布尔值 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-165"></a>

### FL Paste By Mask

工作流标识 `FL_PasteByMask`　·　菜单 `🏵️Fill Nodes/Utility`

```mermaid
flowchart LR
    N["FL Paste By Mask"]
    A["image_base · IMAGE<br/>image_to_paste · IMAGE<br/>mask · IMAGE<br/>resize_behavior · COMBO<br/>另有 2 项"] -->|必填| N
    B["mask_mapping_optional · MASK_MAPPING"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image_base` | `IMAGE` | 图像批次 |
| 必填 | `image_to_paste` | `IMAGE` | 图像批次 |
| 必填 | `mask` | `IMAGE` | 图像批次 |
| 必填 | `resize_behavior` | `COMBO` | 下拉选项 |
| 必填 | `blend_mode` | `COMBO` | 下拉选项 |
| 必填 | `feather_amount` | `INT` | 0 ～ 100 |
| 可选 | `mask_mapping_optional` | `MASK_MAPPING` | — |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-166"></a>

### FL Paste On Canvas

工作流标识 `FL_PasteOnCanvas`　·　菜单 `🏵️Fill Nodes/Utility`

```mermaid
flowchart LR
    N["FL Paste On Canvas"]
    A["image · IMAGE<br/>canvas_width · INT<br/>canvas_height · INT<br/>background_red · INT<br/>另有 7 项"] -->|必填| N
    B["mask · IMAGE<br/>bg_image_optional · IMAGE"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `canvas_width` | `INT` | 64 ～ 4096 |
| 必填 | `canvas_height` | `INT` | 64 ～ 4096 |
| 必填 | `background_red` | `INT` | 0 ～ 255 |
| 必填 | `background_green` | `INT` | 0 ～ 255 |
| 必填 | `background_blue` | `INT` | 0 ～ 255 |
| 必填 | `padding` | `INT` | 0 ～ 512 |
| 必填 | `resize_algorithm` | `COMBO` | 下拉选项 |
| 必填 | `include_alpha` | `BOOLEAN` | 布尔值 |
| 必填 | `use_full_mask` | `BOOLEAN` | 布尔值 |
| 必填 | `show_preview` | `BOOLEAN` | 布尔值 |
| 可选 | `mask` | `IMAGE` | 图像批次 |
| 可选 | `bg_image_optional` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

可作为工作流执行终点。

<a name="node-167"></a>

### FL Path Type Checker

工作流标识 `FL_PathTypeChecker`　·　菜单 `🏵️Fill Nodes/Utility`

```mermaid
flowchart LR
    N["FL Path Type Checker"]
    A["input_path · STRING"] -->|必填| N
    N -->|输出| Z["PATH"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `input_path` | `STRING` | 文本 |
| 输出 1 | `PATH` | `PATH` | — |

<a name="node-168"></a>

### FL Random Number

工作流标识 `FL_RandomNumber`　·　菜单 `🏵️Fill Nodes/Utility`

```mermaid
flowchart LR
    N["FL Random Number"]
    B["min_value · FLOAT<br/>max_value · FLOAT<br/>seed · INT"] -->|可选| N
    N -->|输出| Z["INT<br/>FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `min_value` | `FLOAT` | -1000000.0 ～ 1000000.0 |
| 可选 | `max_value` | `FLOAT` | -1000000.0 ～ 1000000.0 |
| 可选 | `seed` | `INT` | 0 ～ 1000000 |
| 输出 1 | `INT` | `INT` | 整数 |
| 输出 2 | `FLOAT` | `FLOAT` | 浮点数 |

<a name="node-169"></a>

### FL SDUltimate Slices

工作流标识 `FL_SDUltimate_Slices`　·　菜单 `🏵️Fill Nodes/Utility`

```mermaid
flowchart LR
    N["FL SDUltimate Slices"]
    A["image · IMAGE<br/>slicing · COMBO<br/>multiplier · FLOAT"] -->|必填| N
    N -->|输出| Z["image · IMAGE<br/>slice_width · INT<br/>slice_height · INT<br/>multiplier · FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `slicing` | `COMBO` | 下拉选项 |
| 必填 | `multiplier` | `FLOAT` | 1.0 ～ 4.0 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `slice_width` | `INT` | 整数 |
| 输出 3 | `slice_height` | `INT` | 整数 |
| 输出 4 | `multiplier` | `FLOAT` | 浮点数 |

<a name="node-170"></a>

### FL Separate Mask Components

工作流标识 `FL_SeparateMaskComponents`　·　菜单 `🏵️Fill Nodes/Utility`

```mermaid
flowchart LR
    N["FL Separate Mask Components"]
    A["mask · IMAGE"] -->|必填| N
    N -->|输出| Z["IMAGE<br/>MASK_MAPPING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `MASK_MAPPING` | `MASK_MAPPING` | — |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-16.md)　·　[下一页](ports-18.md)
