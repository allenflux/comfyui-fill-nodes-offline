# ComfyUI\_Fill-Nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-22.md)　·　[下一页](ports-24.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [FL Wan First Frame Last Frame](#node-221) | `FL_WanFirstLastFrameToVideo` | 11 / 8 | `CONDITIONING` · `LATENT` |
| [FL Wan Vace To Video Multi Reference](#node-222) | `FL_WanVaceToVideoMultiRef` | 9 / 3 | `CONDITIONING` · `LATENT` · `INT` |
| [FL Wan Video Blender](#node-223) | `FL_WanVideoBlender` | 3 / 0 | `IMAGE` |
| [FL Wan Video Blender 3-Way](#node-224) | `FL_WanVideoBlender3Way` | 4 / 0 | `IMAGE` |
| [FL Wan Video Continuation Blender](#node-225) | `FL_WanVideoContinuationBlender` | 4 / 0 | `IMAGE` |
| [FL Wan Video Continue](#node-226) | `FL_WanVideoContinue` | 4 / 5 | `IMAGE` · `MASK` |
| [FL Workflow Agent](#node-227) | `FL_WF_Agent` | 4 / 1 | 执行终点 |
| [FL Z-Image ControlNet Patch Loader](#node-228) | `FL_ZImageControlNetPatch` | 2 / 3 | `MODEL_PATCH` |
| [FL Batch Align](#node-229) | `FL_BatchAlign` | 4 / 0 | `MODEL` |
| [FL Color Picker](#node-230) | `FL_ColorPicker` | 1 / 0 | `STRING` |

<a name="node-221"></a>

### FL Wan First Frame Last Frame

工作流标识 `FL_WanFirstLastFrameToVideo`　·　菜单 `🏵️Fill Nodes/WIP`

```mermaid
flowchart LR
    N["FL Wan First Frame Last Frame"]
    A["positive · CONDITIONING<br/>negative · CONDITIONING<br/>vae · VAE<br/>width · INT<br/>另有 7 项"] -->|必填| N
    B["clip_vision_start_image · CLIP_VISION_OUTPUT<br/>clip_vision_end_image · CLIP_VISION_OUTPUT<br/>start_image · IMAGE<br/>end_image · IMAGE<br/>另有 4 项"] -->|可选| N
    N -->|输出| Z["positive · CONDITIONING<br/>negative · CONDITIONING<br/>latent · LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `negative` | `CONDITIONING` | 条件数据 |
| 必填 | `vae` | `VAE` | 图像编解码器 |
| 必填 | `width` | `INT` | 16 ～ 8192 |
| 必填 | `height` | `INT` | 16 ～ 8192 |
| 必填 | `length` | `INT` | 1 ～ 8192 |
| 必填 | `batch_size` | `INT` | 1 ～ 4096 |
| 必填 | `keyframe_start_position` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `keyframe_end_position` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `interpolation_curve` | `COMBO` | 下拉选项 |
| 必填 | `temporal_buffer` | `INT` | 0 ～ 10 |
| 可选 | `clip_vision_start_image` | `CLIP_VISION_OUTPUT` | — |
| 可选 | `clip_vision_end_image` | `CLIP_VISION_OUTPUT` | — |
| 可选 | `start_image` | `IMAGE` | 图像批次 |
| 可选 | `end_image` | `IMAGE` | 图像批次 |
| 可选 | `interpolation_mask` | `MASK` | 遮罩 |
| 可选 | `mask_feather` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `mask_invert` | `BOOLEAN` | 布尔值 |
| 可选 | `regional_blending` | `BOOLEAN` | 布尔值 |
| 输出 1 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 2 | `negative` | `CONDITIONING` | 条件数据 |
| 输出 3 | `latent` | `LATENT` | 潜空间样本 |

<a name="node-222"></a>

### FL Wan Vace To Video Multi Reference

工作流标识 `FL_WanVaceToVideoMultiRef`　·　菜单 `🏵️Fill Nodes/WIP`

```mermaid
flowchart LR
    N["FL Wan Vace To Video Multi Reference"]
    A["positive · CONDITIONING<br/>negative · CONDITIONING<br/>vae · VAE<br/>width · INT<br/>另有 5 项"] -->|必填| N
    B["control_video · IMAGE<br/>control_masks · MASK<br/>reference_video · IMAGE"] -->|可选| N
    N -->|输出| Z["positive · CONDITIONING<br/>negative · CONDITIONING<br/>latent · LATENT<br/>trim_latent · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `negative` | `CONDITIONING` | 条件数据 |
| 必填 | `vae` | `VAE` | 图像编解码器 |
| 必填 | `width` | `INT` | 16 ～ 16384 |
| 必填 | `height` | `INT` | 16 ～ 16384 |
| 必填 | `length` | `INT` | 1 ～ 16384 |
| 必填 | `batch_size` | `INT` | 1 ～ 4096 |
| 必填 | `strength` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `max_reference_frames` | `INT` | 1 ～ 100 |
| 可选 | `control_video` | `IMAGE` | 图像批次 |
| 可选 | `control_masks` | `MASK` | 遮罩 |
| 可选 | `reference_video` | `IMAGE` | 图像批次 |
| 输出 1 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 2 | `negative` | `CONDITIONING` | 条件数据 |
| 输出 3 | `latent` | `LATENT` | 潜空间样本 |
| 输出 4 | `trim_latent` | `INT` | 整数 |

<a name="node-223"></a>

### FL Wan Video Blender

工作流标识 `FL_WanVideoBlender`　·　菜单 `🏵️Fill Nodes/WIP`

```mermaid
flowchart LR
    N["FL Wan Video Blender"]
    A["overlap_frames · INT<br/>video_1 · IMAGE<br/>video_2 · IMAGE"] -->|必填| N
    N -->|输出| Z["blended_video_frames · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `overlap_frames` | `INT` | 1 ～ 1000 |
| 必填 | `video_1` | `IMAGE` | 图像批次 |
| 必填 | `video_2` | `IMAGE` | 图像批次 |
| 输出 1 | `blended_video_frames` | `IMAGE` | 图像批次 |

<a name="node-224"></a>

### FL Wan Video Blender 3-Way

工作流标识 `FL_WanVideoBlender3Way`　·　菜单 `🏵️Fill Nodes/WIP`

```mermaid
flowchart LR
    N["FL Wan Video Blender 3-Way"]
    A["overlap_frames · INT<br/>video_1 · IMAGE<br/>video_2 · IMAGE<br/>video_3 · IMAGE"] -->|必填| N
    N -->|输出| Z["blended_video_frames · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `overlap_frames` | `INT` | 1 ～ 1000 |
| 必填 | `video_1` | `IMAGE` | 图像批次 |
| 必填 | `video_2` | `IMAGE` | 图像批次 |
| 必填 | `video_3` | `IMAGE` | 图像批次 |
| 输出 1 | `blended_video_frames` | `IMAGE` | 图像批次 |

<a name="node-225"></a>

### FL Wan Video Continuation Blender

工作流标识 `FL_WanVideoContinuationBlender`　·　菜单 `🏵️Fill Nodes/WIP`

```mermaid
flowchart LR
    N["FL Wan Video Continuation Blender"]
    A["overlap_frames · INT<br/>video_1 · IMAGE<br/>continuation_video · IMAGE<br/>video_2 · IMAGE"] -->|必填| N
    N -->|输出| Z["blended_video_frames · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `overlap_frames` | `INT` | 1 ～ 50 |
| 必填 | `video_1` | `IMAGE` | 图像批次 |
| 必填 | `continuation_video` | `IMAGE` | 图像批次 |
| 必填 | `video_2` | `IMAGE` | 图像批次 |
| 输出 1 | `blended_video_frames` | `IMAGE` | 图像批次 |

<a name="node-226"></a>

### FL Wan Video Continue

工作流标识 `FL_WanVideoContinue`　·　菜单 `🏵️Fill Nodes/WIP`

```mermaid
flowchart LR
    N["FL Wan Video Continue"]
    A["input_video_frames · IMAGE<br/>total_output_frames · INT<br/>overlap_frames · INT<br/>empty_frame_fill_level · FLOAT"] -->|必填| N
    B["end_video_frames · IMAGE<br/>control_images · IMAGE<br/>inpaint_mask · MASK<br/>how_to_use_control_images · COMBO<br/>另有 1 项"] -->|可选| N
    N -->|输出| Z["continuation_video_frames · IMAGE<br/>continuation_frame_masks · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `input_video_frames` | `IMAGE` | 图像批次 |
| 必填 | `total_output_frames` | `INT` | 1 ～ 10000 |
| 必填 | `overlap_frames` | `INT` | 1 ～ 50 |
| 必填 | `empty_frame_fill_level` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `end_video_frames` | `IMAGE` | 图像批次 |
| 可选 | `control_images` | `IMAGE` | 图像批次 |
| 可选 | `inpaint_mask` | `MASK` | 遮罩 |
| 可选 | `how_to_use_control_images` | `COMBO` | 下拉选项 |
| 可选 | `how_to_use_inpaint_masks` | `COMBO` | 下拉选项 |
| 输出 1 | `continuation_video_frames` | `IMAGE` | 图像批次 |
| 输出 2 | `continuation_frame_masks` | `MASK` | 遮罩 |

<a name="node-227"></a>

### FL Workflow Agent

工作流标识 `FL_WF_Agent`　·　菜单 `🏵️Fill Nodes/WIP`

```mermaid
flowchart LR
    N["FL Workflow Agent"]
    A["event · COMBO<br/>code_prompt · STRING<br/>api_key · STRING<br/>javascript · STRING"] -->|必填| N
    B["scan_nodes · BOOLEAN"] -->|可选| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `event` | `COMBO` | 下拉选项 |
| 必填 | `code_prompt` | `STRING` | 文本 |
| 必填 | `api_key` | `STRING` | 文本 |
| 必填 | `javascript` | `STRING` | 文本 |
| 可选 | `scan_nodes` | `BOOLEAN` | 布尔值 |

可作为工作流执行终点。

<a name="node-228"></a>

### FL Z-Image ControlNet Patch Loader

工作流标识 `FL_ZImageControlNetPatch`　·　菜单 `🏵️Fill Nodes/WIP`

```mermaid
flowchart LR
    N["FL Z-Image ControlNet Patch Loader"]
    A["name · COMBO<br/>auto_config · BOOLEAN"] -->|必填| N
    B["n_control_layers · INT<br/>additional_in_dim · INT<br/>refiner_control · BOOLEAN"] -->|可选| N
    N -->|输出| Z["MODEL_PATCH"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `name` | `COMBO` | 下拉选项 |
| 必填 | `auto_config` | `BOOLEAN` | 布尔值 |
| 可选 | `n_control_layers` | `INT` | 1 ～ 30 |
| 可选 | `additional_in_dim` | `INT` | 0 ～ 64 |
| 可选 | `refiner_control` | `BOOLEAN` | 布尔值 |
| 输出 1 | `MODEL_PATCH` | `MODEL_PATCH` | — |

<a name="node-229"></a>

### FL Batch Align

工作流标识 `FL_BatchAlign`　·　菜单 `🏵️Fill Nodes/experiments`

```mermaid
flowchart LR
    N["FL Batch Align"]
    A["model · MODEL<br/>share_norm · COMBO<br/>share_attn · COMBO<br/>scale · FLOAT"] -->|必填| N
    N -->|输出| Z["MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `share_norm` | `COMBO` | 下拉选项 |
| 必填 | `share_attn` | `COMBO` | 下拉选项 |
| 必填 | `scale` | `FLOAT` | -2 ～ 2 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |

<a name="node-230"></a>

### FL Color Picker

工作流标识 `FL_ColorPicker`　·　菜单 `🏵️Fill Nodes/experiments`

```mermaid
flowchart LR
    N["FL Color Picker"]
    A["selected_color · STRING"] -->|必填| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `selected_color` | `STRING` | 文本 |
| 输出 1 | `STRING` | `STRING` | 文本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-22.md)　·　[下一页](ports-24.md)
