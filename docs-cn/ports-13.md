# ComfyUI\_Fill-Nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-12.md)　·　[下一页](ports-14.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [FL KSampler Basic](#node-121) | `FL_KsamplerBasic` | 9 / 3 | `MODEL` · `CONDITIONING` · `LATENT` … |
| [FL KSampler Plus](#node-122) | `FL_KsamplerPlus` | 15 / 3 | `MODEL` · `CONDITIONING` · `LATENT` … |
| [FL KSampler Plus V2](#node-123) | `FL_KsamplerPlusV2` | 17 / 3 | `MODEL` · `CONDITIONING` · `LATENT` … |
| [FL KSampler SEG](#node-124) | `FL_KsamplerSEG` | 12 / 0 | `LATENT` |
| [FL KSampler SEG Advanced](#node-125) | `FL_KsamplerSEGAdvanced` | 15 / 0 | `LATENT` |
| [FL KSampler SEG Captioner](#node-126) | `FL_KsamplerSEG_Captioner` | 12 / 1 | `SEG_REGIONS` · `IMAGE` |
| [FL KSampler SEG Encoder](#node-127) | `FL_KsamplerSEG_Encoder` | 4 / 0 | `SEG_REGIONS` |
| [FL KSampler SEG Regions](#node-128) | `FL_KsamplerSEG_Regions` | 10 / 7 | `SEG_REGIONS` · `IMAGE` · `INT` |
| [FL KSampler Settings](#node-129) | `FL_KsamplerSettings` | 2 / 9 | `INT` · `FLOAT` · `COMBO` |
| [FL KSampler Sigma](#node-130) | `FL_KsamplerSigma` | 11 / 3 | `MODEL` · `CONDITIONING` · `LATENT` … |

<a name="node-121"></a>

### FL KSampler Basic

工作流标识 `FL_KsamplerBasic`　·　菜单 `🏵️Fill Nodes/Ksamplers`

```mermaid
flowchart LR
    N["FL KSampler Basic"]
    A["model · MODEL<br/>positive · CONDITIONING<br/>negative · CONDITIONING<br/>seed · INT<br/>另有 5 项"] -->|必填| N
    B["latent_image · LATENT<br/>vae · VAE<br/>image · IMAGE"] -->|可选| N
    N -->|输出| Z["model · MODEL<br/>positive · CONDITIONING<br/>negative · CONDITIONING<br/>latent · LATENT<br/>另有 2 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `negative` | `CONDITIONING` | 条件数据 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `latent_image` | `LATENT` | 潜空间样本 |
| 可选 | `vae` | `VAE` | 图像编解码器 |
| 可选 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 3 | `negative` | `CONDITIONING` | 条件数据 |
| 输出 4 | `latent` | `LATENT` | 潜空间样本 |
| 输出 5 | `vae` | `VAE` | 图像编解码器 |
| 输出 6 | `image` | `IMAGE` | 图像批次 |

<a name="node-122"></a>

### FL KSampler Plus

工作流标识 `FL_KsamplerPlus`　·　菜单 `🏵️Fill Nodes/Ksamplers`

```mermaid
flowchart LR
    N["FL KSampler Plus"]
    A["model · MODEL<br/>positive · CONDITIONING<br/>negative · CONDITIONING<br/>seed · INT<br/>另有 11 项"] -->|必填| N
    B["latent_image · LATENT<br/>vae · VAE<br/>image · IMAGE"] -->|可选| N
    N -->|输出| Z["model · MODEL<br/>positive · CONDITIONING<br/>negative · CONDITIONING<br/>latent · LATENT<br/>另有 2 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `negative` | `CONDITIONING` | 条件数据 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `input_type` | `COMBO` | 下拉选项 |
| 必填 | `x_slices` | `INT` | 1 ～ 8 |
| 必填 | `y_slices` | `INT` | 1 ～ 8 |
| 必填 | `overlap` | `FLOAT` | 0.0 ～ 0.9 |
| 必填 | `batch_size` | `INT` | 1 ～ 64 |
| 必填 | `use_sliced_conditioning` | `BOOLEAN` | 布尔值 |
| 可选 | `latent_image` | `LATENT` | 潜空间样本 |
| 可选 | `vae` | `VAE` | 图像编解码器 |
| 可选 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 3 | `negative` | `CONDITIONING` | 条件数据 |
| 输出 4 | `latent` | `LATENT` | 潜空间样本 |
| 输出 5 | `vae` | `VAE` | 图像编解码器 |
| 输出 6 | `image` | `IMAGE` | 图像批次 |

<a name="node-123"></a>

### FL KSampler Plus V2

工作流标识 `FL_KsamplerPlusV2`　·　菜单 `🏵️Fill Nodes/Ksamplers`

```mermaid
flowchart LR
    N["FL KSampler Plus V2"]
    A["model · MODEL<br/>positive · CONDITIONING<br/>negative · CONDITIONING<br/>seed · INT<br/>另有 13 项"] -->|必填| N
    B["latent_image · LATENT<br/>vae · VAE<br/>image · IMAGE"] -->|可选| N
    N -->|输出| Z["model · MODEL<br/>positive · CONDITIONING<br/>negative · CONDITIONING<br/>latent · LATENT<br/>另有 3 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `negative` | `CONDITIONING` | 条件数据 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `input_type` | `COMBO` | 下拉选项 |
| 必填 | `x_slices` | `INT` | 1 ～ 8 |
| 必填 | `y_slices` | `INT` | 1 ～ 8 |
| 必填 | `overlap` | `FLOAT` | 0.0 ～ 0.9 |
| 必填 | `batch_size` | `INT` | 1 ～ 64 |
| 必填 | `use_sliced_conditioning` | `BOOLEAN` | 布尔值 |
| 必填 | `conditioning_strength` | `FLOAT` | 0.1 ～ 5.0 |
| 必填 | `debug_mode` | `BOOLEAN` | 布尔值 |
| 可选 | `latent_image` | `LATENT` | 潜空间样本 |
| 可选 | `vae` | `VAE` | 图像编解码器 |
| 可选 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 3 | `negative` | `CONDITIONING` | 条件数据 |
| 输出 4 | `latent` | `LATENT` | 潜空间样本 |
| 输出 5 | `vae` | `VAE` | 图像编解码器 |
| 输出 6 | `image` | `IMAGE` | 图像批次 |
| 输出 7 | `debug_info` | `STRING` | 文本 |

<a name="node-124"></a>

### FL KSampler SEG

工作流标识 `FL_KsamplerSEG`　·　菜单 `🏵️Fill Nodes/Ksamplers`

```mermaid
flowchart LR
    N["FL KSampler SEG"]
    A["model · MODEL<br/>regions · SEG_REGIONS<br/>latent_image · LATENT<br/>positive · CONDITIONING<br/>另有 8 项"] -->|必填| N
    N -->|输出| Z["latent · LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `regions` | `SEG_REGIONS` | — |
| 必填 | `latent_image` | `LATENT` | 潜空间样本 |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `negative` | `CONDITIONING` | 条件数据 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `cascade_start_corner` | `COMBO` | 下拉选项 |
| 输出 1 | `latent` | `LATENT` | 潜空间样本 |

<a name="node-125"></a>

### FL KSampler SEG Advanced

工作流标识 `FL_KsamplerSEGAdvanced`　·　菜单 `🏵️Fill Nodes/Ksamplers`

```mermaid
flowchart LR
    N["FL KSampler SEG Advanced"]
    A["model · MODEL<br/>regions · SEG_REGIONS<br/>latent_image · LATENT<br/>positive · CONDITIONING<br/>另有 11 项"] -->|必填| N
    N -->|输出| Z["latent · LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `regions` | `SEG_REGIONS` | — |
| 必填 | `latent_image` | `LATENT` | 潜空间样本 |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `negative` | `CONDITIONING` | 条件数据 |
| 必填 | `add_noise` | `COMBO` | 下拉选项 |
| 必填 | `noise_seed` | `INT` | 整数 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `start_at_step` | `INT` | 0 ～ 10000 |
| 必填 | `end_at_step` | `INT` | 0 ～ 10000 |
| 必填 | `return_with_leftover_noise` | `COMBO` | 下拉选项 |
| 必填 | `cascade_start_corner` | `COMBO` | 下拉选项 |
| 输出 1 | `latent` | `LATENT` | 潜空间样本 |

<a name="node-126"></a>

### FL KSampler SEG Captioner

工作流标识 `FL_KsamplerSEG_Captioner`　·　菜单 `🏵️Fill Nodes/Ksamplers`

```mermaid
flowchart LR
    N["FL KSampler SEG Captioner"]
    A["regions · SEG_REGIONS<br/>source_image · IMAGE<br/>api_key · STRING<br/>model · COMBO<br/>另有 8 项"] -->|必填| N
    B["custom_model · STRING"] -->|可选| N
    N -->|输出| Z["regions · SEG_REGIONS<br/>preview_image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `regions` | `SEG_REGIONS` | — |
| 必填 | `source_image` | `IMAGE` | 图像批次 |
| 必填 | `api_key` | `STRING` | 文本 |
| 必填 | `model` | `COMBO` | 下拉选项 |
| 必填 | `prompt_template` | `STRING` | 文本 |
| 必填 | `prefix` | `STRING` | 文本 |
| 必填 | `suffix` | `STRING` | 文本 |
| 必填 | `max_tokens` | `INT` | 10 ～ 200 |
| 必填 | `parallel_requests` | `INT` | 1 ～ 10 |
| 必填 | `default_negative_prompt` | `STRING` | 文本 |
| 必填 | `caption_first_frame_only` | `BOOLEAN` | 布尔值 |
| 必填 | `show_preview` | `BOOLEAN` | 布尔值 |
| 可选 | `custom_model` | `STRING` | 文本 |
| 输出 1 | `regions` | `SEG_REGIONS` | — |
| 输出 2 | `preview_image` | `IMAGE` | 图像批次 |

<a name="node-127"></a>

### FL KSampler SEG Encoder

工作流标识 `FL_KsamplerSEG_Encoder`　·　菜单 `🏵️Fill Nodes/Ksamplers`

```mermaid
flowchart LR
    N["FL KSampler SEG Encoder"]
    A["regions · SEG_REGIONS<br/>clip · CLIP<br/>default_positive · STRING<br/>default_negative · STRING"] -->|必填| N
    N -->|输出| Z["regions · SEG_REGIONS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `regions` | `SEG_REGIONS` | — |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `default_positive` | `STRING` | 文本 |
| 必填 | `default_negative` | `STRING` | 文本 |
| 输出 1 | `regions` | `SEG_REGIONS` | — |

<a name="node-128"></a>

### FL KSampler SEG Regions

工作流标识 `FL_KsamplerSEG_Regions`　·　菜单 `🏵️Fill Nodes/Ksamplers`

```mermaid
flowchart LR
    N["FL KSampler SEG Regions"]
    A["num_regions · INT<br/>relaxation_iterations · INT<br/>region_overlap_factor · FLOAT<br/>edge_softness · FLOAT<br/>另有 6 项"] -->|必填| N
    B["image · IMAGE<br/>latent · LATENT<br/>safe_zone_mask · MASK<br/>margin_mode · COMBO<br/>另有 3 项"] -->|可选| N
    N -->|输出| Z["regions · SEG_REGIONS<br/>preview_image · IMAGE<br/>effective_count · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `num_regions` | `INT` | 4 ～ 64 |
| 必填 | `relaxation_iterations` | `INT` | 0 ～ 8 |
| 必填 | `region_overlap_factor` | `FLOAT` | 0.0 ～ 0.5 |
| 必填 | `edge_softness` | `FLOAT` | 0.0 ～ 0.5 |
| 必填 | `context_padding_factor` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `safe_zone_feather_px` | `FLOAT` | 0.0 ～ 32.0 |
| 必填 | `downscale_ratio` | `INT` | 1 ～ 16 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `show_preview` | `BOOLEAN` | 布尔值 |
| 必填 | `preview_mode` | `COMBO` | 下拉选项 |
| 可选 | `image` | `IMAGE` | 图像批次 |
| 可选 | `latent` | `LATENT` | 潜空间样本 |
| 可选 | `safe_zone_mask` | `MASK` | 遮罩 |
| 可选 | `margin_mode` | `COMBO` | 下拉选项 |
| 可选 | `overlap_width_px` | `INT` | 0 ～ 4096 |
| 可选 | `feather_width_px` | `INT` | 0 ～ 2048 |
| 可选 | `context_padding_px` | `INT` | 0 ～ 4096 |
| 输出 1 | `regions` | `SEG_REGIONS` | — |
| 输出 2 | `preview_image` | `IMAGE` | 图像批次 |
| 输出 3 | `effective_count` | `INT` | 整数 |

<a name="node-129"></a>

### FL KSampler Settings

工作流标识 `FL_KsamplerSettings`　·　菜单 `🏵️Fill Nodes/Ksamplers`

```mermaid
flowchart LR
    N["FL KSampler Settings"]
    A["Aspect_Ratio · COMBO<br/>rotation · COMBO"] -->|必填| N
    B["batch · INT<br/>Pass_1_steps · INT<br/>Pass_2_steps · INT<br/>Pass_1_CFG · FLOAT<br/>另有 5 项"] -->|可选| N
    N -->|输出| Z["WIDTH · INT<br/>HEIGHT · INT<br/>BATCH_SIZE · INT<br/>Pass_1_steps · INT<br/>另有 7 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `Aspect_Ratio` | `COMBO` | 下拉选项 |
| 必填 | `rotation` | `COMBO` | 下拉选项 |
| 可选 | `batch` | `INT` | 1 ～ 10000 |
| 可选 | `Pass_1_steps` | `INT` | 1 ～ 10000 |
| 可选 | `Pass_2_steps` | `INT` | 1 ～ 10000 |
| 可选 | `Pass_1_CFG` | `FLOAT` | -10.0 ～ 100.0 |
| 可选 | `Pass_2_CFG` | `FLOAT` | -10.0 ～ 100.0 |
| 可选 | `Pass_2_denoise` | `FLOAT` | -10.0 ～ 100.0 |
| 可选 | `scale_factor` | `FLOAT` | 1.0 ～ 10.0 |
| 可选 | `sampler` | `COMBO` | 下拉选项 |
| 可选 | `scheduler` | `COMBO` | 下拉选项 |
| 输出 1 | `WIDTH` | `INT` | 整数 |
| 输出 2 | `HEIGHT` | `INT` | 整数 |
| 输出 3 | `BATCH_SIZE` | `INT` | 整数 |
| 输出 4 | `Pass_1_steps` | `INT` | 整数 |
| 输出 5 | `Pass_2_steps` | `INT` | 整数 |
| 输出 6 | `Pass_1_CFG` | `FLOAT` | 浮点数 |
| 输出 7 | `Pass_2_CFG` | `FLOAT` | 浮点数 |
| 输出 8 | `Pass_2_denoise` | `FLOAT` | 浮点数 |
| 输出 9 | `SCALE` | `FLOAT` | 浮点数 |
| 输出 10 | `SAMPLER` | `COMBO` | 下拉选项 |
| 输出 11 | `SCHEDULER` | `COMBO` | 下拉选项 |

<a name="node-130"></a>

### FL KSampler Sigma

工作流标识 `FL_KsamplerSigma`　·　菜单 `🏵️Fill Nodes/Ksamplers`

```mermaid
flowchart LR
    N["FL KSampler Sigma"]
    A["model · MODEL<br/>positive · CONDITIONING<br/>negative · CONDITIONING<br/>seed · INT<br/>另有 7 项"] -->|必填| N
    B["latent_image · LATENT<br/>vae · VAE<br/>image · IMAGE"] -->|可选| N
    N -->|输出| Z["model · MODEL<br/>positive · CONDITIONING<br/>negative · CONDITIONING<br/>latent · LATENT<br/>另有 3 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `negative` | `CONDITIONING` | 条件数据 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `sigma_max_hint` | `FLOAT` | 0.001 ～ 1000.0 |
| 必填 | `sigma_min_hint` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `schedule_curve` | `STRING` | 文本 |
| 可选 | `latent_image` | `LATENT` | 潜空间样本 |
| 可选 | `vae` | `VAE` | 图像编解码器 |
| 可选 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 3 | `negative` | `CONDITIONING` | 条件数据 |
| 输出 4 | `latent` | `LATENT` | 潜空间样本 |
| 输出 5 | `vae` | `VAE` | 图像编解码器 |
| 输出 6 | `image` | `IMAGE` | 图像批次 |
| 输出 7 | `sigmas` | `SIGMAS` | 噪声强度序列 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-12.md)　·　[下一页](ports-14.md)
