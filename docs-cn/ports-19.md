# ComfyUI\_Fill-Nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-18.md)　·　[下一页](ports-20.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [FL Dither](#node-181) | `FL_Dither` | 3 / 0 | `IMAGE` |
| [FL Glitch](#node-182) | `FL_Glitch` | 1 / 7 | `IMAGE` |
| [FL Halftone](#node-183) | `FL_HalftonePattern` | 1 / 2 | `IMAGE` |
| [FL Hexagonal Pattern](#node-184) | `FL_HexagonalPattern` | 1 / 6 | `IMAGE` |
| [FL Image Collage](#node-185) | `FL_ImageCollage` | 4 / 0 | `IMAGE` |
| [FL Image Pixelator](#node-186) | `FL_ImagePixelator` | 1 / 7 | `IMAGE` |
| [FL Infinite Zoom](#node-187) | `FL_InfiniteZoom` | 1 / 10 | `IMAGE` |
| [FL Interactive Scan FX](#node-188) | `FL_InteractiveScanFX` | 14 / 0 | `IMAGE` · `MASK` · `STRING` |
| [FL Paper Drawn](#node-189) | `FL_PaperDrawn` | 1 / 9 | `IMAGE` |
| [FL Pixel Art](#node-190) | `FL_PixelArtShader` | 1 / 9 | `IMAGE` |

<a name="node-181"></a>

### FL Dither

工作流标识 `FL_Dither`　·　菜单 `🏵️Fill Nodes/VFX`

```mermaid
flowchart LR
    N["FL Dither"]
    A["images · IMAGE<br/>dither_method · COMBO<br/>num_colors · INT"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `dither_method` | `COMBO` | 下拉选项 |
| 必填 | `num_colors` | `INT` | 2 ～ 256 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-182"></a>

### FL Glitch

工作流标识 `FL_Glitch`　·　菜单 `🏵️Fill Nodes/VFX`

```mermaid
flowchart LR
    N["FL Glitch"]
    A["images · IMAGE"] -->|必填| N
    B["envelope · FL_AUDIO_ENVELOPE<br/>blend_intensity · FLOAT<br/>invert · BOOLEAN<br/>mask · IMAGE<br/>另有 3 项"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 可选 | `envelope` | `FL_AUDIO_ENVELOPE` | — |
| 可选 | `blend_intensity` | `FLOAT` | 0.0 ～ 2.0 |
| 可选 | `invert` | `BOOLEAN` | 布尔值 |
| 可选 | `mask` | `IMAGE` | 图像批次 |
| 可选 | `glitch_amount` | `FLOAT` | 0.1 ～ 10.0 |
| 可选 | `color_offset` | `COMBO` | 下拉选项 |
| 可选 | `seed` | `INT` | 0 ～ 100 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-183"></a>

### FL Halftone

工作流标识 `FL_HalftonePattern`　·　菜单 `🏵️Fill Nodes/VFX`

```mermaid
flowchart LR
    N["FL Halftone"]
    A["images · IMAGE"] -->|必填| N
    B["dot_size · INT<br/>dot_spacing · INT"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 可选 | `dot_size` | `INT` | 1 ～ 20 |
| 可选 | `dot_spacing` | `INT` | 5 ～ 50 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-184"></a>

### FL Hexagonal Pattern

工作流标识 `FL_HexagonalPattern`　·　菜单 `🏵️Fill Nodes/VFX`

```mermaid
flowchart LR
    N["FL Hexagonal Pattern"]
    A["images · IMAGE"] -->|必填| N
    B["hexagon_size · INT<br/>shadow_offset · INT<br/>shadow_color · STRING<br/>background_color · STRING<br/>另有 2 项"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 可选 | `hexagon_size` | `INT` | 50 ～ 500 |
| 可选 | `shadow_offset` | `INT` | 0 ～ 20 |
| 可选 | `shadow_color` | `STRING` | 文本 |
| 可选 | `background_color` | `STRING` | 文本 |
| 可选 | `rotation` | `FLOAT` | 0.0 ～ 360.0 |
| 可选 | `spacing` | `FLOAT` | 0.5 ～ 2.0 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-185"></a>

### FL Image Collage

工作流标识 `FL_ImageCollage`　·　菜单 `🏵️Fill Nodes/VFX`

```mermaid
flowchart LR
    N["FL Image Collage"]
    A["base_image · IMAGE<br/>tile_image · IMAGE<br/>tile_size · INT<br/>spacing · INT"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `base_image` | `IMAGE` | 图像批次 |
| 必填 | `tile_image` | `IMAGE` | 图像批次 |
| 必填 | `tile_size` | `INT` | 8 ～ 256 |
| 必填 | `spacing` | `INT` | 0 ～ 64 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-186"></a>

### FL Image Pixelator

工作流标识 `FL_ImagePixelator`　·　菜单 `🏵️Fill Nodes/VFX`

```mermaid
flowchart LR
    N["FL Image Pixelator"]
    A["image · IMAGE"] -->|必填| N
    B["envelope · FL_AUDIO_ENVELOPE<br/>blend_intensity · FLOAT<br/>invert · BOOLEAN<br/>mask · IMAGE<br/>另有 3 项"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `envelope` | `FL_AUDIO_ENVELOPE` | — |
| 可选 | `blend_intensity` | `FLOAT` | 0.0 ～ 2.0 |
| 可选 | `invert` | `BOOLEAN` | 布尔值 |
| 可选 | `mask` | `IMAGE` | 图像批次 |
| 可选 | `scale_factor` | `FLOAT` | 0.01 ～ 0.2 |
| 可选 | `kernel_size` | `INT` | 整数 |
| 可选 | `modulation` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-187"></a>

### FL Infinite Zoom

工作流标识 `FL_InfiniteZoom`　·　菜单 `🏵️Fill Nodes/VFX`

```mermaid
flowchart LR
    N["FL Infinite Zoom"]
    A["images · IMAGE"] -->|必填| N
    B["envelope · FL_AUDIO_ENVELOPE<br/>blend_intensity · FLOAT<br/>invert · BOOLEAN<br/>mask · IMAGE<br/>另有 6 项"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 可选 | `envelope` | `FL_AUDIO_ENVELOPE` | — |
| 可选 | `blend_intensity` | `FLOAT` | 0.0 ～ 2.0 |
| 可选 | `invert` | `BOOLEAN` | 布尔值 |
| 可选 | `mask` | `IMAGE` | 图像批次 |
| 可选 | `scale` | `FLOAT` | 1.1 ～ 10.0 |
| 可选 | `mirror` | `COMBO` | 下拉选项 |
| 可选 | `mirror_warp` | `FLOAT` | 0.5 ～ 1.5 |
| 可选 | `iterations` | `INT` | 1 ～ 100 |
| 可选 | `speed` | `FLOAT` | 0.1 ～ 10.0 |
| 可选 | `fps` | `INT` | 1 ～ 120 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-188"></a>

### FL Interactive Scan FX

工作流标识 `FL_InteractiveScanFX`　·　菜单 `🏵️Fill Nodes/VFX`

```mermaid
flowchart LR
    N["FL Interactive Scan FX"]
    A["images · IMAGE<br/>analysis · COMFY_AUTOGROW_V3<br/>kick_envelope · FL_AUDIO_ENVELOPE<br/>snare_envelope · FL_AUDIO_ENVELOPE<br/>另有 10 项"] -->|必填| N
    N -->|输出| Z["final · IMAGE<br/>projected_surface · IMAGE<br/>reveal_mask · MASK<br/>report · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `analysis` | `COMFY_AUTOGROW_V3` | — |
| 必填 | `kick_envelope` | `FL_AUDIO_ENVELOPE` | — |
| 必填 | `snare_envelope` | `FL_AUDIO_ENVELOPE` | — |
| 必填 | `hihat_envelope` | `FL_AUDIO_ENVELOPE` | — |
| 必填 | `fps` | `INT` | 1 ～ 120 |
| 必填 | `cube_size` | `INT` | 4 ～ 64 |
| 必填 | `relief` | `FLOAT` | 0 ～ 2 |
| 必填 | `animation` | `FLOAT` | 0 ～ 1 |
| 必填 | `speed` | `FLOAT` | 0 ～ 5 |
| 必填 | `cursor_count` | `INT` | 0 ～ 3 |
| 必填 | `motion_strength` | `FLOAT` | 0 ～ 2 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `advanced_settings` | `STRING` | 文本 |
| 输出 1 | `final` | `IMAGE` | 图像批次 |
| 输出 2 | `projected_surface` | `IMAGE` | 图像批次 |
| 输出 3 | `reveal_mask` | `MASK` | 遮罩 |
| 输出 4 | `report` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-189"></a>

### FL Paper Drawn

工作流标识 `FL_PaperDrawn`　·　菜单 `🏵️Fill Nodes/VFX`

```mermaid
flowchart LR
    N["FL Paper Drawn"]
    A["image · IMAGE"] -->|必填| N
    B["envelope · FL_AUDIO_ENVELOPE<br/>blend_intensity · FLOAT<br/>invert · BOOLEAN<br/>mask · IMAGE<br/>另有 5 项"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 可选 | `envelope` | `FL_AUDIO_ENVELOPE` | — |
| 可选 | `blend_intensity` | `FLOAT` | 0.0 ～ 2.0 |
| 可选 | `invert` | `BOOLEAN` | 布尔值 |
| 可选 | `mask` | `IMAGE` | 图像批次 |
| 可选 | `angle_num` | `FLOAT` | 1.0 ～ 10.0 |
| 可选 | `samp_num` | `FLOAT` | 1.0 ～ 10.0 |
| 可选 | `line_width` | `FLOAT` | 0.1 ～ 10.0 |
| 可选 | `vignette` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `fps` | `INT` | 1 ～ 120 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-190"></a>

### FL Pixel Art

工作流标识 `FL_PixelArtShader`　·　菜单 `🏵️Fill Nodes/VFX`

```mermaid
flowchart LR
    N["FL Pixel Art"]
    A["images · IMAGE"] -->|必填| N
    B["envelope · FL_AUDIO_ENVELOPE<br/>blend_intensity · FLOAT<br/>invert · BOOLEAN<br/>mask · IMAGE<br/>另有 5 项"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 可选 | `envelope` | `FL_AUDIO_ENVELOPE` | — |
| 可选 | `blend_intensity` | `FLOAT` | 0.0 ～ 2.0 |
| 可选 | `invert` | `BOOLEAN` | 布尔值 |
| 可选 | `mask` | `IMAGE` | 图像批次 |
| 可选 | `pixel_size` | `FLOAT` | 1.0 ～ 100.0 |
| 可选 | `color_depth` | `FLOAT` | 1.0 ～ 255.0 |
| 可选 | `use_aspect_ratio` | `BOOLEAN` | 布尔值 |
| 可选 | `palette_image` | `IMAGE` | 图像批次 |
| 可选 | `palette_colors` | `INT` | 2 ～ 16 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-18.md)　·　[下一页](ports-20.md)
