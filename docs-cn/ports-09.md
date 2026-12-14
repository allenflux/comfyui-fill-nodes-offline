# Fill Nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-08.md)　·　[下一页](ports-10.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `FL_HF_Character`　·　菜单 `🏵️Fill Nodes/Hugging Face`

![FL HF Character · 接线图](art/node-081.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `api_key` | `STRING` | 文本 |
| 必填 | `owner` | `STRING` | 文本 |
| 必填 | `repo_name` | `STRING` | 文本 |
| 必填 | `studio_name` | `STRING` | 文本 |
| 必填 | `project_name` | `STRING` | 文本 |
| 必填 | `character_name` | `STRING` | 文本 |
| 必填 | `create_new_repo` | `COMBO` | 下拉选项 |
| 必填 | `repo_type` | `COMBO` | 下拉选项 |
| 可选 | `lora_file` | `STRING` | 文本 |
| 可选 | `dataset_zip` | `ZIP` | — |
| 可选 | `caption_layout` | `IMAGE` | 图像批次 |
| 可选 | `caption_PDF_layout` | `PDF` | — |
| 可选 | `csv_file` | `CSV` | — |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-82"></a>

### FL HF Dataset Downloader

工作流标识 `FL_HFDatasetDownloader`　·　菜单 `🏵️Fill Nodes/Hugging Face`

![FL HF Dataset Downloader · 接线图](art/node-082.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `repo_id` | `STRING` | 文本 |
| 必填 | `repo_type` | `COMBO` | 下拉选项 |
| 必填 | `local_dir` | `STRING` | 文本 |
| 必填 | `max_workers` | `INT` | 1 ～ 20 |
| 必填 | `download_trigger` | `BOOLEAN` | 布尔值 |
| 输出 1 | `download_path` | `STRING` | 文本 |

<a name="node-83"></a>

### FL HF Uploader Absolute

工作流标识 `FL_HF_UploaderAbsolute`　·　菜单 `🏵️Fill Nodes/Hugging Face`

![FL HF Uploader Absolute · 接线图](art/node-083.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `owner` | `STRING` | 文本 |
| 必填 | `repo_name` | `STRING` | 文本 |
| 必填 | `upload_path` | `STRING` | 文本 |
| 必填 | `create_new_repo` | `COMBO` | 下拉选项 |
| 必填 | `repo_type` | `COMBO` | 下拉选项 |
| 可选 | `lora_file` | `STRING` | 文本 |
| 可选 | `dataset_zip` | `ZIP` | — |
| 可选 | `caption_layout` | `IMAGE` | 图像批次 |
| 可选 | `caption_PDF_layout` | `PDF` | — |
| 可选 | `csv_file` | `CSV` | — |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-84"></a>

### FL HFHub Model Uploader

工作流标识 `FL_HFHubModelUploader`　·　菜单 `🏵️Fill Nodes/Hugging Face`

![FL HFHub Model Uploader · 接线图](art/node-084.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `api_key` | `STRING` | 文本 |
| 必填 | `owner` | `STRING` | 文本 |
| 必填 | `repo_name` | `STRING` | 文本 |
| 必填 | `readme_content` | `STRING` | 文本 |
| 必填 | `create_new_repo` | `COMBO` | 下拉选项 |
| 必填 | `image_folder_path` | `STRING` | 文本 |
| 必填 | `repo_type` | `COMBO` | 下拉选项 |
| 可选 | `image` | `IMAGE` | 图像批次 |
| 可选 | `model_card_header` | `IMAGE` | 图像批次 |
| 可选 | `zip_file` | `ZIP` | — |
| 可选 | `zip_filename` | `STRING` | 文本 |
| 可选 | `zip_folder_path` | `STRING` | 文本 |
| 可选 | `model_file_path` | `STRING` | 文本 |
| 可选 | `model_repo_path` | `STRING` | 文本 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-85"></a>

### FL Anime Line Extractor

工作流标识 `FL_AnimeLineExtractor`　·　菜单 `🏵️Fill Nodes/Image`

![FL Anime Line Extractor · 接线图](art/node-085.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `line_threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `line_width` | `INT` | 1 ～ 5 |
| 必填 | `detail_level` | `FLOAT` | 0.1 ～ 1.0 |
| 必填 | `noise_reduction` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `invert_output` | `BOOLEAN` | 布尔值 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-86"></a>

### FL Apply Mask

工作流标识 `FL_ApplyMask`　·　菜单 `🏵️Fill Nodes/Image`

![FL Apply Mask · 接线图](art/node-086.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `crop_to_mask` | `BOOLEAN` | 布尔值 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-87"></a>

### FL Black Frame Reject

工作流标识 `FL_BlackFrameReject`　·　菜单 `🏵️Fill Nodes/Image`

![FL Black Frame Reject · 接线图](art/node-087.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `threshold` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `black_level` | `FLOAT` | 0.0 ～ 0.5 |
| 可选 | `channels` | `COMBO` | 下拉选项 |
| 可选 | `invert` | `BOOLEAN` | 布尔值 |
| 可选 | `show_progress` | `BOOLEAN` | 布尔值 |
| 输出 1 | `filtered_images` | `IMAGE` | 图像批次 |
| 输出 2 | `kept_count` | `INT` | 整数 |
| 输出 3 | `rejected_count` | `INT` | 整数 |

<a name="node-88"></a>

### FL CoTracker

工作流标识 `FL_CoTracker`　·　菜单 `🏵️Fill Nodes/Image`

![FL CoTracker · 接线图](art/node-088.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `tracking_points` | `STRING` | 文本 |
| 必填 | `grid_size` | `INT` | 0 ～ 100 |
| 必填 | `max_num_of_points` | `INT` | 1 ～ 10000 |
| 可选 | `tracking_mask` | `MASK` | 遮罩 |
| 可选 | `confidence_threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `min_distance` | `INT` | 0 ～ 500 |
| 可选 | `force_offload` | `BOOLEAN` | 布尔值 |
| 可选 | `enable_backward` | `BOOLEAN` | 布尔值 |
| 输出 1 | `tracking_results` | `STRING` | 文本 |
| 输出 2 | `image_with_results` | `IMAGE` | 图像批次 |

<a name="node-89"></a>

### FL Create Shape Image On Path

工作流标识 `FL_CreateShapeImageOnPath`　·　菜单 `🏵️Fill Nodes/Image`

![FL Create Shape Image On Path · 接线图](art/node-089.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `shape` | `COMBO` | 下拉选项 |
| 必填 | `coordinates` | `STRING` | 接线输入 |
| 必填 | `frame_width` | `INT` | 16 ～ 4096 |
| 必填 | `frame_height` | `INT` | 16 ～ 4096 |
| 必填 | `shape_width` | `INT` | 2 ～ 4096 |
| 必填 | `shape_height` | `INT` | 2 ～ 4096 |
| 必填 | `shape_color` | `STRING` | 文本 |
| 必填 | `bg_color` | `STRING` | 文本 |
| 必填 | `blur_radius` | `FLOAT` | 0.0 ～ 100 |
| 必填 | `intensity` | `FLOAT` | 0.01 ～ 100.0 |
| 可选 | `size_multiplier` | `FLOAT` | 接线输入 |
| 可选 | `trailing` | `FLOAT` | 0.0 ～ 10.0 |
| 可选 | `border_width` | `INT` | 0 ～ 100 |
| 可选 | `border_color` | `STRING` | 文本 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |

<a name="node-90"></a>

### FL Image Add Noise

工作流标识 `FL_ImageAddNoise`　·　菜单 `🏵️Fill Nodes/Image`

![FL Image Add Noise · 接线图](art/node-090.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `strength` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-08.md)　·　[下一页](ports-10.md)
