# Fill Nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-06.md)　·　[下一页](ports-08.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [FL Image Caption Layout PDF](#node-61) | `FL_ImageCaptionLayoutPDF` | 9 / 0 | `STRING` · `IMAGE` · `PDF` |
| [FL Image Caption Saver](#node-62) | `FL_ImageCaptionSaver` | 4 / 0 | `STRING` |
| [FL Load CSV](#node-63) | `FL_LoadCSV` | 1 / 0 | `CSV` · `INT` |
| [FL Mirror And Append Captions](#node-64) | `FL_MirrorAndAppendCaptions` | 5 / 0 | `STRING` |
| [FL Ollama Captioner by Cosmic](#node-65) | `FL_OllamaCaptioner` | 6 / 0 | `STRING` |
| [FL Save CSV](#node-66) | `FL_SaveCSV` | 3 / 0 | 执行终点 |
| [FL Video Caption Saver](#node-67) | `FL_VideoCaptionSaver` | 8 / 0 | `STRING` |
| [FL Word Frequency Graph](#node-68) | `FL_WordFrequencyGraph` | 8 / 0 | `IMAGE` |
| [FL Kytra Discord Webhook](#node-69) | `FL_SendToDiscordWebhook` | 6 / 1 | `STRING` |
| [FL Zip Directory](#node-70) | `FL_ZipDirectory` | 2 / 0 | `ZIP` |

<a name="node-61"></a>

### FL Image Caption Layout PDF

工作流标识 `FL_ImageCaptionLayoutPDF`　·　菜单 `🏵️Fill Nodes/Captioning`

![FL Image Caption Layout PDF · 接线图](art/node-061.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image_directory` | `STRING` | 文本 |
| 必填 | `images_per_row` | `INT` | 1 ～ 10 |
| 必填 | `display_size` | `INT` | 64 ～ 512 |
| 必填 | `caption_height` | `INT` | 32 ～ 256 |
| 必填 | `font_size` | `INT` | 4 ～ 32 |
| 必填 | `padding` | `INT` | 0 ～ 100 |
| 必填 | `output_directory` | `STRING` | 文本 |
| 必填 | `output_filename` | `STRING` | 文本 |
| 必填 | `orientation` | `COMBO` | 下拉选项 |
| 输出 1 | `STRING` | `STRING` | 文本 |
| 输出 2 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 3 | `PDF` | `PDF` | — |

可作为工作流执行终点。

<a name="node-62"></a>

### FL Image Caption Saver

工作流标识 `FL_ImageCaptionSaver`　·　菜单 `🏵️Fill Nodes/Captioning`

![FL Image Caption Saver · 接线图](art/node-062.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `folder_name` | `STRING` | 文本 |
| 必填 | `caption_text` | `STRING` | 文本 |
| 必填 | `overwrite` | `BOOLEAN` | 布尔值 |
| 输出 1 | `STRING` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-63"></a>

### FL Load CSV

工作流标识 `FL_LoadCSV`　·　菜单 `🏵️Fill Nodes/Captioning`

![FL Load CSV · 接线图](art/node-063.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `csv_path` | `STRING` | 文本 |
| 输出 1 | `csv_data` | `CSV` | — |
| 输出 2 | `row_count` | `INT` | 整数 |

<a name="node-64"></a>

### FL Mirror And Append Captions

工作流标识 `FL_MirrorAndAppendCaptions`　·　菜单 `🏵️Fill Nodes/Captioning`

![FL Mirror And Append Captions · 接线图](art/node-064.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image_directory` | `STRING` | 文本 |
| 必填 | `caption_extension` | `COMBO` | 下拉选项 |
| 必填 | `additional_text` | `STRING` | 文本 |
| 必填 | `text_position` | `COMBO` | 下拉选项 |
| 必填 | `create_mirrors` | `BOOLEAN` | 布尔值 |
| 输出 1 | `directory` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-65"></a>

### FL Ollama Captioner by Cosmic

工作流标识 `FL_OllamaCaptioner`　·　菜单 `🏵️Fill Nodes/Captioning`

![FL Ollama Captioner by Cosmic · 接线图](art/node-065.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `folder_name` | `STRING` | 文本 |
| 必填 | `use_llm` | `BOOLEAN` | 布尔值 |
| 必填 | `url` | `STRING` | 文本 |
| 必填 | `model` | `STRING` | 文本 |
| 必填 | `overwrite` | `BOOLEAN` | 布尔值 |
| 输出 1 | `STRING` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-66"></a>

### FL Save CSV

工作流标识 `FL_SaveCSV`　·　菜单 `🏵️Fill Nodes/Captioning`

![FL Save CSV · 接线图](art/node-066.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `csv_data` | `CSV` | — |
| 必填 | `output_directory` | `STRING` | 文本 |
| 必填 | `filename` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-67"></a>

### FL Video Caption Saver

工作流标识 `FL_VideoCaptionSaver`　·　菜单 `🏵️Fill Nodes/Captioning`

![FL Video Caption Saver · 接线图](art/node-067.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `folder_name` | `STRING` | 文本 |
| 必填 | `caption_text` | `STRING` | 文本 |
| 必填 | `video_name` | `STRING` | 文本 |
| 必填 | `fps` | `FLOAT` | 1.0 ～ 60.0 |
| 必填 | `format` | `COMBO` | `mp4` / `avi` |
| 必填 | `quality` | `INT` | 1 ～ 10 |
| 必填 | `overwrite` | `BOOLEAN` | 布尔值 |
| 输出 1 | `STRING` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-68"></a>

### FL Word Frequency Graph

工作流标识 `FL_WordFrequencyGraph`　·　菜单 `🏵️Fill Nodes/Captioning`

![FL Word Frequency Graph · 接线图](art/node-068.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `directory_path` | `STRING` | 文本 |
| 必填 | `title_name` | `STRING` | 文本 |
| 必填 | `max_words` | `INT` | 10 ～ 200 |
| 必填 | `min_word_length` | `INT` | 1 ～ 10 |
| 必填 | `image_width` | `INT` | 800 ～ 4096 |
| 必填 | `image_height` | `INT` | 600 ～ 2160 |
| 必填 | `color_scheme` | `COMBO` | 下拉选项 |
| 必填 | `exclude_common_words` | `BOOLEAN` | 布尔值 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-69"></a>

### FL Kytra Discord Webhook

工作流标识 `FL_SendToDiscordWebhook`　·　菜单 `🏵️Fill Nodes/Discord`

![FL Kytra Discord Webhook · 接线图](art/node-069.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `webhook_url` | `STRING` | 文本 |
| 必填 | `frame_rate` | `INT` | 1 ～ 60 |
| 必填 | `save_locally` | `BOOLEAN` | 布尔值 |
| 必填 | `bot_username` | `STRING` | 文本 |
| 必填 | `message` | `STRING` | 文本 |
| 可选 | `user_id_to_tag` | `STRING` | 文本 |
| 输出 1 | `STRING` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-70"></a>

### FL Zip Directory

工作流标识 `FL_ZipDirectory`　·　菜单 `🏵️Fill Nodes/File Operations`

![FL Zip Directory · 接线图](art/node-070.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `directory_path` | `STRING` | 文本 |
| 必填 | `zip_filename` | `STRING` | 文本 |
| 输出 1 | `ZIP` | `ZIP` | — |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-06.md)　·　[下一页](ports-08.md)
