# ComfyUI\_Fill-Nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-23.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [FL Grad Generator](#node-231) | `FL_GradGenerator` | 5 / 0 | `IMAGE` |
| [FL NFT Generator](#node-232) | `FL_NFTGenerator` | 2 / 0 | `IMAGE` |
| [FL Video Recompose](#node-233) | `FL_VideoRecompose` | 3 / 0 | `IMAGE` |
| [FL BulletHell Game](#node-234) | `FL_BulletHellGame` | 0 / 0 | 无输出端口 |
| [FL Tetris Game](#node-235) | `FL_TetrisGame` | 0 / 0 | 无输出端口 |
| [FL Random Shape Generator](#node-236) | `FL_RandomShapeGenerator` | 12 / 1 | `IMAGE` · `LATENT` |

<a name="node-231"></a>

### FL Grad Generator

工作流标识 `FL_GradGenerator`　·　菜单 `🏵️Fill Nodes/experiments`

```mermaid
flowchart LR
    N["FL Grad Generator"]
    A["width · INT<br/>height · INT<br/>color_mode · COMBO<br/>interpolation · COMBO<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `width` | `INT` | 64 ～ 4096 |
| 必填 | `height` | `INT` | 64 ～ 4096 |
| 必填 | `color_mode` | `COMBO` | 下拉选项 |
| 必填 | `interpolation` | `COMBO` | `Linear` / `Ease In` / `Ease Out` / `Ease In-Out` |
| 必填 | `gradient_colors` | `STRING` | 文本 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-232"></a>

### FL NFT Generator

工作流标识 `FL_NFTGenerator`　·　菜单 `🏵️Fill Nodes/experiments`

```mermaid
flowchart LR
    N["FL NFT Generator"]
    A["folder_path · STRING<br/>dummy_seed · INT"] -->|必填| N
    N -->|输出| Z["IMAGE<br/>IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `folder_path` | `STRING` | 文本 |
| 必填 | `dummy_seed` | `INT` | 0 ～ 1000000 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-233"></a>

### FL Video Recompose

工作流标识 `FL_VideoRecompose`　·　菜单 `🏵️Fill Nodes/experiments`

```mermaid
flowchart LR
    N["FL Video Recompose"]
    A["original_video · IMAGE<br/>cropped_video · IMAGE<br/>crop_data · CROP_DATA"] -->|必填| N
    N -->|输出| Z["output_video · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `original_video` | `IMAGE` | 图像批次 |
| 必填 | `cropped_video` | `IMAGE` | 图像批次 |
| 必填 | `crop_data` | `CROP_DATA` | — |
| 输出 1 | `output_video` | `IMAGE` | 图像批次 |

<a name="node-234"></a>

### FL BulletHell Game

工作流标识 `FL_BulletHellGame`　·　菜单 `🏵️Fill Nodes/games`

```mermaid
flowchart LR
    N["FL BulletHell Game"]
    N --> Z["无数据输出端口"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

<a name="node-235"></a>

### FL Tetris Game

工作流标识 `FL_TetrisGame`　·　菜单 `🏵️Fill Nodes/games`

```mermaid
flowchart LR
    N["FL Tetris Game"]
    N --> Z["无数据输出端口"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

<a name="node-236"></a>

### FL Random Shape Generator

工作流标识 `FL_RandomShapeGenerator`　·　菜单 `🏵️Fill Nodes/utility`

```mermaid
flowchart LR
    N["FL Random Shape Generator"]
    A["width · INT<br/>height · INT<br/>batch_size · INT<br/>num_shapes · INT<br/>另有 8 项"] -->|必填| N
    B["vae · VAE"] -->|可选| N
    N -->|输出| Z["image · IMAGE<br/>latent · LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `width` | `INT` | 64 ～ 4096 |
| 必填 | `height` | `INT` | 64 ～ 4096 |
| 必填 | `batch_size` | `INT` | 1 ～ 64 |
| 必填 | `num_shapes` | `INT` | 1 ～ 100 |
| 必填 | `min_shape_size` | `INT` | 5 ～ 500 |
| 必填 | `max_shape_size` | `INT` | 10 ～ 1000 |
| 必填 | `shape_types` | `COMBO` | 下拉选项 |
| 必填 | `color_mode` | `COMBO` | 下拉选项 |
| 必填 | `opacity_min` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `opacity_max` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `background_color` | `COMBO` | 下拉选项 |
| 必填 | `seed` | `INT` | 整数 |
| 可选 | `vae` | `VAE` | 图像编解码器 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `latent` | `LATENT` | 潜空间样本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-23.md)
