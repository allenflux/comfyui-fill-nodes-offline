# Fill Nodes · Node reference

[Node index](nodes.md) · [Previous](ports-06.md) · [Next](ports-08.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FL Image Caption Layout PDF](#node-61) | `FL_ImageCaptionLayoutPDF` | 9 / 0 | `STRING` · `IMAGE` · `PDF` |
| [FL Image Caption Saver](#node-62) | `FL_ImageCaptionSaver` | 4 / 0 | `STRING` |
| [FL Load CSV](#node-63) | `FL_LoadCSV` | 1 / 0 | `CSV` · `INT` |
| [FL Mirror And Append Captions](#node-64) | `FL_MirrorAndAppendCaptions` | 5 / 0 | `STRING` |
| [FL Ollama Captioner by Cosmic](#node-65) | `FL_OllamaCaptioner` | 6 / 0 | `STRING` |
| [FL Save CSV](#node-66) | `FL_SaveCSV` | 3 / 0 | Output node |
| [FL Video Caption Saver](#node-67) | `FL_VideoCaptionSaver` | 8 / 0 | `STRING` |
| [FL Word Frequency Graph](#node-68) | `FL_WordFrequencyGraph` | 8 / 0 | `IMAGE` |
| [FL Kytra Discord Webhook](#node-69) | `FL_SendToDiscordWebhook` | 6 / 1 | `STRING` |
| [FL Zip Directory](#node-70) | `FL_ZipDirectory` | 2 / 0 | `ZIP` |

<a name="node-61"></a>

### FL Image Caption Layout PDF

Workflow ID `FL_ImageCaptionLayoutPDF` · Menu `🏵️Fill Nodes/Captioning`

![FL Image Caption Layout PDF · wiring diagram](../docs-cn/art/node-061.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image_directory` | `STRING` | Text |
| Required | `images_per_row` | `INT` | 1 to 10 |
| Required | `display_size` | `INT` | 64 to 512 |
| Required | `caption_height` | `INT` | 32 to 256 |
| Required | `font_size` | `INT` | 4 to 32 |
| Required | `padding` | `INT` | 0 to 100 |
| Required | `output_directory` | `STRING` | Text |
| Required | `output_filename` | `STRING` | Text |
| Required | `orientation` | `COMBO` | Dropdown |
| Output 1 | `STRING` | `STRING` | Text |
| Output 2 | `IMAGE` | `IMAGE` | Image batch |
| Output 3 | `PDF` | `PDF` | — |

This node can serve as a workflow output.

<a name="node-62"></a>

### FL Image Caption Saver

Workflow ID `FL_ImageCaptionSaver` · Menu `🏵️Fill Nodes/Captioning`

![FL Image Caption Saver · wiring diagram](../docs-cn/art/node-062.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `folder_name` | `STRING` | Text |
| Required | `caption_text` | `STRING` | Text |
| Required | `overwrite` | `BOOLEAN` | Boolean |
| Output 1 | `STRING` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-63"></a>

### FL Load CSV

Workflow ID `FL_LoadCSV` · Menu `🏵️Fill Nodes/Captioning`

![FL Load CSV · wiring diagram](../docs-cn/art/node-063.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `csv_path` | `STRING` | Text |
| Output 1 | `csv_data` | `CSV` | — |
| Output 2 | `row_count` | `INT` | Integer |

<a name="node-64"></a>

### FL Mirror And Append Captions

Workflow ID `FL_MirrorAndAppendCaptions` · Menu `🏵️Fill Nodes/Captioning`

![FL Mirror And Append Captions · wiring diagram](../docs-cn/art/node-064.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image_directory` | `STRING` | Text |
| Required | `caption_extension` | `COMBO` | Dropdown |
| Required | `additional_text` | `STRING` | Text |
| Required | `text_position` | `COMBO` | Dropdown |
| Required | `create_mirrors` | `BOOLEAN` | Boolean |
| Output 1 | `directory` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-65"></a>

### FL Ollama Captioner by Cosmic

Workflow ID `FL_OllamaCaptioner` · Menu `🏵️Fill Nodes/Captioning`

![FL Ollama Captioner by Cosmic · wiring diagram](../docs-cn/art/node-065.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `folder_name` | `STRING` | Text |
| Required | `use_llm` | `BOOLEAN` | Boolean |
| Required | `url` | `STRING` | Text |
| Required | `model` | `STRING` | Text |
| Required | `overwrite` | `BOOLEAN` | Boolean |
| Output 1 | `STRING` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-66"></a>

### FL Save CSV

Workflow ID `FL_SaveCSV` · Menu `🏵️Fill Nodes/Captioning`

![FL Save CSV · wiring diagram](../docs-cn/art/node-066.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `csv_data` | `CSV` | — |
| Required | `output_directory` | `STRING` | Text |
| Required | `filename` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-67"></a>

### FL Video Caption Saver

Workflow ID `FL_VideoCaptionSaver` · Menu `🏵️Fill Nodes/Captioning`

![FL Video Caption Saver · wiring diagram](../docs-cn/art/node-067.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `folder_name` | `STRING` | Text |
| Required | `caption_text` | `STRING` | Text |
| Required | `video_name` | `STRING` | Text |
| Required | `fps` | `FLOAT` | 1.0 to 60.0 |
| Required | `format` | `COMBO` | `mp4` / `avi` |
| Required | `quality` | `INT` | 1 to 10 |
| Required | `overwrite` | `BOOLEAN` | Boolean |
| Output 1 | `STRING` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-68"></a>

### FL Word Frequency Graph

Workflow ID `FL_WordFrequencyGraph` · Menu `🏵️Fill Nodes/Captioning`

![FL Word Frequency Graph · wiring diagram](../docs-cn/art/node-068.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `directory_path` | `STRING` | Text |
| Required | `title_name` | `STRING` | Text |
| Required | `max_words` | `INT` | 10 to 200 |
| Required | `min_word_length` | `INT` | 1 to 10 |
| Required | `image_width` | `INT` | 800 to 4096 |
| Required | `image_height` | `INT` | 600 to 2160 |
| Required | `color_scheme` | `COMBO` | Dropdown |
| Required | `exclude_common_words` | `BOOLEAN` | Boolean |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-69"></a>

### FL Kytra Discord Webhook

Workflow ID `FL_SendToDiscordWebhook` · Menu `🏵️Fill Nodes/Discord`

![FL Kytra Discord Webhook · wiring diagram](../docs-cn/art/node-069.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `webhook_url` | `STRING` | Text |
| Required | `frame_rate` | `INT` | 1 to 60 |
| Required | `save_locally` | `BOOLEAN` | Boolean |
| Required | `bot_username` | `STRING` | Text |
| Required | `message` | `STRING` | Text |
| Optional | `user_id_to_tag` | `STRING` | Text |
| Output 1 | `STRING` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-70"></a>

### FL Zip Directory

Workflow ID `FL_ZipDirectory` · Menu `🏵️Fill Nodes/File Operations`

![FL Zip Directory · wiring diagram](../docs-cn/art/node-070.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `directory_path` | `STRING` | Text |
| Required | `zip_filename` | `STRING` | Text |
| Output 1 | `ZIP` | `ZIP` | — |

[Node index](nodes.md) · [Previous](ports-06.md) · [Next](ports-08.md)
