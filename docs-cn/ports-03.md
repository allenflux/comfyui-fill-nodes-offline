# ComfyUI\_Fill-Nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-02.md)　·　[下一页](ports-04.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [FL Fal Seedance i2v](#node-21) | `FL_Fal_Seedance_i2v` | 11 / 0 | `IMAGE` · `STRING` |
| [FL Fal Seedream Edit](#node-22) | `FL_Fal_Seedream_Edit` | 7 / 15 | `IMAGE` · `STRING` |
| [FL Fal SeedVR Upscale](#node-23) | `FL_Fal_SeedVR_Upscale` | 4 / 0 | `IMAGE` · `STRING` · `INT` |
| [FL Fal Sora 2](#node-24) | `FL_Fal_Sora` | 8 / 1 | `IMAGE` · `AUDIO` · `STRING` |
| [FL Gemini Image Editor](#node-25) | `FL_GeminiImageEditor` | 9 / 5 | `IMAGE` · `STRING` |
| [FL Gemini Image Gen ADV](#node-26) | `FL_GeminiImageGenADV` | 9 / 3 | `IMAGE` · `STRING` |
| [FL Gemini Text API](#node-27) | `FL_GeminiTextAPI` | 6 / 8 | `STRING` |
| [FL Gemini Video Captioner](#node-28) | `FL_GeminiVideoCaptioner` | 12 / 3 | `STRING` · `IMAGE` |
| [FL Hedra API](#node-29) | `FL_Hedra_API` | 6 / 2 | `IMAGE` · `STRING` |
| [FL PixVerse API](#node-30) | `FL_PixVerseAPI` | 10 / 3 | `IMAGE` · `STRING` |

<a name="node-21"></a>

### FL Fal Seedance i2v

工作流标识 `FL_Fal_Seedance_i2v`　·　菜单 `🏵️Fill Nodes/AI`

```mermaid
flowchart LR
    N["FL Fal Seedance i2v"]
    A["api_key · STRING<br/>image · IMAGE<br/>prompt · STRING<br/>cut_prompt_1 · STRING<br/>另有 7 项"] -->|必填| N
    N -->|输出| Z["frames · IMAGE<br/>video_url · STRING<br/>status_message · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `api_key` | `STRING` | 文本 |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `cut_prompt_1` | `STRING` | 文本 |
| 必填 | `cut_prompt_2` | `STRING` | 文本 |
| 必填 | `cut_prompt_3` | `STRING` | 文本 |
| 必填 | `cut_prompt_4` | `STRING` | 文本 |
| 必填 | `resolution` | `COMBO` | 下拉选项 |
| 必填 | `duration` | `INT` | 3 ～ 12 |
| 必填 | `camera_fixed` | `BOOLEAN` | 布尔值 |
| 必填 | `seed` | `INT` | 整数 |
| 输出 1 | `frames` | `IMAGE` | 图像批次 |
| 输出 2 | `video_url` | `STRING` | 文本 |
| 输出 3 | `status_message` | `STRING` | 文本 |

<a name="node-22"></a>

### FL Fal Seedream Edit

工作流标识 `FL_Fal_Seedream_Edit`　·　菜单 `🏵️Fill Nodes/AI`

```mermaid
flowchart LR
    N["FL Fal Seedream Edit"]
    A["api_key · STRING<br/>prompt · STRING<br/>image_size · COMBO<br/>num_images · INT<br/>另有 3 项"] -->|必填| N
    B["image_1 · IMAGE<br/>image_2 · IMAGE<br/>image_3 · IMAGE<br/>image_4 · IMAGE<br/>另有 11 项"] -->|可选| N
    N -->|输出| Z["images · IMAGE<br/>image_urls · STRING<br/>seed · STRING<br/>status_msg · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `api_key` | `STRING` | 文本 |
| 必填 | `prompt` | `STRING` | 接线输入 |
| 必填 | `image_size` | `COMBO` | 下拉选项 |
| 必填 | `num_images` | `INT` | 1 ～ 4 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `sync_mode` | `BOOLEAN` | 布尔值 |
| 必填 | `max_retries` | `INT` | 1 ～ 5 |
| 可选 | `image_1` | `IMAGE` | 图像批次 |
| 可选 | `image_2` | `IMAGE` | 图像批次 |
| 可选 | `image_3` | `IMAGE` | 图像批次 |
| 可选 | `image_4` | `IMAGE` | 图像批次 |
| 可选 | `image_5` | `IMAGE` | 图像批次 |
| 可选 | `image_6` | `IMAGE` | 图像批次 |
| 可选 | `image_7` | `IMAGE` | 图像批次 |
| 可选 | `image_8` | `IMAGE` | 图像批次 |
| 可选 | `image_9` | `IMAGE` | 图像批次 |
| 可选 | `image_10` | `IMAGE` | 图像批次 |
| 可选 | `retry_indefinitely` | `BOOLEAN` | 布尔值 |
| 可选 | `use_custom_resolution` | `BOOLEAN` | 布尔值 |
| 可选 | `auto_scale_to_minimum` | `BOOLEAN` | 布尔值 |
| 可选 | `custom_width` | `INT` | 256 ～ 4096 |
| 可选 | `custom_height` | `INT` | 256 ～ 4096 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |
| 输出 2 | `image_urls` | `STRING` | 文本 |
| 输出 3 | `seed` | `STRING` | 文本 |
| 输出 4 | `status_msg` | `STRING` | 文本 |

<a name="node-23"></a>

### FL Fal SeedVR Upscale

工作流标识 `FL_Fal_SeedVR_Upscale`　·　菜单 `🏵️Fill Nodes/AI`

```mermaid
flowchart LR
    N["FL Fal SeedVR Upscale"]
    A["api_key · STRING<br/>image · IMAGE<br/>upscale_factor · FLOAT<br/>seed · INT"] -->|必填| N
    N -->|输出| Z["upscaled_image · IMAGE<br/>image_url · STRING<br/>width · INT<br/>height · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `api_key` | `STRING` | 文本 |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `upscale_factor` | `FLOAT` | 1.0 ～ 10.0 |
| 必填 | `seed` | `INT` | 整数 |
| 输出 1 | `upscaled_image` | `IMAGE` | 图像批次 |
| 输出 2 | `image_url` | `STRING` | 文本 |
| 输出 3 | `width` | `INT` | 整数 |
| 输出 4 | `height` | `INT` | 整数 |

<a name="node-24"></a>

### FL Fal Sora 2

工作流标识 `FL_Fal_Sora`　·　菜单 `🏵️Fill Nodes/AI`

```mermaid
flowchart LR
    N["FL Fal Sora 2"]
    A["fal_api_key · STRING<br/>prompt · STRING<br/>use_pro · BOOLEAN<br/>resolution · COMBO<br/>另有 4 项"] -->|必填| N
    B["image · IMAGE"] -->|可选| N
    N -->|输出| Z["frames · IMAGE<br/>audio · AUDIO<br/>video_url · STRING<br/>status_msg · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `fal_api_key` | `STRING` | 文本 |
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `use_pro` | `BOOLEAN` | 布尔值 |
| 必填 | `resolution` | `COMBO` | 下拉选项 |
| 必填 | `aspect_ratio` | `COMBO` | 下拉选项 |
| 必填 | `duration` | `COMBO` | 下拉选项 |
| 必填 | `openai_api_key` | `STRING` | 文本 |
| 必填 | `nth_frame` | `INT` | 1 ～ 4 |
| 可选 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `frames` | `IMAGE` | 图像批次 |
| 输出 2 | `audio` | `AUDIO` | 音频 |
| 输出 3 | `video_url` | `STRING` | 文本 |
| 输出 4 | `status_msg` | `STRING` | 文本 |

<a name="node-25"></a>

### FL Gemini Image Editor

工作流标识 `FL_GeminiImageEditor`　·　菜单 `🏵️Fill Nodes/AI`

```mermaid
flowchart LR
    N["FL Gemini Image Editor"]
    A["prompt · STRING<br/>api_key · STRING<br/>model · COMBO<br/>aspect_ratio · COMBO<br/>另有 5 项"] -->|必填| N
    B["seed · INT<br/>image1 · IMAGE<br/>image2 · IMAGE<br/>image3 · IMAGE<br/>另有 1 项"] -->|可选| N
    N -->|输出| Z["image · IMAGE<br/>API Respond · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `api_key` | `STRING` | 文本 |
| 必填 | `model` | `COMBO` | 下拉选项 |
| 必填 | `aspect_ratio` | `COMBO` | 下拉选项 |
| 必填 | `image_size` | `COMBO` | 下拉选项 |
| 必填 | `always_square` | `BOOLEAN` | 布尔值 |
| 必填 | `temperature` | `FLOAT` | 0.0 ～ 2.0 |
| 必填 | `max_retries` | `INT` | 1 ～ 5 |
| 必填 | `batch_size` | `INT` | 1 ～ 8 |
| 可选 | `seed` | `INT` | 0 ～ 66666666 |
| 可选 | `image1` | `IMAGE` | 图像批次 |
| 可选 | `image2` | `IMAGE` | 图像批次 |
| 可选 | `image3` | `IMAGE` | 图像批次 |
| 可选 | `image4` | `IMAGE` | 图像批次 |
| 输出 1 | `image` | `IMAGE` | 列表 |
| 输出 2 | `API Respond` | `STRING` | 文本 |

<a name="node-26"></a>

### FL Gemini Image Gen ADV

工作流标识 `FL_GeminiImageGenADV`　·　菜单 `🏵️Fill Nodes/AI`

```mermaid
flowchart LR
    N["FL Gemini Image Gen ADV"]
    A["inputcount · INT<br/>api_key · STRING<br/>model · COMBO<br/>aspect_ratio · COMBO<br/>另有 5 项"] -->|必填| N
    B["image_1 · IMAGE<br/>seed · INT<br/>retry_indefinitely · BOOLEAN"] -->|可选| N
    N -->|输出| Z["images · IMAGE<br/>API_responses · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `inputcount` | `INT` | 1 ～ 100 |
| 必填 | `api_key` | `STRING` | 文本 |
| 必填 | `model` | `COMBO` | 下拉选项 |
| 必填 | `aspect_ratio` | `COMBO` | 下拉选项 |
| 必填 | `image_size` | `COMBO` | 下拉选项 |
| 必填 | `always_square` | `BOOLEAN` | 布尔值 |
| 必填 | `temperature` | `FLOAT` | 0.0 ～ 2.0 |
| 必填 | `max_retries` | `INT` | 1 ～ 5 |
| 必填 | `prompt_1` | `STRING` | 接线输入 |
| 可选 | `image_1` | `IMAGE` | 图像批次 |
| 可选 | `seed` | `INT` | 0 ～ 16777215 |
| 可选 | `retry_indefinitely` | `BOOLEAN` | 布尔值 |
| 输出 1 | `images` | `IMAGE` | 列表 |
| 输出 2 | `API_responses` | `STRING` | 文本 |

<a name="node-27"></a>

### FL Gemini Text API

工作流标识 `FL_GeminiTextAPI`　·　菜单 `🏵️Fill Nodes/AI`

```mermaid
flowchart LR
    N["FL Gemini Text API"]
    A["prompt · STRING<br/>api_key · STRING<br/>model · COMBO<br/>temperature · FLOAT<br/>另有 2 项"] -->|必填| N
    B["system_instructions · STRING<br/>top_p · FLOAT<br/>top_k · INT<br/>thinking_level · COMBO<br/>另有 4 项"] -->|可选| N
    N -->|输出| Z["response · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `api_key` | `STRING` | 文本 |
| 必填 | `model` | `COMBO` | 下拉选项 |
| 必填 | `temperature` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `max_output_tokens` | `INT` | 64 ～ 65536 |
| 必填 | `seed` | `INT` | 0 ～ 16777215 |
| 可选 | `system_instructions` | `STRING` | 文本 |
| 可选 | `top_p` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `top_k` | `INT` | 1 ～ 100 |
| 可选 | `thinking_level` | `COMBO` | 下拉选项 |
| 可选 | `custom_model` | `STRING` | 文本 |
| 可选 | `audio` | `AUDIO` | 音频 |
| 可选 | `image` | `IMAGE` | 图像批次 |
| 可选 | `video` | `VIDEO` | 视频 |
| 输出 1 | `response` | `STRING` | 文本 |

<a name="node-28"></a>

### FL Gemini Video Captioner

工作流标识 `FL_GeminiVideoCaptioner`　·　菜单 `🏵️Fill Nodes/AI`

```mermaid
flowchart LR
    N["FL Gemini Video Captioner"]
    A["api_key · STRING<br/>model · COMBO<br/>frames_per_second · FLOAT<br/>max_duration_minutes · FLOAT<br/>另有 8 项"] -->|必填| N
    B["video_path · STRING<br/>image · IMAGE<br/>custom_model · STRING"] -->|可选| N
    N -->|输出| Z["caption · STRING<br/>sampled_frame · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `api_key` | `STRING` | 文本 |
| 必填 | `model` | `COMBO` | 下拉选项 |
| 必填 | `frames_per_second` | `FLOAT` | 0.1 ～ 10.0 |
| 必填 | `max_duration_minutes` | `FLOAT` | 0.1 ～ 45.0 |
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `process_audio` | `COMBO` | 下拉选项 |
| 必填 | `temperature` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `max_output_tokens` | `INT` | 50 ～ 65536 |
| 必填 | `top_p` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `top_k` | `INT` | 1 ～ 100 |
| 必填 | `seed` | `INT` | 0 ～ 16777215 |
| 必填 | `thinking_level` | `COMBO` | 下拉选项 |
| 可选 | `video_path` | `STRING` | 文本 |
| 可选 | `image` | `IMAGE` | 图像批次 |
| 可选 | `custom_model` | `STRING` | 文本 |
| 输出 1 | `caption` | `STRING` | 文本 |
| 输出 2 | `sampled_frame` | `IMAGE` | 图像批次 |

<a name="node-29"></a>

### FL Hedra API

工作流标识 `FL_Hedra_API`　·　菜单 `🏵️Fill Nodes/AI`

```mermaid
flowchart LR
    N["FL Hedra API"]
    A["api_key · STRING<br/>image · IMAGE<br/>audio_file_path · STRING<br/>text_prompt · STRING<br/>另有 2 项"] -->|必填| N
    B["duration_seconds · FLOAT<br/>seed · INT"] -->|可选| N
    N -->|输出| Z["frames · IMAGE<br/>api_log · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `api_key` | `STRING` | 文本 |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `audio_file_path` | `STRING` | 文本 |
| 必填 | `text_prompt` | `STRING` | 文本 |
| 必填 | `aspect_ratio` | `COMBO` | 下拉选项 |
| 必填 | `resolution` | `COMBO` | 下拉选项 |
| 可选 | `duration_seconds` | `FLOAT` | 浮点数 |
| 可选 | `seed` | `INT` | 整数 |
| 输出 1 | `frames` | `IMAGE` | 图像批次 |
| 输出 2 | `api_log` | `STRING` | 文本 |

<a name="node-30"></a>

### FL PixVerse API

工作流标识 `FL_PixVerseAPI`　·　菜单 `🏵️Fill Nodes/AI`

```mermaid
flowchart LR
    N["FL PixVerse API"]
    A["api_key · STRING<br/>prompt · STRING<br/>negative_prompt · STRING<br/>duration · INT<br/>另有 6 项"] -->|必填| N
    B["image · IMAGE<br/>first_frame_img · IMAGE<br/>last_frame_img · IMAGE"] -->|可选| N
    N -->|输出| Z["frames_1 · IMAGE<br/>frames_2 · IMAGE<br/>frames_3 · IMAGE<br/>frames_4 · IMAGE<br/>另有 4 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `api_key` | `STRING` | 文本 |
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `negative_prompt` | `STRING` | 文本 |
| 必填 | `duration` | `INT` | 5 ～ 8 |
| 必填 | `quality` | `COMBO` | 下拉选项 |
| 必填 | `motion_mode` | `COMBO` | 下拉选项 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `batch_size` | `INT` | 1 ～ 5 |
| 必填 | `nth_frame` | `INT` | 1 ～ 4 |
| 必填 | `use_transition` | `BOOLEAN` | 布尔值 |
| 可选 | `image` | `IMAGE` | 图像批次 |
| 可选 | `first_frame_img` | `IMAGE` | 图像批次 |
| 可选 | `last_frame_img` | `IMAGE` | 图像批次 |
| 输出 1 | `frames_1` | `IMAGE` | 图像批次 |
| 输出 2 | `frames_2` | `IMAGE` | 图像批次 |
| 输出 3 | `frames_3` | `IMAGE` | 图像批次 |
| 输出 4 | `frames_4` | `IMAGE` | 图像批次 |
| 输出 5 | `frames_5` | `IMAGE` | 图像批次 |
| 输出 6 | `video_urls` | `STRING` | 文本 |
| 输出 7 | `status_msg` | `STRING` | 文本 |
| 输出 8 | `credit_balance` | `STRING` | 文本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-02.md)　·　[下一页](ports-04.md)
