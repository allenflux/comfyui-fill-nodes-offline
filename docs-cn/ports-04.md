# ComfyUI\_Fill-Nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-03.md)　·　[下一页](ports-05.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [FL Runway Act2](#node-31) | `FL_RunwayAct2` | 4 / 11 | `IMAGE` · `STRING` |
| [FL Runway Image API](#node-32) | `FL_RunwayImageAPI` | 4 / 12 | `IMAGE` · `STRING` |
| [FL Vertex Gemini 2.5 Flash Image](#node-33) | `FL_VertexGemini25FlashImage` | 5 / 3 | `IMAGE` · `STRING` |
| [FL Vertex Veo3](#node-34) | `FL_Veo3VideoGen` | 8 / 4 | `IMAGE` · `STRING` |
| [FL API Base64 Image Loader](#node-35) | `FL_API_Base64_ImageLoader` | 4 / 4 | `IMAGE` · `INT` · `STRING` |
| [FL API Image Saver](#node-36) | `FL_API_ImageSaver` | 7 / 0 | `STRING` |
| [FL Audio Beat Prompt Envelope](#node-37) | `FL_Audio_Beat_Prompt_Envelope` | 11 / 0 | `FL_PROMPT_ENVELOPE` · `FL_AUDIO_ENVELOPE` · `STRING` |
| [FL Audio Beat Prompt Schedule](#node-38) | `FL_Audio_Beat_Prompt_Schedule` | 15 / 3 | `FL_PROMPT_SCHEDULE` · `INT` · `AUDIO` … |
| [FL Audio Beat Visualizer](#node-39) | `FL_Audio_Beat_Visualizer` | 1 / 5 | `IMAGE` |
| [FL Audio BPM Analyzer](#node-40) | `FL_Audio_BPM_Analyzer` | 1 / 2 | `AUDIO` · `FLOAT` · `STRING` … |

<a name="node-31"></a>

### FL Runway Act2

工作流标识 `FL_RunwayAct2`　·　菜单 `🏵️Fill Nodes/AI`

```mermaid
flowchart LR
    N["FL Runway Act2"]
    A["api_key · STRING<br/>character_type · COMBO<br/>ratio · COMBO<br/>runway_api_version · STRING"] -->|必填| N
    B["character_video · IMAGE<br/>character_image · IMAGE<br/>reference_video · IMAGE<br/>body_control · BOOLEAN<br/>另有 7 项"] -->|可选| N
    N -->|输出| Z["video_frames · IMAGE<br/>status_text · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `api_key` | `STRING` | 文本 |
| 必填 | `character_type` | `COMBO` | 下拉选项 |
| 必填 | `ratio` | `COMBO` | 下拉选项 |
| 必填 | `runway_api_version` | `STRING` | 文本 |
| 可选 | `character_video` | `IMAGE` | 图像批次 |
| 可选 | `character_image` | `IMAGE` | 图像批次 |
| 可选 | `reference_video` | `IMAGE` | 图像批次 |
| 可选 | `body_control` | `BOOLEAN` | 布尔值 |
| 可选 | `expression_intensity` | `INT` | 1 ～ 5 |
| 可选 | `seed` | `INT` | 整数 |
| 可选 | `public_figure_threshold` | `COMBO` | 下拉选项 |
| 可选 | `polling_interval` | `INT` | 1 ～ 60 |
| 可选 | `max_polling_attempts` | `INT` | 1 ～ 120 |
| 可选 | `timeout_sdk` | `FLOAT` | 5.0 ～ 300.0 |
| 可选 | `timeout_download` | `FLOAT` | 5.0 ～ 600.0 |
| 输出 1 | `video_frames` | `IMAGE` | 图像批次 |
| 输出 2 | `status_text` | `STRING` | 文本 |

<a name="node-32"></a>

### FL Runway Image API

工作流标识 `FL_RunwayImageAPI`　·　菜单 `🏵️Fill Nodes/AI`

```mermaid
flowchart LR
    N["FL Runway Image API"]
    A["api_key · STRING<br/>prompt · STRING<br/>ratio · COMBO<br/>runway_api_version · STRING"] -->|必填| N
    B["image1 · IMAGE<br/>image2 · IMAGE<br/>image3 · IMAGE<br/>tag1 · STRING<br/>另有 8 项"] -->|可选| N
    N -->|输出| Z["image · IMAGE<br/>status_text · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `api_key` | `STRING` | 文本 |
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `ratio` | `COMBO` | 下拉选项 |
| 必填 | `runway_api_version` | `STRING` | 文本 |
| 可选 | `image1` | `IMAGE` | 图像批次 |
| 可选 | `image2` | `IMAGE` | 图像批次 |
| 可选 | `image3` | `IMAGE` | 图像批次 |
| 可选 | `tag1` | `STRING` | 文本 |
| 可选 | `tag2` | `STRING` | 文本 |
| 可选 | `tag3` | `STRING` | 文本 |
| 可选 | `seed` | `INT` | 整数 |
| 可选 | `public_figure_threshold` | `COMBO` | 下拉选项 |
| 可选 | `polling_interval` | `INT` | 1 ～ 60 |
| 可选 | `max_polling_attempts` | `INT` | 1 ～ 120 |
| 可选 | `timeout_sdk` | `FLOAT` | 5.0 ～ 300.0 |
| 可选 | `timeout_download` | `FLOAT` | 5.0 ～ 300.0 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `status_text` | `STRING` | 文本 |

<a name="node-33"></a>

### FL Vertex Gemini 2.5 Flash Image

工作流标识 `FL_VertexGemini25FlashImage`　·　菜单 `🏵️Fill Nodes/AI`

```mermaid
flowchart LR
    N["FL Vertex Gemini 2.5 Flash Image"]
    A["prompt · STRING<br/>service_account_json · STRING<br/>batch_count · INT<br/>temperature · FLOAT<br/>另有 1 项"] -->|必填| N
    B["reference_image_1 · IMAGE<br/>reference_image_2 · IMAGE<br/>reference_image_3 · IMAGE"] -->|可选| N
    N -->|输出| Z["images · IMAGE<br/>API_Response · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `service_account_json` | `STRING` | 文本 |
| 必填 | `batch_count` | `INT` | 1 ～ 8 |
| 必填 | `temperature` | `FLOAT` | 0.0 ～ 2.0 |
| 必填 | `seed` | `INT` | 0 ～ 666666 |
| 可选 | `reference_image_1` | `IMAGE` | 图像批次 |
| 可选 | `reference_image_2` | `IMAGE` | 图像批次 |
| 可选 | `reference_image_3` | `IMAGE` | 图像批次 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |
| 输出 2 | `API_Response` | `STRING` | 文本 |

<a name="node-34"></a>

### FL Vertex Veo3

工作流标识 `FL_Veo3VideoGen`　·　菜单 `🏵️Fill Nodes/AI`

```mermaid
flowchart LR
    N["FL Vertex Veo3"]
    A["prompt · STRING<br/>service_account_json · STRING<br/>model · COMBO<br/>aspect_ratio · COMBO<br/>另有 4 项"] -->|必填| N
    B["negative_prompt · STRING<br/>seed · INT<br/>reference_image · IMAGE<br/>enable_person_generation · BOOLEAN"] -->|可选| N
    N -->|输出| Z["frames · IMAGE<br/>video_path · STRING<br/>API_Response · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `service_account_json` | `STRING` | 文本 |
| 必填 | `model` | `COMBO` | 下拉选项 |
| 必填 | `aspect_ratio` | `COMBO` | 下拉选项 |
| 必填 | `resolution` | `COMBO` | 下拉选项 |
| 必填 | `max_retries` | `INT` | 1 ～ 10 |
| 必填 | `polling_interval` | `INT` | 5 ～ 60 |
| 必填 | `max_wait_time` | `INT` | 60 ～ 600 |
| 可选 | `negative_prompt` | `STRING` | 文本 |
| 可选 | `seed` | `INT` | 整数 |
| 可选 | `reference_image` | `IMAGE` | 图像批次 |
| 可选 | `enable_person_generation` | `BOOLEAN` | 布尔值 |
| 输出 1 | `frames` | `IMAGE` | 图像批次 |
| 输出 2 | `video_path` | `STRING` | 文本 |
| 输出 3 | `API_Response` | `STRING` | 文本 |

<a name="node-35"></a>

### FL API Base64 Image Loader

工作流标识 `FL_API_Base64_ImageLoader`　·　菜单 `🏵️Fill Nodes/API Tools`

```mermaid
flowchart LR
    N["FL API Base64 Image Loader"]
    A["base64_string · STRING<br/>job_id · STRING<br/>user_id · STRING<br/>category · STRING"] -->|必填| N
    B["resize_width · INT<br/>resize_height · INT<br/>maintain_aspect_ratio · BOOLEAN<br/>auto_clean_base64 · BOOLEAN"] -->|可选| N
    N -->|输出| Z["image · IMAGE<br/>width · INT<br/>height · INT<br/>job_id · STRING<br/>另有 2 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `base64_string` | `STRING` | 文本 |
| 必填 | `job_id` | `STRING` | 文本 |
| 必填 | `user_id` | `STRING` | 文本 |
| 必填 | `category` | `STRING` | 文本 |
| 可选 | `resize_width` | `INT` | 0 ～ 8192 |
| 可选 | `resize_height` | `INT` | 0 ～ 8192 |
| 可选 | `maintain_aspect_ratio` | `BOOLEAN` | 布尔值 |
| 可选 | `auto_clean_base64` | `BOOLEAN` | 布尔值 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `width` | `INT` | 整数 |
| 输出 3 | `height` | `INT` | 整数 |
| 输出 4 | `job_id` | `STRING` | 文本 |
| 输出 5 | `user_id` | `STRING` | 文本 |
| 输出 6 | `category` | `STRING` | 文本 |

<a name="node-36"></a>

### FL API Image Saver

工作流标识 `FL_API_ImageSaver`　·　菜单 `🏵️Fill Nodes/API Tools`

```mermaid
flowchart LR
    N["FL API Image Saver"]
    A["image · IMAGE<br/>job_id · STRING<br/>user_id · STRING<br/>category · STRING<br/>另有 3 项"] -->|必填| N
    N -->|输出| Z["saved_path · STRING<br/>job_id · STRING<br/>user_id · STRING<br/>category · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `job_id` | `STRING` | 文本 |
| 必填 | `user_id` | `STRING` | 文本 |
| 必填 | `category` | `STRING` | 文本 |
| 必填 | `base_output_dir` | `STRING` | 文本 |
| 必填 | `image_format` | `STRING` | 文本 |
| 必填 | `image_quality` | `INT` | 1 ～ 100 |
| 输出 1 | `saved_path` | `STRING` | 文本 |
| 输出 2 | `job_id` | `STRING` | 文本 |
| 输出 3 | `user_id` | `STRING` | 文本 |
| 输出 4 | `category` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-37"></a>

### FL Audio Beat Prompt Envelope

工作流标识 `FL_Audio_Beat_Prompt_Envelope`　·　菜单 `🏵️Fill Nodes/Audio`

```mermaid
flowchart LR
    N["FL Audio Beat Prompt Envelope"]
    A["beat_positions · STRING<br/>reactive_prompt · STRING<br/>beat_stride · INT<br/>beat_phase · INT<br/>另有 7 项"] -->|必填| N
    N -->|输出| Z["prompt_envelope · FL_PROMPT_ENVELOPE<br/>envelope · FL_AUDIO_ENVELOPE<br/>preview · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `beat_positions` | `STRING` | 接线输入 |
| 必填 | `reactive_prompt` | `STRING` | 文本 |
| 必填 | `beat_stride` | `INT` | 1 ～ 64 |
| 必填 | `beat_phase` | `INT` | 0 ～ 63 |
| 必填 | `attack_beats` | `FLOAT` | 0.0 ～ 8.0 |
| 必填 | `hold_beats` | `FLOAT` | 0.0 ～ 8.0 |
| 必填 | `release_beats` | `FLOAT` | 0.0 ～ 8.0 |
| 必填 | `floor_strength` | `FLOAT` | 0.0 ～ 8.0 |
| 必填 | `peak_strength` | `FLOAT` | 0.0 ～ 8.0 |
| 必填 | `curve` | `COMBO` | 下拉选项 |
| 必填 | `fps` | `FLOAT` | 1.0 ～ 120.0 |
| 输出 1 | `prompt_envelope` | `FL_PROMPT_ENVELOPE` | — |
| 输出 2 | `envelope` | `FL_AUDIO_ENVELOPE` | — |
| 输出 3 | `preview` | `STRING` | 文本 |

<a name="node-38"></a>

### FL Audio Beat Prompt Schedule

工作流标识 `FL_Audio_Beat_Prompt_Schedule`　·　菜单 `🏵️Fill Nodes/Audio`

```mermaid
flowchart LR
    N["FL Audio Beat Prompt Schedule"]
    A["timeline · STRING<br/>default_fade_in · FLOAT<br/>default_fade_out · FLOAT<br/>curve · COMBO<br/>另有 11 项"] -->|必填| N
    B["beat_positions · STRING<br/>audio_file · COMBO<br/>reference_schedule · STRING"] -->|可选| N
    N -->|输出| Z["prompt_schedule · FL_PROMPT_SCHEDULE<br/>total_frames · INT<br/>audio · AUDIO<br/>BPM · FLOAT<br/>另有 4 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `timeline` | `STRING` | 文本 |
| 必填 | `default_fade_in` | `FLOAT` | 0.0 ～ 864000.0 |
| 必填 | `default_fade_out` | `FLOAT` | 0.0 ～ 864000.0 |
| 必填 | `curve` | `COMBO` | 下拉选项 |
| 必填 | `time_unit` | `COMBO` | 下拉选项 |
| 必填 | `fps` | `FLOAT` | 1.0 ～ 240.0 |
| 必填 | `sequence_duration` | `INT` | 0 ～ 864000 |
| 必填 | `trim_start_frame` | `INT` | 0 ～ 864000 |
| 必填 | `half_time` | `BOOLEAN` | 布尔值 |
| 必填 | `beat_offset_ms` | `INT` | -1000 ～ 1000 |
| 必填 | `analysis_source` | `COMBO` | 下拉选项 |
| 必填 | `beat_grid_density` | `COMBO` | 下拉选项 |
| 必填 | `render_groups` | `STRING` | 文本 |
| 必填 | `analysis_cache_key` | `STRING` | 文本 |
| 必填 | `envelope_layers` | `STRING` | 文本 |
| 可选 | `beat_positions` | `STRING` | 接线输入 |
| 可选 | `audio_file` | `COMBO` | 下拉选项 |
| 可选 | `reference_schedule` | `STRING` | 文本 |
| 输出 1 | `prompt_schedule` | `FL_PROMPT_SCHEDULE` | — |
| 输出 2 | `total_frames` | `INT` | 整数 |
| 输出 3 | `audio` | `AUDIO` | 音频 |
| 输出 4 | `BPM` | `FLOAT` | 浮点数 |
| 输出 5 | `envelope_1` | `FL_AUDIO_ENVELOPE` | — |
| 输出 6 | `envelope_2` | `FL_AUDIO_ENVELOPE` | — |
| 输出 7 | `envelope_3` | `FL_AUDIO_ENVELOPE` | — |
| 输出 8 | `prompt_envelopes` | `FL_PROMPT_ENVELOPE_SET` | — |

<a name="node-39"></a>

### FL Audio Beat Visualizer

工作流标识 `FL_Audio_Beat_Visualizer`　·　菜单 `🏵️Fill Nodes/Audio`

```mermaid
flowchart LR
    N["FL Audio Beat Visualizer"]
    A["sequence_json · STRING"] -->|必填| N
    B["images · IMAGE<br/>use_black_white · BOOLEAN<br/>width · INT<br/>height · INT<br/>另有 1 项"] -->|可选| N
    N -->|输出| Z["frames · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sequence_json` | `STRING` | 文本 |
| 可选 | `images` | `IMAGE` | 图像批次 |
| 可选 | `use_black_white` | `BOOLEAN` | 布尔值 |
| 可选 | `width` | `INT` | 64 ～ 4096 |
| 可选 | `height` | `INT` | 64 ～ 4096 |
| 可选 | `start_with_white` | `BOOLEAN` | 布尔值 |
| 输出 1 | `frames` | `IMAGE` | 图像批次 |

<a name="node-40"></a>

### FL Audio BPM Analyzer

工作流标识 `FL_Audio_BPM_Analyzer`　·　菜单 `🏵️Fill Nodes/Audio`

```mermaid
flowchart LR
    N["FL Audio BPM Analyzer"]
    A["audio · AUDIO"] -->|必填| N
    B["half_time · BOOLEAN<br/>beat_offset_ms · INT"] -->|可选| N
    N -->|输出| Z["audio · AUDIO<br/>bpm · FLOAT<br/>beat_positions · STRING<br/>visualization · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio` | `AUDIO` | 音频 |
| 可选 | `half_time` | `BOOLEAN` | 布尔值 |
| 可选 | `beat_offset_ms` | `INT` | -1000 ～ 1000 |
| 输出 1 | `audio` | `AUDIO` | 音频 |
| 输出 2 | `bpm` | `FLOAT` | 浮点数 |
| 输出 3 | `beat_positions` | `STRING` | 文本 |
| 输出 4 | `visualization` | `IMAGE` | 图像批次 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-03.md)　·　[下一页](ports-05.md)
