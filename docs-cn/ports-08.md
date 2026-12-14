# ComfyUI\_Fill-Nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-07.md)　·　[下一页](ports-09.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `FL_ZipSave`　·　菜单 `🏵️Fill Nodes/File Operations`

```mermaid
flowchart LR
    N["FL_ZipSave"]
    A["input_directory · STRING<br/>output_directory · STRING<br/>zip_filename · STRING"] -->|必填| N
    N -->|输出| Z["zip_path · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `input_directory` | `STRING` | 文本 |
| 必填 | `output_directory` | `STRING` | 文本 |
| 必填 | `zip_filename` | `STRING` | 文本 |
| 输出 1 | `zip_path` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-72"></a>

### FL Dalle 3

工作流标识 `FL_Dalle3`　·　菜单 `🏵️Fill Nodes/GPT`

```mermaid
flowchart LR
    N["FL Dalle 3"]
    A["resolution · COMBO<br/>dummy_seed · INT<br/>prompt · STRING<br/>quality · COMBO<br/>另有 3 项"] -->|必填| N
    B["auto_save · BOOLEAN<br/>auto_save_dir · STRING"] -->|可选| N
    N -->|输出| Z["IMAGES · IMAGE<br/>WIDTH · INT<br/>HEIGHT · INT<br/>REVISED_PROMPTS · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `resolution` | `COMBO` | 下拉选项 |
| 必填 | `dummy_seed` | `INT` | 整数 |
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `quality` | `COMBO` | 下拉选项 |
| 必填 | `style` | `COMBO` | 下拉选项 |
| 必填 | `batch_size` | `INT` | 1 ～ 10 |
| 必填 | `retry` | `INT` | 0 ～ 5 |
| 可选 | `auto_save` | `BOOLEAN` | 布尔值 |
| 可选 | `auto_save_dir` | `STRING` | 文本 |
| 输出 1 | `IMAGES` | `IMAGE` | 图像批次 |
| 输出 2 | `WIDTH` | `INT` | 整数 |
| 输出 3 | `HEIGHT` | `INT` | 整数 |
| 输出 4 | `REVISED_PROMPTS` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-73"></a>

### FL GPT Captions

工作流标识 `FL_GPT_Vision`　·　菜单 `🏵️Fill Nodes/GPT`

```mermaid
flowchart LR
    N["FL GPT Captions"]
    A["model · COMBO<br/>system_prompt · STRING<br/>request_prompt · STRING<br/>output_directory · STRING<br/>另有 5 项"] -->|必填| N
    B["images · IMAGE<br/>input_directory · STRING<br/>custom_model · STRING"] -->|可选| N
    N -->|输出| Z["message · STRING<br/>output_directory · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `COMBO` | 下拉选项 |
| 必填 | `system_prompt` | `STRING` | 文本 |
| 必填 | `request_prompt` | `STRING` | 文本 |
| 必填 | `output_directory` | `STRING` | 文本 |
| 必填 | `overwrite` | `BOOLEAN` | 布尔值 |
| 必填 | `max_tokens` | `INT` | 1 ～ 65536 |
| 必填 | `temperature` | `FLOAT` | 0.0 ～ 2.0 |
| 必填 | `detail` | `COMBO` | 下拉选项 |
| 必填 | `batch_size` | `INT` | 1 ～ 20 |
| 可选 | `images` | `IMAGE` | 图像批次 |
| 可选 | `input_directory` | `STRING` | 文本 |
| 可选 | `custom_model` | `STRING` | 文本 |
| 输出 1 | `message` | `STRING` | 文本 |
| 输出 2 | `output_directory` | `STRING` | 文本 |

<a name="node-74"></a>

### FL GPT Image-1

工作流标识 `FL_GPT_Image1`　·　菜单 `🏵️Fill Nodes/GPT`

```mermaid
flowchart LR
    N["FL GPT Image-1"]
    A["prompt · STRING<br/>api_key · STRING<br/>batch_size · INT<br/>size · COMBO<br/>另有 3 项"] -->|必填| N
    B["output_compression · INT<br/>moderation · COMBO<br/>seed · INT<br/>image · IMAGE<br/>另有 1 项"] -->|可选| N
    N -->|输出| Z["image · IMAGE<br/>API Response · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `api_key` | `STRING` | 文本 |
| 必填 | `batch_size` | `INT` | 1 ～ 4 |
| 必填 | `size` | `COMBO` | 下拉选项 |
| 必填 | `quality` | `COMBO` | 下拉选项 |
| 必填 | `background` | `COMBO` | 下拉选项 |
| 必填 | `output_format` | `COMBO` | 下拉选项 |
| 可选 | `output_compression` | `INT` | 1 ～ 100 |
| 可选 | `moderation` | `COMBO` | 下拉选项 |
| 可选 | `seed` | `INT` | 整数 |
| 可选 | `image` | `IMAGE` | 图像批次 |
| 可选 | `mask` | `IMAGE` | 图像批次 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `API Response` | `STRING` | 文本 |

<a name="node-75"></a>

### FL GPT Image1 ADV

工作流标识 `FL_GPT_Image1_ADV`　·　菜单 `🏵️Fill Nodes/GPT`

```mermaid
flowchart LR
    N["FL GPT Image1 ADV"]
    A["inputcount · INT<br/>api_key · STRING<br/>size_setting · COMBO<br/>quality_setting · COMBO<br/>另有 3 项"] -->|必填| N
    B["image_1 · IMAGE<br/>seed_setting · INT"] -->|可选| N
    N -->|输出| Z["images · IMAGE<br/>API_responses · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `inputcount` | `INT` | 1 ～ 100 |
| 必填 | `api_key` | `STRING` | 文本 |
| 必填 | `size_setting` | `COMBO` | 下拉选项 |
| 必填 | `quality_setting` | `COMBO` | 下拉选项 |
| 必填 | `background_setting` | `COMBO` | 下拉选项 |
| 必填 | `output_format_setting` | `COMBO` | 下拉选项 |
| 必填 | `prompt_1` | `STRING` | 接线输入 |
| 可选 | `image_1` | `IMAGE` | 图像批次 |
| 可选 | `seed_setting` | `INT` | 整数 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |
| 输出 2 | `API_responses` | `STRING` | 文本 |

<a name="node-76"></a>

### FL GPT Text

工作流标识 `FL_GPT_Text`　·　菜单 `🏵️Fill Nodes/GPT`

```mermaid
flowchart LR
    N["FL GPT Text"]
    A["api_key · STRING<br/>model · COMBO<br/>system_prompt · STRING<br/>user_prompt · STRING<br/>另有 5 项"] -->|必填| N
    B["save_to_file · BOOLEAN<br/>output_directory · STRING<br/>filename · STRING<br/>custom_model · STRING"] -->|可选| N
    N -->|输出| Z["response · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `api_key` | `STRING` | 文本 |
| 必填 | `model` | `COMBO` | 下拉选项 |
| 必填 | `system_prompt` | `STRING` | 文本 |
| 必填 | `user_prompt` | `STRING` | 文本 |
| 必填 | `max_tokens` | `INT` | 1 ～ 65536 |
| 必填 | `temperature` | `FLOAT` | 0.0 ～ 2.0 |
| 必填 | `top_p` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `frequency_penalty` | `FLOAT` | -2.0 ～ 2.0 |
| 必填 | `presence_penalty` | `FLOAT` | -2.0 ～ 2.0 |
| 可选 | `save_to_file` | `BOOLEAN` | 布尔值 |
| 可选 | `output_directory` | `STRING` | 文本 |
| 可选 | `filename` | `STRING` | 文本 |
| 可选 | `custom_model` | `STRING` | 文本 |
| 输出 1 | `response` | `STRING` | 文本 |

<a name="node-77"></a>

### FL Simple GPT Vision

工作流标识 `FL_SimpleGPTVision`　·　菜单 `🏵️Fill Nodes/GPT`

```mermaid
flowchart LR
    N["FL Simple GPT Vision"]
    A["image · IMAGE<br/>model · COMBO<br/>system_prompt · STRING<br/>request_prompt · STRING<br/>另有 3 项"] -->|必填| N
    B["custom_model · STRING"] -->|可选| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `model` | `COMBO` | 下拉选项 |
| 必填 | `system_prompt` | `STRING` | 文本 |
| 必填 | `request_prompt` | `STRING` | 文本 |
| 必填 | `max_tokens` | `INT` | 1 ～ 65536 |
| 必填 | `temperature` | `FLOAT` | 0.0 ～ 2.0 |
| 必填 | `detail` | `COMBO` | 下拉选项 |
| 可选 | `custom_model` | `STRING` | 文本 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-78"></a>

### FL Google Cloud Storage Uploader

工作流标识 `FL_GoogleCloudStorage`　·　菜单 `🏵️Fill Nodes/Google Drive`

```mermaid
flowchart LR
    N["FL Google Cloud Storage Uploader"]
    A["images · IMAGE<br/>bucket_name · STRING<br/>folder_path · STRING<br/>file_prefix · STRING<br/>另有 8 项"] -->|必填| N
    B["metadata · STRING"] -->|可选| N
    N -->|输出| Z["status · STRING<br/>urls · STRING<br/>error_message · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `bucket_name` | `STRING` | 文本 |
| 必填 | `folder_path` | `STRING` | 文本 |
| 必填 | `file_prefix` | `STRING` | 文本 |
| 必填 | `file_format` | `COMBO` | 下拉选项 |
| 必填 | `jpg_quality` | `INT` | 1 ～ 100 |
| 必填 | `compile_video` | `BOOLEAN` | 布尔值 |
| 必填 | `video_fps` | `FLOAT` | 1.0 ～ 120.0 |
| 必填 | `video_codec` | `COMBO` | 下拉选项 |
| 必填 | `video_quality` | `INT` | 1 ～ 100 |
| 必填 | `credentials_json` | `STRING` | 文本 |
| 必填 | `make_public` | `BOOLEAN` | 布尔值 |
| 可选 | `metadata` | `STRING` | 文本 |
| 输出 1 | `status` | `STRING` | 文本 |
| 输出 2 | `urls` | `STRING` | 文本 |
| 输出 3 | `error_message` | `STRING` | 文本 |

<a name="node-79"></a>

### FL Google Drive Downloader

工作流标识 `FL_GoogleDriveDownloader`　·　菜单 `🏵️Fill Nodes/Google Drive`

```mermaid
flowchart LR
    N["FL Google Drive Downloader"]
    A["google_drive_link · STRING<br/>output_folder_name · STRING"] -->|必填| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `google_drive_link` | `STRING` | 文本 |
| 必填 | `output_folder_name` | `STRING` | 文本 |
| 输出 1 | `STRING` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-80"></a>

### FL Google Drive Image Downloader

工作流标识 `FL_GoogleDriveImageDownloader`　·　菜单 `🏵️Fill Nodes/Google Drive`

```mermaid
flowchart LR
    N["FL Google Drive Image Downloader"]
    A["google_drive_link · STRING<br/>use_cache · BOOLEAN<br/>show_preview · BOOLEAN"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `google_drive_link` | `STRING` | 文本 |
| 必填 | `use_cache` | `BOOLEAN` | 布尔值 |
| 必填 | `show_preview` | `BOOLEAN` | 布尔值 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

可作为工作流执行终点。

[返回节点索引](../README.md#catalog)　·　[上一页](ports-07.md)　·　[下一页](ports-09.md)
