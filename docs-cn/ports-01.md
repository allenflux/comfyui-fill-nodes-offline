# ComfyUI\_Fill-Nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[下一页](ports-02.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [FL Krea Reference](#node-1) | `FL_KreaReference` | 9 / 0 | `FL_KREA_REFERENCE` |
| [FL Krea Reference Guider](#node-2) | `FL_KreaReferenceGuider` | 4 / 3 | `GUIDER` · `MODEL` · `CONDITIONING` |
| [FL KSampler SEG Krea](#node-3) | `FL_KsamplerSEG_Krea` | 7 / 0 | `MODEL` · `SEG_REGIONS` · `CONDITIONING` |
| [FL Layered Parallax](#node-4) | `FL_LayeredParallax` | 9 / 11 | `IMAGE` |
| [FL Parallax Depth Sources](#node-5) | `FL_ParallaxDepthSources` | 2 / 0 | `IMAGE` |
| [FL Parallax Layer](#node-6) | `FL_ParallaxLayer` | 6 / 1 | `FL_PARALLAX_LAYER` · `IMAGE` |
| [FL Parallax Stack From RGBA Batch](#node-7) | `FL_ParallaxStackFromBatch` | 3 / 0 | `FL_PARALLAX_STACK` |
| [FL Image Layer Planner](#node-8) | `FL_PosterLayerPlanner` | 5 / 2 | `FL_POSTER_LAYER_PLAN` · `STRING` |
| [FL Poster Layers](#node-9) | `FL_PosterLayers` | 11 / 0 | `FL_PARALLAX_STACK` |
| [FL\_PosterLayerAsset](#node-10) | `FL_PosterLayerAsset` | 2 / 0 | `FL_POSTER_LAYER_ASSET` |

<a name="node-1"></a>

### FL Krea Reference

工作流标识 `FL_KreaReference`　·　菜单 `Fill Nodes/Conditioning`

```mermaid
flowchart LR
    N["FL Krea Reference"]
    A["image · IMAGE<br/>enabled · BOOLEAN<br/>role · COMBO<br/>weight · FLOAT<br/>另有 5 项"] -->|必填| N
    N -->|输出| Z["reference · FL_KREA_REFERENCE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `enabled` | `BOOLEAN` | 布尔值 |
| 必填 | `role` | `COMBO` | 下拉选项 |
| 必填 | `weight` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `resolution` | `COMBO` | 下拉选项 |
| 必填 | `start` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `end` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `fade` | `FLOAT` | 0.0 ～ 0.5 |
| 必填 | `reference_mode` | `COMBO` | 下拉选项 |
| 输出 1 | `reference` | `FL_KREA_REFERENCE` | — |

<a name="node-2"></a>

### FL Krea Reference Guider

工作流标识 `FL_KreaReferenceGuider`　·　菜单 `Fill Nodes/Conditioning`

```mermaid
flowchart LR
    N["FL Krea Reference Guider"]
    A["model · MODEL<br/>clip · CLIP<br/>prompt · STRING<br/>influence · FLOAT"] -->|必填| N
    B["references · COMFY_AUTOGROW_V3<br/>blend_mode · COMBO<br/>average_amount · FLOAT"] -->|可选| N
    N -->|输出| Z["GUIDER<br/>MODEL<br/>CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `influence` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `references` | `COMFY_AUTOGROW_V3` | — |
| 可选 | `blend_mode` | `COMBO` | 下拉选项 |
| 可选 | `average_amount` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `GUIDER` | `GUIDER` | — |
| 输出 2 | `MODEL` | `MODEL` | 扩散模型 |
| 输出 3 | `CONDITIONING` | `CONDITIONING` | 条件数据 |

<a name="node-3"></a>

### FL KSampler SEG Krea

工作流标识 `FL_KsamplerSEG_Krea`　·　菜单 `Fill Nodes/Ksamplers`

```mermaid
flowchart LR
    N["FL KSampler SEG Krea"]
    A["model · MODEL<br/>clip · CLIP<br/>regions · SEG_REGIONS<br/>source_image · IMAGE<br/>另有 3 项"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>regions · SEG_REGIONS<br/>conditioning · CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `regions` | `SEG_REGIONS` | — |
| 必填 | `source_image` | `IMAGE` | 图像批次 |
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `reference_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `reference_resolution` | `COMBO` | 下拉选项 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `regions` | `SEG_REGIONS` | — |
| 输出 3 | `conditioning` | `CONDITIONING` | 条件数据 |

<a name="node-4"></a>

### FL Layered Parallax

工作流标识 `FL_LayeredParallax`　·　菜单 `Fill Nodes/VFX`

```mermaid
flowchart LR
    N["FL Layered Parallax"]
    A["width · INT<br/>height · INT<br/>motion · COMBO<br/>travel_x · FLOAT<br/>另有 5 项"] -->|必填| N
    B["background · IMAGE<br/>layers · COMFY_AUTOGROW_V3<br/>frames · INT<br/>layer_stack · FL_PARALLAX_STACK<br/>另有 7 项"] -->|可选| N
    N -->|输出| Z["parallax · IMAGE<br/>locked_composite · IMAGE<br/>depth_preview · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `width` | `INT` | 64 ～ 4096 |
| 必填 | `height` | `INT` | 64 ～ 4096 |
| 必填 | `motion` | `COMBO` | 下拉选项 |
| 必填 | `travel_x` | `FLOAT` | -2 ～ 2 |
| 必填 | `travel_y` | `FLOAT` | -2 ～ 2 |
| 必填 | `push_in` | `FLOAT` | -0.2 ～ 0.2 |
| 必填 | `background_depth` | `FLOAT` | 0.25 ～ 100 |
| 必填 | `overscan` | `FLOAT` | 1 ～ 2 |
| 必填 | `device` | `COMBO` | 下拉选项 |
| 可选 | `background` | `IMAGE` | 图像批次 |
| 可选 | `layers` | `COMFY_AUTOGROW_V3` | — |
| 可选 | `frames` | `INT` | 0 ～ 4096 |
| 可选 | `layer_stack` | `FL_PARALLAX_STACK` | — |
| 可选 | `layer_fit` | `COMBO` | 下拉选项 |
| 可选 | `depth_maps` | `IMAGE` | 图像批次 |
| 可选 | `relief_scope` | `COMBO` | 下拉选项 |
| 可选 | `relief_strength` | `FLOAT` | 0 ～ 0.5 |
| 可选 | `relief_anchor` | `FLOAT` | 0 ～ 1 |
| 可选 | `depth_invert` | `BOOLEAN` | 布尔值 |
| 可选 | `depth_smoothing` | `INT` | 0 ～ 16 |
| 输出 1 | `parallax` | `IMAGE` | 图像批次 |
| 输出 2 | `locked_composite` | `IMAGE` | 图像批次 |
| 输出 3 | `depth_preview` | `IMAGE` | 图像批次 |

<a name="node-5"></a>

### FL Parallax Depth Sources

工作流标识 `FL_ParallaxDepthSources`　·　菜单 `Fill Nodes/VFX`

```mermaid
flowchart LR
    N["FL Parallax Depth Sources"]
    A["layer_stack · FL_PARALLAX_STACK<br/>resolution · INT"] -->|必填| N
    N -->|输出| Z["depth_analysis_images · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `layer_stack` | `FL_PARALLAX_STACK` | — |
| 必填 | `resolution` | `INT` | 126 ～ 1024 |
| 输出 1 | `depth_analysis_images` | `IMAGE` | 图像批次 |

<a name="node-6"></a>

### FL Parallax Layer

工作流标识 `FL_ParallaxLayer`　·　菜单 `Fill Nodes/VFX`

```mermaid
flowchart LR
    N["FL Parallax Layer"]
    A["images · IMAGE<br/>depth · FLOAT<br/>scale · FLOAT<br/>offset_x · FLOAT<br/>另有 2 项"] -->|必填| N
    B["mask · MASK"] -->|可选| N
    N -->|输出| Z["layer · FL_PARALLAX_LAYER<br/>matte_check · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `depth` | `FLOAT` | 0.25 ～ 100 |
| 必填 | `scale` | `FLOAT` | 0.1 ～ 4 |
| 必填 | `offset_x` | `FLOAT` | -2 ～ 2 |
| 必填 | `offset_y` | `FLOAT` | -2 ～ 2 |
| 必填 | `opacity` | `FLOAT` | 0 ～ 1 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `layer` | `FL_PARALLAX_LAYER` | — |
| 输出 2 | `matte_check` | `IMAGE` | 图像批次 |

<a name="node-7"></a>

### FL Parallax Stack From RGBA Batch

工作流标识 `FL_ParallaxStackFromBatch`　·　菜单 `Fill Nodes/VFX`

```mermaid
flowchart LR
    N["FL Parallax Stack From RGBA Batch"]
    A["images · IMAGE<br/>near_depth · FLOAT<br/>far_depth · FLOAT"] -->|必填| N
    N -->|输出| Z["layer_stack · FL_PARALLAX_STACK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `near_depth` | `FLOAT` | 0.25 ～ 100 |
| 必填 | `far_depth` | `FLOAT` | 0.25 ～ 100 |
| 输出 1 | `layer_stack` | `FL_PARALLAX_STACK` | — |

<a name="node-8"></a>

### FL Image Layer Planner

工作流标识 `FL_PosterLayerPlanner`　·　菜单 `Fill Nodes/VFX/Poster`

```mermaid
flowchart LR
    N["FL Image Layer Planner"]
    A["image · IMAGE<br/>mode · COMBO<br/>maximum_layers · INT<br/>grouping · COMBO<br/>另有 1 项"] -->|必填| N
    B["vision_clip · CLIP<br/>artwork_type · COMBO"] -->|可选| N
    N -->|输出| Z["plan · FL_POSTER_LAYER_PLAN<br/>plan_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `maximum_layers` | `INT` | 1 ～ 32 |
| 必填 | `grouping` | `COMBO` | 下拉选项 |
| 必填 | `manual_plan` | `STRING` | 文本 |
| 可选 | `vision_clip` | `CLIP` | 文本编码器 |
| 可选 | `artwork_type` | `COMBO` | 下拉选项 |
| 输出 1 | `plan` | `FL_POSTER_LAYER_PLAN` | — |
| 输出 2 | `plan_json` | `STRING` | 文本 |

<a name="node-9"></a>

### FL Poster Layers

工作流标识 `FL_PosterLayers`　·　菜单 `Fill Nodes/VFX/Poster`

```mermaid
flowchart LR
    N["FL Poster Layers"]
    A["plan · FL_POSTER_LAYER_PLAN<br/>model · MODEL<br/>clip · CLIP<br/>vae · VAE<br/>另有 7 项"] -->|必填| N
    N -->|输出| Z["layer_stack · FL_PARALLAX_STACK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `plan` | `FL_POSTER_LAYER_PLAN` | — |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `vae` | `VAE` | 图像编解码器 |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `steps` | `INT` | 1 ～ 100 |
| 必填 | `cfg` | `FLOAT` | 0 ～ 20 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `overrides` | `STRING` | 文本 |
| 输出 1 | `layer_stack` | `FL_PARALLAX_STACK` | — |

<a name="node-10"></a>

### FL\_PosterLayerAsset

工作流标识 `FL_PosterLayerAsset`　·　菜单 `Fill Nodes/VFX/Poster/Internal`

```mermaid
flowchart LR
    N["FL_PosterLayerAsset"]
    A["image · IMAGE<br/>layer_id · STRING"] -->|必填| N
    N -->|输出| Z["FL_POSTER_LAYER_ASSET"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `layer_id` | `STRING` | 文本 |
| 输出 1 | `FL_POSTER_LAYER_ASSET` | `FL_POSTER_LAYER_ASSET` | — |

可作为工作流执行终点。

[返回节点索引](../README.md#catalog)　·　[下一页](ports-02.md)
