# Fill Nodes · Node reference

[Node index](nodes.md) · [Previous](ports-03.md) · [Next](ports-05.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `FL_RunwayAct2` · Menu `🏵️Fill Nodes/AI`

![FL Runway Act2 · wiring diagram](../docs-cn/art/node-031.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `api_key` | `STRING` | Text |
| Required | `character_type` | `COMBO` | Dropdown |
| Required | `ratio` | `COMBO` | Dropdown |
| Required | `runway_api_version` | `STRING` | Text |
| Optional | `character_video` | `IMAGE` | Image batch |
| Optional | `character_image` | `IMAGE` | Image batch |
| Optional | `reference_video` | `IMAGE` | Image batch |
| Optional | `body_control` | `BOOLEAN` | Boolean |
| Optional | `expression_intensity` | `INT` | 1 to 5 |
| Optional | `seed` | `INT` | Integer |
| Optional | `public_figure_threshold` | `COMBO` | Dropdown |
| Optional | `polling_interval` | `INT` | 1 to 60 |
| Optional | `max_polling_attempts` | `INT` | 1 to 120 |
| Optional | `timeout_sdk` | `FLOAT` | 5.0 to 300.0 |
| Optional | `timeout_download` | `FLOAT` | 5.0 to 600.0 |
| Output 1 | `video_frames` | `IMAGE` | Image batch |
| Output 2 | `status_text` | `STRING` | Text |

<a name="node-32"></a>

### FL Runway Image API

Workflow ID `FL_RunwayImageAPI` · Menu `🏵️Fill Nodes/AI`

![FL Runway Image API · wiring diagram](../docs-cn/art/node-032.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `api_key` | `STRING` | Text |
| Required | `prompt` | `STRING` | Text |
| Required | `ratio` | `COMBO` | Dropdown |
| Required | `runway_api_version` | `STRING` | Text |
| Optional | `image1` | `IMAGE` | Image batch |
| Optional | `image2` | `IMAGE` | Image batch |
| Optional | `image3` | `IMAGE` | Image batch |
| Optional | `tag1` | `STRING` | Text |
| Optional | `tag2` | `STRING` | Text |
| Optional | `tag3` | `STRING` | Text |
| Optional | `seed` | `INT` | Integer |
| Optional | `public_figure_threshold` | `COMBO` | Dropdown |
| Optional | `polling_interval` | `INT` | 1 to 60 |
| Optional | `max_polling_attempts` | `INT` | 1 to 120 |
| Optional | `timeout_sdk` | `FLOAT` | 5.0 to 300.0 |
| Optional | `timeout_download` | `FLOAT` | 5.0 to 300.0 |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `status_text` | `STRING` | Text |

<a name="node-33"></a>

### FL Vertex Gemini 2.5 Flash Image

Workflow ID `FL_VertexGemini25FlashImage` · Menu `🏵️Fill Nodes/AI`

![FL Vertex Gemini 2.5 Flash Image · wiring diagram](../docs-cn/art/node-033.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `prompt` | `STRING` | Text |
| Required | `service_account_json` | `STRING` | Text |
| Required | `batch_count` | `INT` | 1 to 8 |
| Required | `temperature` | `FLOAT` | 0.0 to 2.0 |
| Required | `seed` | `INT` | 0 to 666666 |
| Optional | `reference_image_1` | `IMAGE` | Image batch |
| Optional | `reference_image_2` | `IMAGE` | Image batch |
| Optional | `reference_image_3` | `IMAGE` | Image batch |
| Output 1 | `images` | `IMAGE` | Image batch |
| Output 2 | `API_Response` | `STRING` | Text |

<a name="node-34"></a>

### FL Vertex Veo3

Workflow ID `FL_Veo3VideoGen` · Menu `🏵️Fill Nodes/AI`

![FL Vertex Veo3 · wiring diagram](../docs-cn/art/node-034.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `prompt` | `STRING` | Text |
| Required | `service_account_json` | `STRING` | Text |
| Required | `model` | `COMBO` | Dropdown |
| Required | `aspect_ratio` | `COMBO` | Dropdown |
| Required | `resolution` | `COMBO` | Dropdown |
| Required | `max_retries` | `INT` | 1 to 10 |
| Required | `polling_interval` | `INT` | 5 to 60 |
| Required | `max_wait_time` | `INT` | 60 to 600 |
| Optional | `negative_prompt` | `STRING` | Text |
| Optional | `seed` | `INT` | Integer |
| Optional | `reference_image` | `IMAGE` | Image batch |
| Optional | `enable_person_generation` | `BOOLEAN` | Boolean |
| Output 1 | `frames` | `IMAGE` | Image batch |
| Output 2 | `video_path` | `STRING` | Text |
| Output 3 | `API_Response` | `STRING` | Text |

<a name="node-35"></a>

### FL API Base64 Image Loader

Workflow ID `FL_API_Base64_ImageLoader` · Menu `🏵️Fill Nodes/API Tools`

![FL API Base64 Image Loader · wiring diagram](../docs-cn/art/node-035.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `base64_string` | `STRING` | Text |
| Required | `job_id` | `STRING` | Text |
| Required | `user_id` | `STRING` | Text |
| Required | `category` | `STRING` | Text |
| Optional | `resize_width` | `INT` | 0 to 8192 |
| Optional | `resize_height` | `INT` | 0 to 8192 |
| Optional | `maintain_aspect_ratio` | `BOOLEAN` | Boolean |
| Optional | `auto_clean_base64` | `BOOLEAN` | Boolean |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `width` | `INT` | Integer |
| Output 3 | `height` | `INT` | Integer |
| Output 4 | `job_id` | `STRING` | Text |
| Output 5 | `user_id` | `STRING` | Text |
| Output 6 | `category` | `STRING` | Text |

<a name="node-36"></a>

### FL API Image Saver

Workflow ID `FL_API_ImageSaver` · Menu `🏵️Fill Nodes/API Tools`

![FL API Image Saver · wiring diagram](../docs-cn/art/node-036.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `job_id` | `STRING` | Text |
| Required | `user_id` | `STRING` | Text |
| Required | `category` | `STRING` | Text |
| Required | `base_output_dir` | `STRING` | Text |
| Required | `image_format` | `STRING` | Text |
| Required | `image_quality` | `INT` | 1 to 100 |
| Output 1 | `saved_path` | `STRING` | Text |
| Output 2 | `job_id` | `STRING` | Text |
| Output 3 | `user_id` | `STRING` | Text |
| Output 4 | `category` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-37"></a>

### FL Audio Beat Prompt Envelope

Workflow ID `FL_Audio_Beat_Prompt_Envelope` · Menu `🏵️Fill Nodes/Audio`

![FL Audio Beat Prompt Envelope · wiring diagram](../docs-cn/art/node-037.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `beat_positions` | `STRING` | Connected input |
| Required | `reactive_prompt` | `STRING` | Text |
| Required | `beat_stride` | `INT` | 1 to 64 |
| Required | `beat_phase` | `INT` | 0 to 63 |
| Required | `attack_beats` | `FLOAT` | 0.0 to 8.0 |
| Required | `hold_beats` | `FLOAT` | 0.0 to 8.0 |
| Required | `release_beats` | `FLOAT` | 0.0 to 8.0 |
| Required | `floor_strength` | `FLOAT` | 0.0 to 8.0 |
| Required | `peak_strength` | `FLOAT` | 0.0 to 8.0 |
| Required | `curve` | `COMBO` | Dropdown |
| Required | `fps` | `FLOAT` | 1.0 to 120.0 |
| Output 1 | `prompt_envelope` | `FL_PROMPT_ENVELOPE` | — |
| Output 2 | `envelope` | `FL_AUDIO_ENVELOPE` | — |
| Output 3 | `preview` | `STRING` | Text |

<a name="node-38"></a>

### FL Audio Beat Prompt Schedule

Workflow ID `FL_Audio_Beat_Prompt_Schedule` · Menu `🏵️Fill Nodes/Audio`

![FL Audio Beat Prompt Schedule · wiring diagram](../docs-cn/art/node-038.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `timeline` | `STRING` | Text |
| Required | `default_fade_in` | `FLOAT` | 0.0 to 864000.0 |
| Required | `default_fade_out` | `FLOAT` | 0.0 to 864000.0 |
| Required | `curve` | `COMBO` | Dropdown |
| Required | `time_unit` | `COMBO` | Dropdown |
| Required | `fps` | `FLOAT` | 1.0 to 240.0 |
| Required | `sequence_duration` | `INT` | 0 to 864000 |
| Required | `trim_start_frame` | `INT` | 0 to 864000 |
| Required | `half_time` | `BOOLEAN` | Boolean |
| Required | `beat_offset_ms` | `INT` | -1000 to 1000 |
| Required | `analysis_source` | `COMBO` | Dropdown |
| Required | `beat_grid_density` | `COMBO` | Dropdown |
| Required | `render_groups` | `STRING` | Text |
| Required | `analysis_cache_key` | `STRING` | Text |
| Required | `envelope_layers` | `STRING` | Text |
| Optional | `beat_positions` | `STRING` | Connected input |
| Optional | `audio_file` | `COMBO` | Dropdown |
| Optional | `reference_schedule` | `STRING` | Text |
| Output 1 | `prompt_schedule` | `FL_PROMPT_SCHEDULE` | — |
| Output 2 | `total_frames` | `INT` | Integer |
| Output 3 | `audio` | `AUDIO` | Audio |
| Output 4 | `BPM` | `FLOAT` | Float |
| Output 5 | `envelope_1` | `FL_AUDIO_ENVELOPE` | — |
| Output 6 | `envelope_2` | `FL_AUDIO_ENVELOPE` | — |
| Output 7 | `envelope_3` | `FL_AUDIO_ENVELOPE` | — |
| Output 8 | `prompt_envelopes` | `FL_PROMPT_ENVELOPE_SET` | — |

<a name="node-39"></a>

### FL Audio Beat Visualizer

Workflow ID `FL_Audio_Beat_Visualizer` · Menu `🏵️Fill Nodes/Audio`

![FL Audio Beat Visualizer · wiring diagram](../docs-cn/art/node-039.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sequence_json` | `STRING` | Text |
| Optional | `images` | `IMAGE` | Image batch |
| Optional | `use_black_white` | `BOOLEAN` | Boolean |
| Optional | `width` | `INT` | 64 to 4096 |
| Optional | `height` | `INT` | 64 to 4096 |
| Optional | `start_with_white` | `BOOLEAN` | Boolean |
| Output 1 | `frames` | `IMAGE` | Image batch |

<a name="node-40"></a>

### FL Audio BPM Analyzer

Workflow ID `FL_Audio_BPM_Analyzer` · Menu `🏵️Fill Nodes/Audio`

![FL Audio BPM Analyzer · wiring diagram](../docs-cn/art/node-040.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio` | `AUDIO` | Audio |
| Optional | `half_time` | `BOOLEAN` | Boolean |
| Optional | `beat_offset_ms` | `INT` | -1000 to 1000 |
| Output 1 | `audio` | `AUDIO` | Audio |
| Output 2 | `bpm` | `FLOAT` | Float |
| Output 3 | `beat_positions` | `STRING` | Text |
| Output 4 | `visualization` | `IMAGE` | Image batch |

[Node index](nodes.md) · [Previous](ports-03.md) · [Next](ports-05.md)
