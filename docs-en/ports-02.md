# Fill Nodes · Node reference

[Node index](nodes.md) · [Previous](ports-01.md) · [Next](ports-03.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FL\_PosterLayerStack](#node-11) | `FL_PosterLayerStack` | 3 / 0 | `FL_PARALLAX_STACK` |
| [FL Path Animator](#node-12) | `FL_PathAnimator` | 7 / 8 | `IMAGE` · `MASK` · `STRING` |
| [FL Fal Gemini Image Edit](#node-13) | `FL_Fal_Gemini_ImageEdit` | 9 / 11 | `IMAGE` · `STRING` |
| [FL Fal GPT-Image-2 Edit](#node-14) | `FL_Fal_GPTImage2_Edit` | 11 / 3 | `IMAGE` · `STRING` |
| [FL Fal Kling AI Avatar](#node-15) | `FL_Fal_Kling_AIAvatar` | 5 / 1 | `IMAGE` · `AUDIO` · `STRING` |
| [FL Fal Kontext API](#node-16) | `FL_Fal_Kontext` | 10 / 3 | `IMAGE` · `STRING` |
| [FL Fal Pixverse API](#node-17) | `FL_Fal_Pixverse` | 8 / 4 | `IMAGE` · `STRING` |
| [FL Fal Pixverse LipSync](#node-18) | `FL_Fal_Pixverse_LipSync` | 5 / 3 | `IMAGE` · `AUDIO` · `STRING` |
| [FL Fal Pixverse Transition](#node-19) | `FL_Fal_Pixverse_Transition` | 8 / 4 | `IMAGE` · `STRING` |
| [FL Fal Seedance 2.0 Reference to Video](#node-20) | `FL_Fal_Seedance2_ReferenceToVideo` | 9 / 2 | `VIDEO` · `STRING` · `INT` |

<a name="node-11"></a>

### FL\_PosterLayerStack

Workflow ID `FL_PosterLayerStack` · Menu `Fill Nodes/VFX/Poster/Internal`

![FL_PosterLayerStack · wiring diagram](../docs-cn/art/node-011.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `layout` | `STRING` | Text |
| Required | `plan_key` | `STRING` | Text |
| Required | `assets` | `COMFY_AUTOGROW_V3` | — |
| Output 1 | `FL_PARALLAX_STACK` | `FL_PARALLAX_STACK` | — |

<a name="node-12"></a>

### FL Path Animator

Workflow ID `FL_PathAnimator` · Menu `🎨 FL Path Animator`

![FL Path Animator · wiring diagram](../docs-cn/art/node-012.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `frame_width` | `INT` | 64 to 4096 |
| Required | `frame_height` | `INT` | 64 to 4096 |
| Required | `frame_count` | `INT` | 1 to 500 |
| Required | `shape` | `COMBO` | Dropdown |
| Required | `shape_size` | `INT` | 2 to 500 |
| Required | `shape_color` | `STRING` | Text |
| Required | `bg_color` | `STRING` | Text |
| Optional | `blur_radius` | `FLOAT` | 0.0 to 50.0 |
| Optional | `trail_length` | `FLOAT` | 0.0 to 1.0 |
| Optional | `rotation_speed` | `FLOAT` | -360.0 to 360.0 |
| Optional | `border_width` | `INT` | 0 to 20 |
| Optional | `border_color` | `STRING` | Text |
| Optional | `paths_data` | `STRING` | Text |
| Optional | `image` | `IMAGE` | Image batch |
| Optional | `timeout_seconds` | `INT` | 30 to 3600 |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |
| Output 3 | `coordinates` | `STRING` | Text |

<a name="node-13"></a>

### FL Fal Gemini Image Edit

Workflow ID `FL_Fal_Gemini_ImageEdit` · Menu `🏵️Fill Nodes/AI`

![FL Fal Gemini Image Edit · wiring diagram](../docs-cn/art/node-013.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `api_key` | `STRING` | Text |
| Required | `prompt` | `STRING` | Connected input |
| Required | `num_images` | `INT` | 1 to 4 |
| Required | `aspect_ratio` | `COMBO` | Dropdown |
| Required | `resolution` | `COMBO` | Dropdown |
| Required | `output_format` | `COMBO` | Dropdown |
| Required | `sync_mode` | `BOOLEAN` | Boolean |
| Required | `seed` | `INT` | 0 to 666666 |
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
| Optional | `enable_web_search` | `BOOLEAN` | Boolean |
| Output 1 | `images` | `IMAGE` | Image batch |
| Output 2 | `image_urls` | `STRING` | Text |
| Output 3 | `description` | `STRING` | Text |
| Output 4 | `status_msg` | `STRING` | Text |

<a name="node-14"></a>

### FL Fal GPT-Image-2 Edit

Workflow ID `FL_Fal_GPTImage2_Edit` · Menu `🏵️Fill Nodes/AI`

![FL Fal GPT-Image-2 Edit · wiring diagram](../docs-cn/art/node-014.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `api_key` | `STRING` | Text |
| Required | `image_count` | `INT` | 1 to 10 |
| Required | `prompt` | `STRING` | Text |
| Required | `image_size` | `COMBO` | Dropdown |
| Required | `custom_width` | `INT` | 64 to 4096 |
| Required | `custom_height` | `INT` | 64 to 4096 |
| Required | `quality` | `COMBO` | Dropdown |
| Required | `num_images` | `INT` | 1 to 4 |
| Required | `output_format` | `COMBO` | Dropdown |
| Required | `max_retries` | `INT` | 1 to 5 |
| Required | `image_ref_1` | `IMAGE` | Image batch |
| Optional | `mask` | `IMAGE` | Image batch |
| Optional | `sync_mode` | `BOOLEAN` | Boolean |
| Optional | `retry_indefinitely` | `BOOLEAN` | Boolean |
| Output 1 | `images` | `IMAGE` | Image batch |
| Output 2 | `image_urls` | `STRING` | Text |
| Output 3 | `status_msg` | `STRING` | Text |

<a name="node-15"></a>

### FL Fal Kling AI Avatar

Workflow ID `FL_Fal_Kling_AIAvatar` · Menu `🏵️Fill Nodes/AI`

![FL Fal Kling AI Avatar · wiring diagram](../docs-cn/art/node-015.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `api_key` | `STRING` | Text |
| Required | `image` | `IMAGE` | Image batch |
| Required | `audio` | `AUDIO` | Audio |
| Required | `seed` | `INT` | 0 to 999999 |
| Required | `nth_frame` | `INT` | 1 to 4 |
| Optional | `prompt` | `STRING` | Text |
| Output 1 | `frames` | `IMAGE` | Image batch |
| Output 2 | `audio` | `AUDIO` | Audio |
| Output 3 | `video_url` | `STRING` | Text |
| Output 4 | `status_msg` | `STRING` | Text |

<a name="node-16"></a>

### FL Fal Kontext API

Workflow ID `FL_Fal_Kontext` · Menu `🏵️Fill Nodes/AI`

![FL Fal Kontext API · wiring diagram](../docs-cn/art/node-016.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `inputcount` | `INT` | 1 to 100 |
| Required | `api_key` | `STRING` | Text |
| Required | `seed` | `INT` | Integer |
| Required | `max_retries` | `INT` | 1 to 5 |
| Required | `prompt_1` | `STRING` | Connected input |
| Required | `guidance_scale` | `FLOAT` | 1.0 to 20.0 |
| Required | `num_images` | `INT` | 1 to 4 |
| Required | `aspect_ratio` | `COMBO` | Dropdown |
| Required | `output_format` | `COMBO` | Dropdown |
| Required | `safety_tolerance` | `COMBO` | Dropdown |
| Optional | `image_1` | `IMAGE` | Image batch |
| Optional | `retry_indefinitely` | `BOOLEAN` | Boolean |
| Optional | `sync_mode` | `BOOLEAN` | Boolean |
| Output 1 | `images` | `IMAGE` | Image batch |
| Output 2 | `image_urls` | `STRING` | Text |
| Output 3 | `status_msg` | `STRING` | Text |

<a name="node-17"></a>

### FL Fal Pixverse API

Workflow ID `FL_Fal_Pixverse` · Menu `🏵️Fill Nodes/AI`

![FL Fal Pixverse API · wiring diagram](../docs-cn/art/node-017.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `api_key` | `STRING` | Text |
| Required | `prompt` | `STRING` | Text |
| Required | `aspect_ratio` | `COMBO` | Dropdown |
| Required | `resolution` | `COMBO` | Dropdown |
| Required | `duration` | `COMBO` | Dropdown |
| Required | `seed` | `INT` | Integer |
| Required | `batch_size` | `INT` | 1 to 5 |
| Required | `nth_frame` | `INT` | 1 to 4 |
| Optional | `image` | `IMAGE` | Image batch |
| Optional | `negative_prompt` | `STRING` | Text |
| Optional | `style` | `COMBO` | Dropdown |
| Optional | `camera_movement` | `COMBO` | Dropdown |
| Output 1 | `frames_1` | `IMAGE` | Image batch |
| Output 2 | `frames_2` | `IMAGE` | Image batch |
| Output 3 | `frames_3` | `IMAGE` | Image batch |
| Output 4 | `frames_4` | `IMAGE` | Image batch |
| Output 5 | `frames_5` | `IMAGE` | Image batch |
| Output 6 | `video_urls` | `STRING` | Text |
| Output 7 | `status_msg` | `STRING` | Text |

<a name="node-18"></a>

### FL Fal Pixverse LipSync

Workflow ID `FL_Fal_Pixverse_LipSync` · Menu `🏵️Fill Nodes/AI`

![FL Fal Pixverse LipSync · wiring diagram](../docs-cn/art/node-018.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `api_key` | `STRING` | Text |
| Required | `frames` | `IMAGE` | Image batch |
| Required | `mode` | `COMBO` | `audio_input` / `text_to_speech` |
| Required | `seed` | `INT` | 0 to 999999 |
| Required | `nth_frame` | `INT` | 1 to 4 |
| Optional | `audio` | `AUDIO` | Audio |
| Optional | `text` | `STRING` | Text |
| Optional | `voice_id` | `COMBO` | Dropdown |
| Output 1 | `frames` | `IMAGE` | Image batch |
| Output 2 | `audio` | `AUDIO` | Audio |
| Output 3 | `video_url` | `STRING` | Text |
| Output 4 | `status_msg` | `STRING` | Text |

<a name="node-19"></a>

### FL Fal Pixverse Transition

Workflow ID `FL_Fal_Pixverse_Transition` · Menu `🏵️Fill Nodes/AI`

![FL Fal Pixverse Transition · wiring diagram](../docs-cn/art/node-019.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `api_key` | `STRING` | Text |
| Required | `prompt` | `STRING` | Text |
| Required | `aspect_ratio` | `COMBO` | Dropdown |
| Required | `resolution` | `COMBO` | Dropdown |
| Required | `duration` | `COMBO` | Dropdown |
| Required | `seed` | `INT` | Integer |
| Required | `batch_size` | `INT` | 1 to 5 |
| Required | `nth_frame` | `INT` | 1 to 4 |
| Optional | `first_image` | `IMAGE` | Image batch |
| Optional | `last_image` | `IMAGE` | Image batch |
| Optional | `negative_prompt` | `STRING` | Text |
| Optional | `style` | `COMBO` | Dropdown |
| Output 1 | `frames_1` | `IMAGE` | Image batch |
| Output 2 | `frames_2` | `IMAGE` | Image batch |
| Output 3 | `frames_3` | `IMAGE` | Image batch |
| Output 4 | `frames_4` | `IMAGE` | Image batch |
| Output 5 | `frames_5` | `IMAGE` | Image batch |
| Output 6 | `video_urls` | `STRING` | Text |
| Output 7 | `status_msg` | `STRING` | Text |

<a name="node-20"></a>

### FL Fal Seedance 2.0 Reference to Video

Workflow ID `FL_Fal_Seedance2_ReferenceToVideo` · Menu `🏵️Fill Nodes/AI`

![FL Fal Seedance 2.0 Reference to Video · wiring diagram](../docs-cn/art/node-020.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `prompt` | `STRING` | Text |
| Required | `reference_images` | `COMFY_AUTOGROW_V3` | — |
| Required | `reference_videos` | `COMFY_AUTOGROW_V3` | — |
| Required | `reference_audios` | `COMFY_AUTOGROW_V3` | — |
| Required | `resolution` | `COMBO` | Dropdown |
| Required | `duration` | `COMBO` | Dropdown |
| Required | `aspect_ratio` | `COMBO` | Dropdown |
| Required | `generate_audio` | `BOOLEAN` | Boolean |
| Required | `bitrate_mode` | `COMBO` | Dropdown |
| Optional | `end_user_id` | `STRING` | Text |
| Optional | `fal_api_key` | `STRING` | Text |
| Output 1 | `video` | `VIDEO` | Video |
| Output 2 | `video_url` | `STRING` | Text |
| Output 3 | `seed` | `INT` | Integer |
| Output 4 | `request_id` | `STRING` | Text |

[Node index](nodes.md) · [Previous](ports-01.md) · [Next](ports-03.md)
