# ComfyUI\_Fill-Nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-05.md)　·　[下一页](ports-07.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [FL Audio Reactive Scale](#node-51) | `FL_Audio_Reactive_Scale` | 2 / 5 | `IMAGE` |
| [FL Audio Reactive Speed](#node-52) | `FL_Audio_Reactive_Speed` | 2 / 5 | `IMAGE` |
| [FL Audio Segment Extractor](#node-53) | `FL_Audio_Segment_Extractor` | 4 / 2 | `AUDIO` · `INT` |
| [FL Audio Separation](#node-54) | `FL_Audio_Separation` | 1 / 3 | `AUDIO` |
| [FL Audio Shot Iterator](#node-55) | `FL_Audio_Shot_Iterator` | 2 / 0 | `INT` · `FLOAT` · `BOOLEAN` |
| [FL Prompt Reference Library](#node-56) | `FL_Prompt_Reference_Library` | 1 / 0 | `FL_PROMPT_REFERENCES` |
| [FL Caption Saver V2](#node-57) | `FL_CaptionSaver_V2` | 5 / 5 | `STRING` |
| [FL Caption To CSV](#node-58) | `FL_CaptionToCSV` | 1 / 0 | `CSV` |
| [FL CSV Extractor](#node-59) | `FL_CSVExtractor` | 3 / 1 | `STRING` · `INT` |
| [FL Image Caption Layout](#node-60) | `FL_ImageCaptionLayout` | 6 / 0 | `IMAGE` |

<a name="node-51"></a>

### FL Audio Reactive Scale

工作流标识 `FL_Audio_Reactive_Scale`　·　菜单 `🏵️Fill Nodes/Audio`

```mermaid
flowchart LR
    N["FL Audio Reactive Scale"]
    A["frames · IMAGE<br/>envelope · FL_AUDIO_ENVELOPE"] -->|必填| N
    B["mask · IMAGE<br/>base_scale · FLOAT<br/>scale_intensity · FLOAT<br/>interpolation · COMBO<br/>另有 1 项"] -->|可选| N
    N -->|输出| Z["frames · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `envelope` | `FL_AUDIO_ENVELOPE` | — |
| 可选 | `mask` | `IMAGE` | 图像批次 |
| 可选 | `base_scale` | `FLOAT` | 0.1 ～ 5.0 |
| 可选 | `scale_intensity` | `FLOAT` | 0.0 ～ 2.0 |
| 可选 | `interpolation` | `COMBO` | `bilinear` / `bicubic` / `nearest` |
| 可选 | `maintain_aspect` | `BOOLEAN` | 布尔值 |
| 输出 1 | `frames` | `IMAGE` | 图像批次 |

<a name="node-52"></a>

### FL Audio Reactive Speed

工作流标识 `FL_Audio_Reactive_Speed`　·　菜单 `🏵️Fill Nodes/Audio`

```mermaid
flowchart LR
    N["FL Audio Reactive Speed"]
    A["frames · IMAGE<br/>envelope · FL_AUDIO_ENVELOPE"] -->|必填| N
    B["mask · IMAGE<br/>base_speed · FLOAT<br/>speed_intensity · FLOAT<br/>interpolation · COMBO<br/>另有 1 项"] -->|可选| N
    N -->|输出| Z["frames · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `envelope` | `FL_AUDIO_ENVELOPE` | — |
| 可选 | `mask` | `IMAGE` | 图像批次 |
| 可选 | `base_speed` | `FLOAT` | 0.0 ～ 3.0 |
| 可选 | `speed_intensity` | `FLOAT` | -3.0 ～ 3.0 |
| 可选 | `interpolation` | `COMBO` | `bilinear` / `bicubic` / `nearest` |
| 可选 | `invert` | `BOOLEAN` | 布尔值 |
| 输出 1 | `frames` | `IMAGE` | 图像批次 |

<a name="node-53"></a>

### FL Audio Segment Extractor

工作流标识 `FL_Audio_Segment_Extractor`　·　菜单 `🏵️Fill Nodes/Audio`

```mermaid
flowchart LR
    N["FL Audio Segment Extractor"]
    A["audio · AUDIO<br/>beat_positions · STRING<br/>start_beat · INT<br/>beat_count · INT"] -->|必填| N
    B["fps · INT<br/>start_frame · INT"] -->|可选| N
    N -->|输出| Z["audio_segment · AUDIO<br/>frame_count · INT<br/>end_frame · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio` | `AUDIO` | 音频 |
| 必填 | `beat_positions` | `STRING` | 文本 |
| 必填 | `start_beat` | `INT` | 0 ～ 10000 |
| 必填 | `beat_count` | `INT` | 1 ～ 32 |
| 可选 | `fps` | `INT` | 1 ～ 120 |
| 可选 | `start_frame` | `INT` | 0 ～ 1000000 |
| 输出 1 | `audio_segment` | `AUDIO` | 音频 |
| 输出 2 | `frame_count` | `INT` | 整数 |
| 输出 3 | `end_frame` | `INT` | 整数 |

<a name="node-54"></a>

### FL Audio Separation

工作流标识 `FL_Audio_Separation`　·　菜单 `🏵️Fill Nodes/Audio`

```mermaid
flowchart LR
    N["FL Audio Separation"]
    A["audio · AUDIO"] -->|必填| N
    B["chunk_length · FLOAT<br/>chunk_overlap · FLOAT<br/>chunk_fade_shape · COMBO"] -->|可选| N
    N -->|输出| Z["bass · AUDIO<br/>drums · AUDIO<br/>other · AUDIO<br/>vocals · AUDIO"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio` | `AUDIO` | 音频 |
| 可选 | `chunk_length` | `FLOAT` | 1.0 ～ 60.0 |
| 可选 | `chunk_overlap` | `FLOAT` | 0.0 ～ 5.0 |
| 可选 | `chunk_fade_shape` | `COMBO` | 下拉选项 |
| 输出 1 | `bass` | `AUDIO` | 音频 |
| 输出 2 | `drums` | `AUDIO` | 音频 |
| 输出 3 | `other` | `AUDIO` | 音频 |
| 输出 4 | `vocals` | `AUDIO` | 音频 |

<a name="node-55"></a>

### FL Audio Shot Iterator

工作流标识 `FL_Audio_Shot_Iterator`　·　菜单 `🏵️Fill Nodes/Audio`

```mermaid
flowchart LR
    N["FL Audio Shot Iterator"]
    A["sequence_json · STRING<br/>shot_index · INT"] -->|必填| N
    N -->|输出| Z["frame_count · INT<br/>start_frame · INT<br/>end_frame · INT<br/>start_beat · INT<br/>另有 5 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sequence_json` | `STRING` | 文本 |
| 必填 | `shot_index` | `INT` | 0 ～ 10000 |
| 输出 1 | `frame_count` | `INT` | 整数 |
| 输出 2 | `start_frame` | `INT` | 整数 |
| 输出 3 | `end_frame` | `INT` | 整数 |
| 输出 4 | `start_beat` | `INT` | 整数 |
| 输出 5 | `beat_count` | `INT` | 整数 |
| 输出 6 | `start_time` | `FLOAT` | 浮点数 |
| 输出 7 | `duration` | `FLOAT` | 浮点数 |
| 输出 8 | `is_last_shot` | `BOOLEAN` | 布尔值 |
| 输出 9 | `total_frames` | `INT` | 整数 |

<a name="node-56"></a>

### FL Prompt Reference Library

工作流标识 `FL_Prompt_Reference_Library`　·　菜单 `🏵️Fill Nodes/Audio`

```mermaid
flowchart LR
    N["FL Prompt Reference Library"]
    A["prompt_schedule · FL_PROMPT_SCHEDULE"] -->|必填| N
    N -->|输出| Z["reference_library · FL_PROMPT_REFERENCES"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `prompt_schedule` | `FL_PROMPT_SCHEDULE` | — |
| 输出 1 | `reference_library` | `FL_PROMPT_REFERENCES` | — |

<a name="node-57"></a>

### FL Caption Saver V2

工作流标识 `FL_CaptionSaver_V2`　·　菜单 `🏵️Fill Nodes/Captioning`

```mermaid
flowchart LR
    N["FL Caption Saver V2"]
    A["input_type · COMBO<br/>caption_input_type · COMBO<br/>folder_name · STRING<br/>overwrite · BOOLEAN<br/>另有 1 项"] -->|必填| N
    B["images · IMAGE<br/>mask_image · IMAGE<br/>input_directory · STRING<br/>single_caption · STRING<br/>另有 1 项"] -->|可选| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `input_type` | `COMBO` | 下拉选项 |
| 必填 | `caption_input_type` | `COMBO` | 下拉选项 |
| 必填 | `folder_name` | `STRING` | 文本 |
| 必填 | `overwrite` | `BOOLEAN` | 布尔值 |
| 必填 | `downsize_factor` | `COMBO` | 下拉选项 |
| 可选 | `images` | `IMAGE` | 图像批次 |
| 可选 | `mask_image` | `IMAGE` | 图像批次 |
| 可选 | `input_directory` | `STRING` | 文本 |
| 可选 | `single_caption` | `STRING` | 文本 |
| 可选 | `multiple_captions` | `STRING` | 文本 |
| 输出 1 | `STRING` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-58"></a>

### FL Caption To CSV

工作流标识 `FL_CaptionToCSV`　·　菜单 `🏵️Fill Nodes/Captioning`

```mermaid
flowchart LR
    N["FL Caption To CSV"]
    A["image_directory · STRING"] -->|必填| N
    N -->|输出| Z["CSV"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image_directory` | `STRING` | 文本 |
| 输出 1 | `CSV` | `CSV` | — |

可作为工作流执行终点。

<a name="node-59"></a>

### FL CSV Extractor

工作流标识 `FL_CSVExtractor`　·　菜单 `🏵️Fill Nodes/Captioning`

```mermaid
flowchart LR
    N["FL CSV Extractor"]
    A["csv_data · CSV<br/>seed · INT<br/>column_index · INT"] -->|必填| N
    B["skip_header · BOOLEAN"] -->|可选| N
    N -->|输出| Z["extracted_text · STRING<br/>selected_row · INT<br/>full_row_data · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `csv_data` | `CSV` | — |
| 必填 | `seed` | `INT` | 0 ～ 999999 |
| 必填 | `column_index` | `INT` | 0 ～ 1000 |
| 可选 | `skip_header` | `BOOLEAN` | 布尔值 |
| 输出 1 | `extracted_text` | `STRING` | 文本 |
| 输出 2 | `selected_row` | `INT` | 整数 |
| 输出 3 | `full_row_data` | `STRING` | 文本 |

<a name="node-60"></a>

### FL Image Caption Layout

工作流标识 `FL_ImageCaptionLayout`　·　菜单 `🏵️Fill Nodes/Captioning`

```mermaid
flowchart LR
    N["FL Image Caption Layout"]
    A["image_directory · STRING<br/>images_per_row · INT<br/>image_size · INT<br/>caption_height · INT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image_directory` | `STRING` | 文本 |
| 必填 | `images_per_row` | `INT` | 1 ～ 10 |
| 必填 | `image_size` | `INT` | 64 ～ 1024 |
| 必填 | `caption_height` | `INT` | 32 ～ 256 |
| 必填 | `font_size` | `INT` | 8 ～ 32 |
| 必填 | `padding` | `INT` | 0 ～ 100 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

可作为工作流执行终点。

[返回节点索引](../README.md#catalog)　·　[上一页](ports-05.md)　·　[下一页](ports-07.md)
