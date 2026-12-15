# Fill Nodes · Node reference

[Node index](nodes.md) · [Previous](ports-08.md) · [Next](ports-10.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FL HF Character](#node-81) | `FL_HF_Character` | 8 / 5 | `STRING` |
| [FL HF Dataset Downloader](#node-82) | `FL_HFDatasetDownloader` | 5 / 0 | `STRING` |
| [FL HF Uploader Absolute](#node-83) | `FL_HF_UploaderAbsolute` | 5 / 5 | `STRING` |
| [FL HFHub Model Uploader](#node-84) | `FL_HFHubModelUploader` | 7 / 7 | `STRING` |
| [FL Anime Line Extractor](#node-85) | `FL_AnimeLineExtractor` | 6 / 0 | `IMAGE` |
| [FL Apply Mask](#node-86) | `FL_ApplyMask` | 3 / 0 | `IMAGE` |
| [FL Black Frame Reject](#node-87) | `FL_BlackFrameReject` | 3 / 3 | `IMAGE` · `INT` |
| [FL CoTracker](#node-88) | `FL_CoTracker` | 4 / 5 | `STRING` · `IMAGE` |
| [FL Create Shape Image On Path](#node-89) | `FL_CreateShapeImageOnPath` | 10 / 4 | `IMAGE` · `MASK` |
| [FL Image Add Noise](#node-90) | `FL_ImageAddNoise` | 3 / 0 | `IMAGE` |

<a name="node-81"></a>

### FL HF Character

Workflow ID `FL_HF_Character` · Menu `🏵️Fill Nodes/Hugging Face`

![FL HF Character · wiring diagram](../docs-cn/art/node-081.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `api_key` | `STRING` | Text |
| Required | `owner` | `STRING` | Text |
| Required | `repo_name` | `STRING` | Text |
| Required | `studio_name` | `STRING` | Text |
| Required | `project_name` | `STRING` | Text |
| Required | `character_name` | `STRING` | Text |
| Required | `create_new_repo` | `COMBO` | Dropdown |
| Required | `repo_type` | `COMBO` | Dropdown |
| Optional | `lora_file` | `STRING` | Text |
| Optional | `dataset_zip` | `ZIP` | — |
| Optional | `caption_layout` | `IMAGE` | Image batch |
| Optional | `caption_PDF_layout` | `PDF` | — |
| Optional | `csv_file` | `CSV` | — |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-82"></a>

### FL HF Dataset Downloader

Workflow ID `FL_HFDatasetDownloader` · Menu `🏵️Fill Nodes/Hugging Face`

![FL HF Dataset Downloader · wiring diagram](../docs-cn/art/node-082.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `repo_id` | `STRING` | Text |
| Required | `repo_type` | `COMBO` | Dropdown |
| Required | `local_dir` | `STRING` | Text |
| Required | `max_workers` | `INT` | 1 to 20 |
| Required | `download_trigger` | `BOOLEAN` | Boolean |
| Output 1 | `download_path` | `STRING` | Text |

<a name="node-83"></a>

### FL HF Uploader Absolute

Workflow ID `FL_HF_UploaderAbsolute` · Menu `🏵️Fill Nodes/Hugging Face`

![FL HF Uploader Absolute · wiring diagram](../docs-cn/art/node-083.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `owner` | `STRING` | Text |
| Required | `repo_name` | `STRING` | Text |
| Required | `upload_path` | `STRING` | Text |
| Required | `create_new_repo` | `COMBO` | Dropdown |
| Required | `repo_type` | `COMBO` | Dropdown |
| Optional | `lora_file` | `STRING` | Text |
| Optional | `dataset_zip` | `ZIP` | — |
| Optional | `caption_layout` | `IMAGE` | Image batch |
| Optional | `caption_PDF_layout` | `PDF` | — |
| Optional | `csv_file` | `CSV` | — |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-84"></a>

### FL HFHub Model Uploader

Workflow ID `FL_HFHubModelUploader` · Menu `🏵️Fill Nodes/Hugging Face`

![FL HFHub Model Uploader · wiring diagram](../docs-cn/art/node-084.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `api_key` | `STRING` | Text |
| Required | `owner` | `STRING` | Text |
| Required | `repo_name` | `STRING` | Text |
| Required | `readme_content` | `STRING` | Text |
| Required | `create_new_repo` | `COMBO` | Dropdown |
| Required | `image_folder_path` | `STRING` | Text |
| Required | `repo_type` | `COMBO` | Dropdown |
| Optional | `image` | `IMAGE` | Image batch |
| Optional | `model_card_header` | `IMAGE` | Image batch |
| Optional | `zip_file` | `ZIP` | — |
| Optional | `zip_filename` | `STRING` | Text |
| Optional | `zip_folder_path` | `STRING` | Text |
| Optional | `model_file_path` | `STRING` | Text |
| Optional | `model_repo_path` | `STRING` | Text |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-85"></a>

### FL Anime Line Extractor

Workflow ID `FL_AnimeLineExtractor` · Menu `🏵️Fill Nodes/Image`

![FL Anime Line Extractor · wiring diagram](../docs-cn/art/node-085.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `line_threshold` | `FLOAT` | 0.0 to 1.0 |
| Required | `line_width` | `INT` | 1 to 5 |
| Required | `detail_level` | `FLOAT` | 0.1 to 1.0 |
| Required | `noise_reduction` | `FLOAT` | 0.0 to 1.0 |
| Required | `invert_output` | `BOOLEAN` | Boolean |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-86"></a>

### FL Apply Mask

Workflow ID `FL_ApplyMask` · Menu `🏵️Fill Nodes/Image`

![FL Apply Mask · wiring diagram](../docs-cn/art/node-086.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `mask` | `MASK` | Mask |
| Required | `crop_to_mask` | `BOOLEAN` | Boolean |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-87"></a>

### FL Black Frame Reject

Workflow ID `FL_BlackFrameReject` · Menu `🏵️Fill Nodes/Image`

![FL Black Frame Reject · wiring diagram](../docs-cn/art/node-087.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `threshold` | `FLOAT` | 0.0 to 100.0 |
| Required | `black_level` | `FLOAT` | 0.0 to 0.5 |
| Optional | `channels` | `COMBO` | Dropdown |
| Optional | `invert` | `BOOLEAN` | Boolean |
| Optional | `show_progress` | `BOOLEAN` | Boolean |
| Output 1 | `filtered_images` | `IMAGE` | Image batch |
| Output 2 | `kept_count` | `INT` | Integer |
| Output 3 | `rejected_count` | `INT` | Integer |

<a name="node-88"></a>

### FL CoTracker

Workflow ID `FL_CoTracker` · Menu `🏵️Fill Nodes/Image`

![FL CoTracker · wiring diagram](../docs-cn/art/node-088.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `tracking_points` | `STRING` | Text |
| Required | `grid_size` | `INT` | 0 to 100 |
| Required | `max_num_of_points` | `INT` | 1 to 10000 |
| Optional | `tracking_mask` | `MASK` | Mask |
| Optional | `confidence_threshold` | `FLOAT` | 0.0 to 1.0 |
| Optional | `min_distance` | `INT` | 0 to 500 |
| Optional | `force_offload` | `BOOLEAN` | Boolean |
| Optional | `enable_backward` | `BOOLEAN` | Boolean |
| Output 1 | `tracking_results` | `STRING` | Text |
| Output 2 | `image_with_results` | `IMAGE` | Image batch |

<a name="node-89"></a>

### FL Create Shape Image On Path

Workflow ID `FL_CreateShapeImageOnPath` · Menu `🏵️Fill Nodes/Image`

![FL Create Shape Image On Path · wiring diagram](../docs-cn/art/node-089.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `shape` | `COMBO` | Dropdown |
| Required | `coordinates` | `STRING` | Connected input |
| Required | `frame_width` | `INT` | 16 to 4096 |
| Required | `frame_height` | `INT` | 16 to 4096 |
| Required | `shape_width` | `INT` | 2 to 4096 |
| Required | `shape_height` | `INT` | 2 to 4096 |
| Required | `shape_color` | `STRING` | Text |
| Required | `bg_color` | `STRING` | Text |
| Required | `blur_radius` | `FLOAT` | 0.0 to 100 |
| Required | `intensity` | `FLOAT` | 0.01 to 100.0 |
| Optional | `size_multiplier` | `FLOAT` | Connected input |
| Optional | `trailing` | `FLOAT` | 0.0 to 10.0 |
| Optional | `border_width` | `INT` | 0 to 100 |
| Optional | `border_color` | `STRING` | Text |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |

<a name="node-90"></a>

### FL Image Add Noise

Workflow ID `FL_ImageAddNoise` · Menu `🏵️Fill Nodes/Image`

![FL Image Add Noise · wiring diagram](../docs-cn/art/node-090.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `seed` | `INT` | Integer |
| Required | `strength` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

[Node index](nodes.md) · [Previous](ports-08.md) · [Next](ports-10.md)
