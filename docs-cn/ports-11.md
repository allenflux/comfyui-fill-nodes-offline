# ComfyUI\_Fill-Nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-10.md)　·　[下一页](ports-12.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [FL Image Overlay](#node-101) | `FL_ImageOverlay` | 13 / 0 | `IMAGE` |
| [FL Image Picker](#node-102) | `FL_ImagePicker` | 2 / 0 | `IMAGE` · `STRING` |
| [FL Image Randomizer](#node-103) | `FL_ImageRandomizer` | 4 / 0 | `IMAGE` · `PATH` · `STRING` |
| [FL Image Replace](#node-104) | `FL_ImageReplace` | 4 / 2 | `IMAGE` · `MASK` |
| [FL Image Selector](#node-105) | `FL_ImageSelector` | 2 / 0 | `IMAGE` |
| [FL Image Size](#node-106) | `FL_ImageDimensionDisplay` | 1 / 0 | `STRING` |
| [FL Image Slicer](#node-107) | `FL_ImageSlicer` | 3 / 0 | `IMAGE` |
| [FL Image To Mask](#node-108) | `FL_ImageToMask` | 2 / 0 | `MASK` |
| [FL Load Image](#node-109) | `FL_LoadImage` | 1 / 5 | `IMAGE` · `STRING` |
| [FL Padding Remover](#node-110) | `FL_PaddingRemover` | 7 / 0 | `IMAGE` |

<a name="node-101"></a>

### FL Image Overlay

工作流标识 `FL_ImageOverlay`　·　菜单 `🏵️Fill Nodes/Image`

```mermaid
flowchart LR
    N["FL Image Overlay"]
    A["base_image · IMAGE<br/>overlay_image · IMAGE<br/>mask · MASK<br/>x_offset · INT<br/>另有 9 项"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `base_image` | `IMAGE` | 图像批次 |
| 必填 | `overlay_image` | `IMAGE` | 图像批次 |
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `x_offset` | `INT` | -8192 ～ 8192 |
| 必填 | `y_offset` | `INT` | -8192 ～ 8192 |
| 必填 | `alignment` | `COMBO` | 下拉选项 |
| 必填 | `resize_overlay` | `COMBO` | 下拉选项 |
| 必填 | `blend_mode` | `COMBO` | `normal` / `multiply` / `screen` / `overlay` / `add` |
| 必填 | `opacity` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 必填 | `mask_feather` | `INT` | 0 ～ 100 |
| 必填 | `boundary_behavior` | `COMBO` | 下拉选项 |
| 必填 | `show_preview` | `BOOLEAN` | 布尔值 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

可作为工作流执行终点。

<a name="node-102"></a>

### FL Image Picker

工作流标识 `FL_ImagePicker`　·　菜单 `🏵️Fill Nodes/Image`

```mermaid
flowchart LR
    N["FL Image Picker"]
    A["images · IMAGE<br/>timeout_seconds · INT"] -->|必填| N
    N -->|输出| Z["selected_images · IMAGE<br/>selection_info · STRING<br/>selected_indexes · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `timeout_seconds` | `INT` | 30 ～ 3600 |
| 输出 1 | `selected_images` | `IMAGE` | 图像批次 |
| 输出 2 | `selection_info` | `STRING` | 文本 |
| 输出 3 | `selected_indexes` | `STRING` | 文本 |

<a name="node-103"></a>

### FL Image Randomizer

工作流标识 `FL_ImageRandomizer`　·　菜单 `🏵️Fill Nodes/Image`

```mermaid
flowchart LR
    N["FL Image Randomizer"]
    A["mode · COMBO<br/>directory_path · STRING<br/>seed · INT<br/>search_subdirectories · BOOLEAN"] -->|必填| N
    N -->|输出| Z["image_batch · IMAGE<br/>selected_path · PATH<br/>image_list · IMAGE<br/>filename · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mode` | `COMBO` | `Image` / `Video` |
| 必填 | `directory_path` | `STRING` | 文本 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `search_subdirectories` | `BOOLEAN` | 布尔值 |
| 输出 1 | `image_batch` | `IMAGE` | 图像批次 |
| 输出 2 | `selected_path` | `PATH` | — |
| 输出 3 | `image_list` | `IMAGE` | 列表 |
| 输出 4 | `filename` | `STRING` | 文本 |

<a name="node-104"></a>

### FL Image Replace

工作流标识 `FL_ImageReplace`　·　菜单 `🏵️Fill Nodes/Image`

```mermaid
flowchart LR
    N["FL Image Replace"]
    A["images · IMAGE<br/>replacement · IMAGE<br/>index · INT<br/>show_preview · BOOLEAN"] -->|必填| N
    B["masks · MASK<br/>replacement_mask · MASK"] -->|可选| N
    N -->|输出| Z["images · IMAGE<br/>masks · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `replacement` | `IMAGE` | 图像批次 |
| 必填 | `index` | `INT` | -100 ～ 9999 |
| 必填 | `show_preview` | `BOOLEAN` | 布尔值 |
| 可选 | `masks` | `MASK` | 遮罩 |
| 可选 | `replacement_mask` | `MASK` | 遮罩 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |
| 输出 2 | `masks` | `MASK` | 遮罩 |

可作为工作流执行终点。

<a name="node-105"></a>

### FL Image Selector

工作流标识 `FL_ImageSelector`　·　菜单 `🏵️Fill Nodes/Image`

```mermaid
flowchart LR
    N["FL Image Selector"]
    A["images · IMAGE<br/>indices · STRING"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `indices` | `STRING` | 文本 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-106"></a>

### FL Image Size

工作流标识 `FL_ImageDimensionDisplay`　·　菜单 `🏵️Fill Nodes/Image`

```mermaid
flowchart LR
    N["FL Image Size"]
    A["image · IMAGE"] -->|必填| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-107"></a>

### FL Image Slicer

工作流标识 `FL_ImageSlicer`　·　菜单 `🏵️Fill Nodes/Image`

```mermaid
flowchart LR
    N["FL Image Slicer"]
    A["image · IMAGE<br/>width_subdivisions · INT<br/>height_subdivisions · INT"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `width_subdivisions` | `INT` | 1 ～ 100 |
| 必填 | `height_subdivisions` | `INT` | 1 ～ 100 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-108"></a>

### FL Image To Mask

工作流标识 `FL_ImageToMask`　·　菜单 `🏵️Fill Nodes/Image`

```mermaid
flowchart LR
    N["FL Image To Mask"]
    A["image · IMAGE<br/>channel · COMBO"] -->|必填| N
    N -->|输出| Z["mask · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `channel` | `COMBO` | 下拉选项 |
| 输出 1 | `mask` | `MASK` | 遮罩 |

<a name="node-109"></a>

### FL Load Image

工作流标识 `FL_LoadImage`　·　菜单 `🏵️Fill Nodes/Image`

```mermaid
flowchart LR
    N["FL Load Image"]
    A["root_directory · STRING"] -->|必填| N
    B["selected_file · STRING<br/>image · COMBO<br/>load_settings · STRING<br/>width_override · INT<br/>另有 1 项"] -->|可选| N
    N -->|输出| Z["image · IMAGE<br/>file_path · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `root_directory` | `STRING` | 文本 |
| 可选 | `selected_file` | `STRING` | 文本 |
| 可选 | `image` | `COMBO` | 下拉选项 |
| 可选 | `load_settings` | `STRING` | 文本 |
| 可选 | `width_override` | `INT` | 接线输入 |
| 可选 | `height_override` | `INT` | 接线输入 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `file_path` | `STRING` | 文本 |

<a name="node-110"></a>

### FL Padding Remover

工作流标识 `FL_PaddingRemover`　·　菜单 `🏵️Fill Nodes/Image`

```mermaid
flowchart LR
    N["FL Padding Remover"]
    A["image · IMAGE<br/>tolerance · INT<br/>min_content_size · INT<br/>sides_trim · INT<br/>另有 3 项"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `tolerance` | `INT` | 0 ～ 255 |
| 必填 | `min_content_size` | `INT` | 1 ～ 1000 |
| 必填 | `sides_trim` | `INT` | 0 ～ 256 |
| 必填 | `top_bottom_trim` | `INT` | 0 ～ 256 |
| 必填 | `debug_view` | `BOOLEAN` | 布尔值 |
| 必填 | `use_gpu` | `BOOLEAN` | 布尔值 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-10.md)　·　[下一页](ports-12.md)
