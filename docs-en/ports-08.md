# Fill Nodes · Node reference

[Node index](nodes.md) · [Previous](ports-07.md) · [Next](ports-09.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FL\_ZipSave](#node-71) | `FL_ZipSave` | 3 / 0 | `STRING` |
| [FL Dalle 3](#node-72) | `FL_Dalle3` | 7 / 2 | `IMAGE` · `INT` · `STRING` |
| [FL GPT Captions](#node-73) | `FL_GPT_Vision` | 9 / 3 | `STRING` |
| [FL GPT Image-1](#node-74) | `FL_GPT_Image1` | 7 / 5 | `IMAGE` · `STRING` |
| [FL GPT Image1 ADV](#node-75) | `FL_GPT_Image1_ADV` | 7 / 2 | `IMAGE` · `STRING` |
| [FL GPT Text](#node-76) | `FL_GPT_Text` | 9 / 4 | `STRING` |
| [FL Simple GPT Vision](#node-77) | `FL_SimpleGPTVision` | 7 / 1 | `STRING` |
| [FL Google Cloud Storage Uploader](#node-78) | `FL_GoogleCloudStorage` | 12 / 1 | `STRING` |
| [FL Google Drive Downloader](#node-79) | `FL_GoogleDriveDownloader` | 2 / 0 | `STRING` |
| [FL Google Drive Image Downloader](#node-80) | `FL_GoogleDriveImageDownloader` | 3 / 0 | `IMAGE` |

<a name="node-71"></a>

### FL\_ZipSave

Workflow ID `FL_ZipSave` · Menu `🏵️Fill Nodes/File Operations`

![FL_ZipSave · wiring diagram](../docs-cn/art/node-071.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `input_directory` | `STRING` | Text |
| Required | `output_directory` | `STRING` | Text |
| Required | `zip_filename` | `STRING` | Text |
| Output 1 | `zip_path` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-72"></a>

### FL Dalle 3

Workflow ID `FL_Dalle3` · Menu `🏵️Fill Nodes/GPT`

![FL Dalle 3 · wiring diagram](../docs-cn/art/node-072.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `resolution` | `COMBO` | Dropdown |
| Required | `dummy_seed` | `INT` | Integer |
| Required | `prompt` | `STRING` | Text |
| Required | `quality` | `COMBO` | Dropdown |
| Required | `style` | `COMBO` | Dropdown |
| Required | `batch_size` | `INT` | 1 to 10 |
| Required | `retry` | `INT` | 0 to 5 |
| Optional | `auto_save` | `BOOLEAN` | Boolean |
| Optional | `auto_save_dir` | `STRING` | Text |
| Output 1 | `IMAGES` | `IMAGE` | Image batch |
| Output 2 | `WIDTH` | `INT` | Integer |
| Output 3 | `HEIGHT` | `INT` | Integer |
| Output 4 | `REVISED_PROMPTS` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-73"></a>

### FL GPT Captions

Workflow ID `FL_GPT_Vision` · Menu `🏵️Fill Nodes/GPT`

![FL GPT Captions · wiring diagram](../docs-cn/art/node-073.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `COMBO` | Dropdown |
| Required | `system_prompt` | `STRING` | Text |
| Required | `request_prompt` | `STRING` | Text |
| Required | `output_directory` | `STRING` | Text |
| Required | `overwrite` | `BOOLEAN` | Boolean |
| Required | `max_tokens` | `INT` | 1 to 65536 |
| Required | `temperature` | `FLOAT` | 0.0 to 2.0 |
| Required | `detail` | `COMBO` | Dropdown |
| Required | `batch_size` | `INT` | 1 to 20 |
| Optional | `images` | `IMAGE` | Image batch |
| Optional | `input_directory` | `STRING` | Text |
| Optional | `custom_model` | `STRING` | Text |
| Output 1 | `message` | `STRING` | Text |
| Output 2 | `output_directory` | `STRING` | Text |

<a name="node-74"></a>

### FL GPT Image-1

Workflow ID `FL_GPT_Image1` · Menu `🏵️Fill Nodes/GPT`

![FL GPT Image-1 · wiring diagram](../docs-cn/art/node-074.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `prompt` | `STRING` | Text |
| Required | `api_key` | `STRING` | Text |
| Required | `batch_size` | `INT` | 1 to 4 |
| Required | `size` | `COMBO` | Dropdown |
| Required | `quality` | `COMBO` | Dropdown |
| Required | `background` | `COMBO` | Dropdown |
| Required | `output_format` | `COMBO` | Dropdown |
| Optional | `output_compression` | `INT` | 1 to 100 |
| Optional | `moderation` | `COMBO` | Dropdown |
| Optional | `seed` | `INT` | Integer |
| Optional | `image` | `IMAGE` | Image batch |
| Optional | `mask` | `IMAGE` | Image batch |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `API Response` | `STRING` | Text |

<a name="node-75"></a>

### FL GPT Image1 ADV

Workflow ID `FL_GPT_Image1_ADV` · Menu `🏵️Fill Nodes/GPT`

![FL GPT Image1 ADV · wiring diagram](../docs-cn/art/node-075.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `inputcount` | `INT` | 1 to 100 |
| Required | `api_key` | `STRING` | Text |
| Required | `size_setting` | `COMBO` | Dropdown |
| Required | `quality_setting` | `COMBO` | Dropdown |
| Required | `background_setting` | `COMBO` | Dropdown |
| Required | `output_format_setting` | `COMBO` | Dropdown |
| Required | `prompt_1` | `STRING` | Connected input |
| Optional | `image_1` | `IMAGE` | Image batch |
| Optional | `seed_setting` | `INT` | Integer |
| Output 1 | `images` | `IMAGE` | Image batch |
| Output 2 | `API_responses` | `STRING` | Text |

<a name="node-76"></a>

### FL GPT Text

Workflow ID `FL_GPT_Text` · Menu `🏵️Fill Nodes/GPT`

![FL GPT Text · wiring diagram](../docs-cn/art/node-076.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `api_key` | `STRING` | Text |
| Required | `model` | `COMBO` | Dropdown |
| Required | `system_prompt` | `STRING` | Text |
| Required | `user_prompt` | `STRING` | Text |
| Required | `max_tokens` | `INT` | 1 to 65536 |
| Required | `temperature` | `FLOAT` | 0.0 to 2.0 |
| Required | `top_p` | `FLOAT` | 0.0 to 1.0 |
| Required | `frequency_penalty` | `FLOAT` | -2.0 to 2.0 |
| Required | `presence_penalty` | `FLOAT` | -2.0 to 2.0 |
| Optional | `save_to_file` | `BOOLEAN` | Boolean |
| Optional | `output_directory` | `STRING` | Text |
| Optional | `filename` | `STRING` | Text |
| Optional | `custom_model` | `STRING` | Text |
| Output 1 | `response` | `STRING` | Text |

<a name="node-77"></a>

### FL Simple GPT Vision

Workflow ID `FL_SimpleGPTVision` · Menu `🏵️Fill Nodes/GPT`

![FL Simple GPT Vision · wiring diagram](../docs-cn/art/node-077.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `model` | `COMBO` | Dropdown |
| Required | `system_prompt` | `STRING` | Text |
| Required | `request_prompt` | `STRING` | Text |
| Required | `max_tokens` | `INT` | 1 to 65536 |
| Required | `temperature` | `FLOAT` | 0.0 to 2.0 |
| Required | `detail` | `COMBO` | Dropdown |
| Optional | `custom_model` | `STRING` | Text |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-78"></a>

### FL Google Cloud Storage Uploader

Workflow ID `FL_GoogleCloudStorage` · Menu `🏵️Fill Nodes/Google Drive`

![FL Google Cloud Storage Uploader · wiring diagram](../docs-cn/art/node-078.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `bucket_name` | `STRING` | Text |
| Required | `folder_path` | `STRING` | Text |
| Required | `file_prefix` | `STRING` | Text |
| Required | `file_format` | `COMBO` | Dropdown |
| Required | `jpg_quality` | `INT` | 1 to 100 |
| Required | `compile_video` | `BOOLEAN` | Boolean |
| Required | `video_fps` | `FLOAT` | 1.0 to 120.0 |
| Required | `video_codec` | `COMBO` | Dropdown |
| Required | `video_quality` | `INT` | 1 to 100 |
| Required | `credentials_json` | `STRING` | Text |
| Required | `make_public` | `BOOLEAN` | Boolean |
| Optional | `metadata` | `STRING` | Text |
| Output 1 | `status` | `STRING` | Text |
| Output 2 | `urls` | `STRING` | Text |
| Output 3 | `error_message` | `STRING` | Text |

<a name="node-79"></a>

### FL Google Drive Downloader

Workflow ID `FL_GoogleDriveDownloader` · Menu `🏵️Fill Nodes/Google Drive`

![FL Google Drive Downloader · wiring diagram](../docs-cn/art/node-079.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `google_drive_link` | `STRING` | Text |
| Required | `output_folder_name` | `STRING` | Text |
| Output 1 | `STRING` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-80"></a>

### FL Google Drive Image Downloader

Workflow ID `FL_GoogleDriveImageDownloader` · Menu `🏵️Fill Nodes/Google Drive`

![FL Google Drive Image Downloader · wiring diagram](../docs-cn/art/node-080.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `google_drive_link` | `STRING` | Text |
| Required | `use_cache` | `BOOLEAN` | Boolean |
| Required | `show_preview` | `BOOLEAN` | Boolean |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

This node can serve as a workflow output.

[Node index](nodes.md) · [Previous](ports-07.md) · [Next](ports-09.md)
