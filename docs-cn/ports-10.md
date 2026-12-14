# ComfyUI\_Fill-Nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-09.md)　·　[下一页](ports-11.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [FL Image Add To Batch](#node-91) | `FL_ImageAddToBatch` | 2 / 0 | `IMAGE` |
| [FL Image Adjuster](#node-92) | `FL_ImageAdjuster` | 6 / 0 | `IMAGE` |
| [FL Image Aspect Cropper](#node-93) | `FL_ImageAspectCropper` | 3 / 0 | `IMAGE` |
| [FL Image Batch](#node-94) | `FL_ImageBatch` | 3 / 0 | `IMAGE` |
| [FL Image Batch To Grid](#node-95) | `FL_ImageBatchToGrid` | 2 / 0 | `IMAGE` |
| [FL Image Batch To Image List](#node-96) | `FL_ImageBatchToImageList` | 1 / 0 | `IMAGE` |
| [FL Image Blank](#node-97) | `FL_ImageBlank` | 5 / 0 | `IMAGE` |
| [FL Image Crop](#node-98) | `FL_ImageCrop` | 3 / 0 | `IMAGE` |
| [FL Image List To Image Batch](#node-99) | `FL_ImageListToImageBatch` | 1 / 0 | `IMAGE` |
| [FL Image Notes](#node-100) | `FL_ImageNotes` | 7 / 0 | `IMAGE` |

<a name="node-91"></a>

### FL Image Add To Batch

工作流标识 `FL_ImageAddToBatch`　·　菜单 `🏵️Fill Nodes/Image`

```mermaid
flowchart LR
    N["FL Image Add To Batch"]
    A["images1 · IMAGE<br/>images2 · IMAGE"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images1` | `IMAGE` | 图像批次 |
| 必填 | `images2` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-92"></a>

### FL Image Adjuster

工作流标识 `FL_ImageAdjuster`　·　菜单 `🏵️Fill Nodes/Image`

```mermaid
flowchart LR
    N["FL Image Adjuster"]
    A["image · IMAGE<br/>hue · FLOAT<br/>saturation · FLOAT<br/>brightness · FLOAT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `hue` | `FLOAT` | -180 ～ 180 |
| 必填 | `saturation` | `FLOAT` | -100 ～ 100 |
| 必填 | `brightness` | `FLOAT` | -100 ～ 100 |
| 必填 | `contrast` | `FLOAT` | -100 ～ 100 |
| 必填 | `sharpness` | `FLOAT` | 0 ～ 100 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

可作为工作流执行终点。

<a name="node-93"></a>

### FL Image Aspect Cropper

工作流标识 `FL_ImageAspectCropper`　·　菜单 `🏵️Fill Nodes/Image`

```mermaid
flowchart LR
    N["FL Image Aspect Cropper"]
    A["images · IMAGE<br/>aspect_ratio_w · INT<br/>aspect_ratio_h · INT"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `aspect_ratio_w` | `INT` | 1 ～ 100 |
| 必填 | `aspect_ratio_h` | `INT` | 1 ～ 100 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-94"></a>

### FL Image Batch

工作流标识 `FL_ImageBatch`　·　菜单 `🏵️Fill Nodes/Image`

```mermaid
flowchart LR
    N["FL Image Batch"]
    A["inputcount · INT<br/>image_1 · IMAGE<br/>image_2 · IMAGE"] -->|必填| N
    N -->|输出| Z["images · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `inputcount` | `INT` | 2 ～ 100 |
| 必填 | `image_1` | `IMAGE` | 图像批次 |
| 必填 | `image_2` | `IMAGE` | 图像批次 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |

<a name="node-95"></a>

### FL Image Batch To Grid

工作流标识 `FL_ImageBatchToGrid`　·　菜单 `🏵️Fill Nodes/Image`

```mermaid
flowchart LR
    N["FL Image Batch To Grid"]
    A["images · IMAGE<br/>images_per_row · INT"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `images_per_row` | `INT` | 1 ～ 20 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-96"></a>

### FL Image Batch To Image List

工作流标识 `FL_ImageBatchToImageList`　·　菜单 `🏵️Fill Nodes/Image`

```mermaid
flowchart LR
    N["FL Image Batch To Image List"]
    A["image · IMAGE"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 列表 |

<a name="node-97"></a>

### FL Image Blank

工作流标识 `FL_ImageBlank`　·　菜单 `🏵️Fill Nodes/Image`

```mermaid
flowchart LR
    N["FL Image Blank"]
    A["width · INT<br/>height · INT<br/>red · INT<br/>green · INT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `width` | `INT` | 64 ～ 8192 |
| 必填 | `height` | `INT` | 64 ～ 8192 |
| 必填 | `red` | `INT` | 0 ～ 255 |
| 必填 | `green` | `INT` | 0 ～ 255 |
| 必填 | `blue` | `INT` | 0 ～ 255 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-98"></a>

### FL Image Crop

工作流标识 `FL_ImageCrop`　·　菜单 `🏵️Fill Nodes/Image`

```mermaid
flowchart LR
    N["FL Image Crop"]
    A["image · IMAGE<br/>crop_direction · COMBO<br/>crop_amount · INT"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `crop_direction` | `COMBO` | 下拉选项 |
| 必填 | `crop_amount` | `INT` | 1 ～ 2048 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-99"></a>

### FL Image List To Image Batch

工作流标识 `FL_ImageListToImageBatch`　·　菜单 `🏵️Fill Nodes/Image`

```mermaid
flowchart LR
    N["FL Image List To Image Batch"]
    A["images · IMAGE"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-100"></a>

### FL Image Notes

工作流标识 `FL_ImageNotes`　·　菜单 `🏵️Fill Nodes/Image`

```mermaid
flowchart LR
    N["FL Image Notes"]
    A["images · IMAGE<br/>text · STRING<br/>bar_height · INT<br/>text_size · INT<br/>另有 3 项"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `bar_height` | `INT` | 10 ～ 200 |
| 必填 | `text_size` | `INT` | 10 ～ 100 |
| 必填 | `border` | `INT` | 0 ～ 200 |
| 必填 | `word_wrap` | `COMBO` | 下拉选项 |
| 必填 | `bar_position` | `COMBO` | 下拉选项 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-09.md)　·　[下一页](ports-11.md)
