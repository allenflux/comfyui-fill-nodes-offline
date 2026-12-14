# Fill Nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-01.md)　·　[下一页](ports-03.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `FL_PosterLayerStack`　·　菜单 `Fill Nodes/VFX/Poster/Internal`

![FL_PosterLayerStack · 接线图](art/node-011.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `layout` | `STRING` | 文本 |
| 必填 | `plan_key` | `STRING` | 文本 |
| 必填 | `assets` | `COMFY_AUTOGROW_V3` | — |
| 输出 1 | `FL_PARALLAX_STACK` | `FL_PARALLAX_STACK` | — |

<a name="node-12"></a>

### FL Path Animator

工作流标识 `FL_PathAnimator`　·　菜单 `🎨 FL Path Animator`

![FL Path Animator · 接线图](art/node-012.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `frame_width` | `INT` | 64 ～ 4096 |
| 必填 | `frame_height` | `INT` | 64 ～ 4096 |
| 必填 | `frame_count` | `INT` | 1 ～ 500 |
| 必填 | `shape` | `COMBO` | 下拉选项 |
| 必填 | `shape_size` | `INT` | 2 ～ 500 |
| 必填 | `shape_color` | `STRING` | 文本 |
| 必填 | `bg_color` | `STRING` | 文本 |
| 可选 | `blur_radius` | `FLOAT` | 0.0 ～ 50.0 |
| 可选 | `trail_length` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `rotation_speed` | `FLOAT` | -360.0 ～ 360.0 |
| 可选 | `border_width` | `INT` | 0 ～ 20 |
| 可选 | `border_color` | `STRING` | 文本 |
| 可选 | `paths_data` | `STRING` | 文本 |
| 可选 | `image` | `IMAGE` | 图像批次 |
| 可选 | `timeout_seconds` | `INT` | 30 ～ 3600 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |
| 输出 3 | `coordinates` | `STRING` | 文本 |

<a name="node-13"></a>

### FL Fal Gemini Image Edit

工作流标识 `FL_Fal_Gemini_ImageEdit`　·　菜单 `🏵️Fill Nodes/AI`

![FL Fal Gemini Image Edit · 接线图](art/node-013.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `api_key` | `STRING` | 文本 |
| 必填 | `prompt` | `STRING` | 接线输入 |
| 必填 | `num_images` | `INT` | 1 ～ 4 |
| 必填 | `aspect_ratio` | `COMBO` | 下拉选项 |
| 必填 | `resolution` | `COMBO` | 下拉选项 |
| 必填 | `output_format` | `COMBO` | 下拉选项 |
| 必填 | `sync_mode` | `BOOLEAN` | 布尔值 |
| 必填 | `seed` | `INT` | 0 ～ 666666 |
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
| 可选 | `enable_web_search` | `BOOLEAN` | 布尔值 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |
| 输出 2 | `image_urls` | `STRING` | 文本 |
| 输出 3 | `description` | `STRING` | 文本 |
| 输出 4 | `status_msg` | `STRING` | 文本 |

<a name="node-14"></a>

### FL Fal GPT-Image-2 Edit

工作流标识 `FL_Fal_GPTImage2_Edit`　·　菜单 `🏵️Fill Nodes/AI`

![FL Fal GPT-Image-2 Edit · 接线图](art/node-014.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `api_key` | `STRING` | 文本 |
| 必填 | `image_count` | `INT` | 1 ～ 10 |
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `image_size` | `COMBO` | 下拉选项 |
| 必填 | `custom_width` | `INT` | 64 ～ 4096 |
| 必填 | `custom_height` | `INT` | 64 ～ 4096 |
| 必填 | `quality` | `COMBO` | 下拉选项 |
| 必填 | `num_images` | `INT` | 1 ～ 4 |
| 必填 | `output_format` | `COMBO` | 下拉选项 |
| 必填 | `max_retries` | `INT` | 1 ～ 5 |
| 必填 | `image_ref_1` | `IMAGE` | 图像批次 |
| 可选 | `mask` | `IMAGE` | 图像批次 |
| 可选 | `sync_mode` | `BOOLEAN` | 布尔值 |
| 可选 | `retry_indefinitely` | `BOOLEAN` | 布尔值 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |
| 输出 2 | `image_urls` | `STRING` | 文本 |
| 输出 3 | `status_msg` | `STRING` | 文本 |

<a name="node-15"></a>

### FL Fal Kling AI Avatar

工作流标识 `FL_Fal_Kling_AIAvatar`　·　菜单 `🏵️Fill Nodes/AI`

![FL Fal Kling AI Avatar · 接线图](art/node-015.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `api_key` | `STRING` | 文本 |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `audio` | `AUDIO` | 音频 |
| 必填 | `seed` | `INT` | 0 ～ 999999 |
| 必填 | `nth_frame` | `INT` | 1 ～ 4 |
| 可选 | `prompt` | `STRING` | 文本 |
| 输出 1 | `frames` | `IMAGE` | 图像批次 |
| 输出 2 | `audio` | `AUDIO` | 音频 |
| 输出 3 | `video_url` | `STRING` | 文本 |
| 输出 4 | `status_msg` | `STRING` | 文本 |

<a name="node-16"></a>

### FL Fal Kontext API

工作流标识 `FL_Fal_Kontext`　·　菜单 `🏵️Fill Nodes/AI`

![FL Fal Kontext API · 接线图](art/node-016.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `inputcount` | `INT` | 1 ～ 100 |
| 必填 | `api_key` | `STRING` | 文本 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `max_retries` | `INT` | 1 ～ 5 |
| 必填 | `prompt_1` | `STRING` | 接线输入 |
| 必填 | `guidance_scale` | `FLOAT` | 1.0 ～ 20.0 |
| 必填 | `num_images` | `INT` | 1 ～ 4 |
| 必填 | `aspect_ratio` | `COMBO` | 下拉选项 |
| 必填 | `output_format` | `COMBO` | 下拉选项 |
| 必填 | `safety_tolerance` | `COMBO` | 下拉选项 |
| 可选 | `image_1` | `IMAGE` | 图像批次 |
| 可选 | `retry_indefinitely` | `BOOLEAN` | 布尔值 |
| 可选 | `sync_mode` | `BOOLEAN` | 布尔值 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |
| 输出 2 | `image_urls` | `STRING` | 文本 |
| 输出 3 | `status_msg` | `STRING` | 文本 |

<a name="node-17"></a>

### FL Fal Pixverse API

工作流标识 `FL_Fal_Pixverse`　·　菜单 `🏵️Fill Nodes/AI`

![FL Fal Pixverse API · 接线图](art/node-017.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `api_key` | `STRING` | 文本 |
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `aspect_ratio` | `COMBO` | 下拉选项 |
| 必填 | `resolution` | `COMBO` | 下拉选项 |
| 必填 | `duration` | `COMBO` | 下拉选项 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `batch_size` | `INT` | 1 ～ 5 |
| 必填 | `nth_frame` | `INT` | 1 ～ 4 |
| 可选 | `image` | `IMAGE` | 图像批次 |
| 可选 | `negative_prompt` | `STRING` | 文本 |
| 可选 | `style` | `COMBO` | 下拉选项 |
| 可选 | `camera_movement` | `COMBO` | 下拉选项 |
| 输出 1 | `frames_1` | `IMAGE` | 图像批次 |
| 输出 2 | `frames_2` | `IMAGE` | 图像批次 |
| 输出 3 | `frames_3` | `IMAGE` | 图像批次 |
| 输出 4 | `frames_4` | `IMAGE` | 图像批次 |
| 输出 5 | `frames_5` | `IMAGE` | 图像批次 |
| 输出 6 | `video_urls` | `STRING` | 文本 |
| 输出 7 | `status_msg` | `STRING` | 文本 |

<a name="node-18"></a>

### FL Fal Pixverse LipSync

工作流标识 `FL_Fal_Pixverse_LipSync`　·　菜单 `🏵️Fill Nodes/AI`

![FL Fal Pixverse LipSync · 接线图](art/node-018.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `api_key` | `STRING` | 文本 |
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `mode` | `COMBO` | `audio_input` / `text_to_speech` |
| 必填 | `seed` | `INT` | 0 ～ 999999 |
| 必填 | `nth_frame` | `INT` | 1 ～ 4 |
| 可选 | `audio` | `AUDIO` | 音频 |
| 可选 | `text` | `STRING` | 文本 |
| 可选 | `voice_id` | `COMBO` | 下拉选项 |
| 输出 1 | `frames` | `IMAGE` | 图像批次 |
| 输出 2 | `audio` | `AUDIO` | 音频 |
| 输出 3 | `video_url` | `STRING` | 文本 |
| 输出 4 | `status_msg` | `STRING` | 文本 |

<a name="node-19"></a>

### FL Fal Pixverse Transition

工作流标识 `FL_Fal_Pixverse_Transition`　·　菜单 `🏵️Fill Nodes/AI`

![FL Fal Pixverse Transition · 接线图](art/node-019.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `api_key` | `STRING` | 文本 |
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `aspect_ratio` | `COMBO` | 下拉选项 |
| 必填 | `resolution` | `COMBO` | 下拉选项 |
| 必填 | `duration` | `COMBO` | 下拉选项 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `batch_size` | `INT` | 1 ～ 5 |
| 必填 | `nth_frame` | `INT` | 1 ～ 4 |
| 可选 | `first_image` | `IMAGE` | 图像批次 |
| 可选 | `last_image` | `IMAGE` | 图像批次 |
| 可选 | `negative_prompt` | `STRING` | 文本 |
| 可选 | `style` | `COMBO` | 下拉选项 |
| 输出 1 | `frames_1` | `IMAGE` | 图像批次 |
| 输出 2 | `frames_2` | `IMAGE` | 图像批次 |
| 输出 3 | `frames_3` | `IMAGE` | 图像批次 |
| 输出 4 | `frames_4` | `IMAGE` | 图像批次 |
| 输出 5 | `frames_5` | `IMAGE` | 图像批次 |
| 输出 6 | `video_urls` | `STRING` | 文本 |
| 输出 7 | `status_msg` | `STRING` | 文本 |

<a name="node-20"></a>

### FL Fal Seedance 2.0 Reference to Video

工作流标识 `FL_Fal_Seedance2_ReferenceToVideo`　·　菜单 `🏵️Fill Nodes/AI`

![FL Fal Seedance 2.0 Reference to Video · 接线图](art/node-020.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `reference_images` | `COMFY_AUTOGROW_V3` | — |
| 必填 | `reference_videos` | `COMFY_AUTOGROW_V3` | — |
| 必填 | `reference_audios` | `COMFY_AUTOGROW_V3` | — |
| 必填 | `resolution` | `COMBO` | 下拉选项 |
| 必填 | `duration` | `COMBO` | 下拉选项 |
| 必填 | `aspect_ratio` | `COMBO` | 下拉选项 |
| 必填 | `generate_audio` | `BOOLEAN` | 布尔值 |
| 必填 | `bitrate_mode` | `COMBO` | 下拉选项 |
| 可选 | `end_user_id` | `STRING` | 文本 |
| 可选 | `fal_api_key` | `STRING` | 文本 |
| 输出 1 | `video` | `VIDEO` | 视频 |
| 输出 2 | `video_url` | `STRING` | 文本 |
| 输出 3 | `seed` | `INT` | 整数 |
| 输出 4 | `request_id` | `STRING` | 文本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-01.md)　·　[下一页](ports-03.md)
