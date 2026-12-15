# Fill Nodes · Node reference

[Node index](nodes.md) · [Previous](ports-02.md) · [Next](ports-04.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `FL_Fal_Seedance_i2v` · Menu `🏵️Fill Nodes/AI`

![FL Fal Seedance i2v · wiring diagram](../docs-cn/art/node-021.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `api_key` | `STRING` | Text |
| Required | `image` | `IMAGE` | Image batch |
| Required | `prompt` | `STRING` | Text |
| Required | `cut_prompt_1` | `STRING` | Text |
| Required | `cut_prompt_2` | `STRING` | Text |
| Required | `cut_prompt_3` | `STRING` | Text |
| Required | `cut_prompt_4` | `STRING` | Text |
| Required | `resolution` | `COMBO` | Dropdown |
| Required | `duration` | `INT` | 3 to 12 |
| Required | `camera_fixed` | `BOOLEAN` | Boolean |
| Required | `seed` | `INT` | Integer |
| Output 1 | `frames` | `IMAGE` | Image batch |
| Output 2 | `video_url` | `STRING` | Text |
| Output 3 | `status_message` | `STRING` | Text |

<a name="node-22"></a>

### FL Fal Seedream Edit

Workflow ID `FL_Fal_Seedream_Edit` · Menu `🏵️Fill Nodes/AI`

![FL Fal Seedream Edit · wiring diagram](../docs-cn/art/node-022.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `api_key` | `STRING` | Text |
| Required | `prompt` | `STRING` | Connected input |
| Required | `image_size` | `COMBO` | Dropdown |
| Required | `num_images` | `INT` | 1 to 4 |
| Required | `seed` | `INT` | Integer |
| Required | `sync_mode` | `BOOLEAN` | Boolean |
| Required | `max_retries` | `INT` | 1 to 5 |
| Optional | `image_1` | `IMAGE` | Image batch |
| Optional | `image_2` | `IMAGE` | Image batch |
| Optional | `image_3` | `IMAGE` | Image batch |
| Optional | `image_4` | `IMAGE` | Image batch |
| Optional | `image_5` | `IMAGE` | Image batch |
| Optional | `image_6` | `IMAGE` | Image batch |
| Optional | `image_7` | `IMAGE` | Image batch |
| Optional | `image_8` | `IMAGE` | Image batch |
| Optional | `image_9` | `IMAGE` | Image batch |
| Optional | `image_10` | `IMAGE` | Image batch |
| Optional | `retry_indefinitely` | `BOOLEAN` | Boolean |
| Optional | `use_custom_resolution` | `BOOLEAN` | Boolean |
| Optional | `auto_scale_to_minimum` | `BOOLEAN` | Boolean |
| Optional | `custom_width` | `INT` | 256 to 4096 |
| Optional | `custom_height` | `INT` | 256 to 4096 |
| Output 1 | `images` | `IMAGE` | Image batch |
| Output 2 | `image_urls` | `STRING` | Text |
| Output 3 | `seed` | `STRING` | Text |
| Output 4 | `status_msg` | `STRING` | Text |

<a name="node-23"></a>

### FL Fal SeedVR Upscale

Workflow ID `FL_Fal_SeedVR_Upscale` · Menu `🏵️Fill Nodes/AI`

![FL Fal SeedVR Upscale · wiring diagram](../docs-cn/art/node-023.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `api_key` | `STRING` | Text |
| Required | `image` | `IMAGE` | Image batch |
| Required | `upscale_factor` | `FLOAT` | 1.0 to 10.0 |
| Required | `seed` | `INT` | Integer |
| Output 1 | `upscaled_image` | `IMAGE` | Image batch |
| Output 2 | `image_url` | `STRING` | Text |
| Output 3 | `width` | `INT` | Integer |
| Output 4 | `height` | `INT` | Integer |

<a name="node-24"></a>

### FL Fal Sora 2

Workflow ID `FL_Fal_Sora` · Menu `🏵️Fill Nodes/AI`

![FL Fal Sora 2 · wiring diagram](../docs-cn/art/node-024.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `fal_api_key` | `STRING` | Text |
| Required | `prompt` | `STRING` | Text |
| Required | `use_pro` | `BOOLEAN` | Boolean |
| Required | `resolution` | `COMBO` | Dropdown |
| Required | `aspect_ratio` | `COMBO` | Dropdown |
| Required | `duration` | `COMBO` | Dropdown |
| Required | `openai_api_key` | `STRING` | Text |
| Required | `nth_frame` | `INT` | 1 to 4 |
| Optional | `image` | `IMAGE` | Image batch |
| Output 1 | `frames` | `IMAGE` | Image batch |
| Output 2 | `audio` | `AUDIO` | Audio |
| Output 3 | `video_url` | `STRING` | Text |
| Output 4 | `status_msg` | `STRING` | Text |

<a name="node-25"></a>

### FL Gemini Image Editor

Workflow ID `FL_GeminiImageEditor` · Menu `🏵️Fill Nodes/AI`

![FL Gemini Image Editor · wiring diagram](../docs-cn/art/node-025.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `prompt` | `STRING` | Text |
| Required | `api_key` | `STRING` | Text |
| Required | `model` | `COMBO` | Dropdown |
| Required | `aspect_ratio` | `COMBO` | Dropdown |
| Required | `image_size` | `COMBO` | Dropdown |
| Required | `always_square` | `BOOLEAN` | Boolean |
| Required | `temperature` | `FLOAT` | 0.0 to 2.0 |
| Required | `max_retries` | `INT` | 1 to 5 |
| Required | `batch_size` | `INT` | 1 to 8 |
| Optional | `seed` | `INT` | 0 to 66666666 |
| Optional | `image1` | `IMAGE` | Image batch |
| Optional | `image2` | `IMAGE` | Image batch |
| Optional | `image3` | `IMAGE` | Image batch |
| Optional | `image4` | `IMAGE` | Image batch |
| Output 1 | `image` | `IMAGE` | List |
| Output 2 | `API Respond` | `STRING` | Text |

<a name="node-26"></a>

### FL Gemini Image Gen ADV

Workflow ID `FL_GeminiImageGenADV` · Menu `🏵️Fill Nodes/AI`

![FL Gemini Image Gen ADV · wiring diagram](../docs-cn/art/node-026.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `inputcount` | `INT` | 1 to 100 |
| Required | `api_key` | `STRING` | Text |
| Required | `model` | `COMBO` | Dropdown |
| Required | `aspect_ratio` | `COMBO` | Dropdown |
| Required | `image_size` | `COMBO` | Dropdown |
| Required | `always_square` | `BOOLEAN` | Boolean |
| Required | `temperature` | `FLOAT` | 0.0 to 2.0 |
| Required | `max_retries` | `INT` | 1 to 5 |
| Required | `prompt_1` | `STRING` | Connected input |
| Optional | `image_1` | `IMAGE` | Image batch |
| Optional | `seed` | `INT` | 0 to 16777215 |
| Optional | `retry_indefinitely` | `BOOLEAN` | Boolean |
| Output 1 | `images` | `IMAGE` | List |
| Output 2 | `API_responses` | `STRING` | Text |

<a name="node-27"></a>

### FL Gemini Text API

Workflow ID `FL_GeminiTextAPI` · Menu `🏵️Fill Nodes/AI`

![FL Gemini Text API · wiring diagram](../docs-cn/art/node-027.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `prompt` | `STRING` | Text |
| Required | `api_key` | `STRING` | Text |
| Required | `model` | `COMBO` | Dropdown |
| Required | `temperature` | `FLOAT` | 0.0 to 1.0 |
| Required | `max_output_tokens` | `INT` | 64 to 65536 |
| Required | `seed` | `INT` | 0 to 16777215 |
| Optional | `system_instructions` | `STRING` | Text |
| Optional | `top_p` | `FLOAT` | 0.0 to 1.0 |
| Optional | `top_k` | `INT` | 1 to 100 |
| Optional | `thinking_level` | `COMBO` | Dropdown |
| Optional | `custom_model` | `STRING` | Text |
| Optional | `audio` | `AUDIO` | Audio |
| Optional | `image` | `IMAGE` | Image batch |
| Optional | `video` | `VIDEO` | Video |
| Output 1 | `response` | `STRING` | Text |

<a name="node-28"></a>

### FL Gemini Video Captioner

Workflow ID `FL_GeminiVideoCaptioner` · Menu `🏵️Fill Nodes/AI`

![FL Gemini Video Captioner · wiring diagram](../docs-cn/art/node-028.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `api_key` | `STRING` | Text |
| Required | `model` | `COMBO` | Dropdown |
| Required | `frames_per_second` | `FLOAT` | 0.1 to 10.0 |
| Required | `max_duration_minutes` | `FLOAT` | 0.1 to 45.0 |
| Required | `prompt` | `STRING` | Text |
| Required | `process_audio` | `COMBO` | Dropdown |
| Required | `temperature` | `FLOAT` | 0.0 to 1.0 |
| Required | `max_output_tokens` | `INT` | 50 to 65536 |
| Required | `top_p` | `FLOAT` | 0.0 to 1.0 |
| Required | `top_k` | `INT` | 1 to 100 |
| Required | `seed` | `INT` | 0 to 16777215 |
| Required | `thinking_level` | `COMBO` | Dropdown |
| Optional | `video_path` | `STRING` | Text |
| Optional | `image` | `IMAGE` | Image batch |
| Optional | `custom_model` | `STRING` | Text |
| Output 1 | `caption` | `STRING` | Text |
| Output 2 | `sampled_frame` | `IMAGE` | Image batch |

<a name="node-29"></a>

### FL Hedra API

Workflow ID `FL_Hedra_API` · Menu `🏵️Fill Nodes/AI`

![FL Hedra API · wiring diagram](../docs-cn/art/node-029.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `api_key` | `STRING` | Text |
| Required | `image` | `IMAGE` | Image batch |
| Required | `audio_file_path` | `STRING` | Text |
| Required | `text_prompt` | `STRING` | Text |
| Required | `aspect_ratio` | `COMBO` | Dropdown |
| Required | `resolution` | `COMBO` | Dropdown |
| Optional | `duration_seconds` | `FLOAT` | Float |
| Optional | `seed` | `INT` | Integer |
| Output 1 | `frames` | `IMAGE` | Image batch |
| Output 2 | `api_log` | `STRING` | Text |

<a name="node-30"></a>

### FL PixVerse API

Workflow ID `FL_PixVerseAPI` · Menu `🏵️Fill Nodes/AI`

![FL PixVerse API · wiring diagram](../docs-cn/art/node-030.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `api_key` | `STRING` | Text |
| Required | `prompt` | `STRING` | Text |
| Required | `negative_prompt` | `STRING` | Text |
| Required | `duration` | `INT` | 5 to 8 |
| Required | `quality` | `COMBO` | Dropdown |
| Required | `motion_mode` | `COMBO` | Dropdown |
| Required | `seed` | `INT` | Integer |
| Required | `batch_size` | `INT` | 1 to 5 |
| Required | `nth_frame` | `INT` | 1 to 4 |
| Required | `use_transition` | `BOOLEAN` | Boolean |
| Optional | `image` | `IMAGE` | Image batch |
| Optional | `first_frame_img` | `IMAGE` | Image batch |
| Optional | `last_frame_img` | `IMAGE` | Image batch |
| Output 1 | `frames_1` | `IMAGE` | Image batch |
| Output 2 | `frames_2` | `IMAGE` | Image batch |
| Output 3 | `frames_3` | `IMAGE` | Image batch |
| Output 4 | `frames_4` | `IMAGE` | Image batch |
| Output 5 | `frames_5` | `IMAGE` | Image batch |
| Output 6 | `video_urls` | `STRING` | Text |
| Output 7 | `status_msg` | `STRING` | Text |
| Output 8 | `credit_balance` | `STRING` | Text |

[Node index](nodes.md) · [Previous](ports-02.md) · [Next](ports-04.md)
