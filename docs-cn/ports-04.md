# Fill Nodes · 接线图册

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

![FL Runway Act2 · 接线图](art/node-031.svg)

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

![FL Runway Image API · 接线图](art/node-032.svg)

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

![FL Vertex Gemini 2.5 Flash Image · 接线图](art/node-033.svg)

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

![FL Vertex Veo3 · 接线图](art/node-034.svg)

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

![FL API Base64 Image Loader · 接线图](art/node-035.svg)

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

![FL API Image Saver · 接线图](art/node-036.svg)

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

![FL Audio Beat Prompt Envelope · 接线图](art/node-037.svg)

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

![FL Audio Beat Prompt Schedule · 接线图](art/node-038.svg)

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

![FL Audio Beat Visualizer · 接线图](art/node-039.svg)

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

![FL Audio BPM Analyzer · 接线图](art/node-040.svg)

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
