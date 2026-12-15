# Fill Nodes · Node reference

[Node index](nodes.md) · [Previous](ports-05.md) · [Next](ports-07.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `FL_Audio_Reactive_Scale` · Menu `🏵️Fill Nodes/Audio`

![FL Audio Reactive Scale · wiring diagram](../docs-cn/art/node-051.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `frames` | `IMAGE` | Image batch |
| Required | `envelope` | `FL_AUDIO_ENVELOPE` | — |
| Optional | `mask` | `IMAGE` | Image batch |
| Optional | `base_scale` | `FLOAT` | 0.1 to 5.0 |
| Optional | `scale_intensity` | `FLOAT` | 0.0 to 2.0 |
| Optional | `interpolation` | `COMBO` | `bilinear` / `bicubic` / `nearest` |
| Optional | `maintain_aspect` | `BOOLEAN` | Boolean |
| Output 1 | `frames` | `IMAGE` | Image batch |

<a name="node-52"></a>

### FL Audio Reactive Speed

Workflow ID `FL_Audio_Reactive_Speed` · Menu `🏵️Fill Nodes/Audio`

![FL Audio Reactive Speed · wiring diagram](../docs-cn/art/node-052.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `frames` | `IMAGE` | Image batch |
| Required | `envelope` | `FL_AUDIO_ENVELOPE` | — |
| Optional | `mask` | `IMAGE` | Image batch |
| Optional | `base_speed` | `FLOAT` | 0.0 to 3.0 |
| Optional | `speed_intensity` | `FLOAT` | -3.0 to 3.0 |
| Optional | `interpolation` | `COMBO` | `bilinear` / `bicubic` / `nearest` |
| Optional | `invert` | `BOOLEAN` | Boolean |
| Output 1 | `frames` | `IMAGE` | Image batch |

<a name="node-53"></a>

### FL Audio Segment Extractor

Workflow ID `FL_Audio_Segment_Extractor` · Menu `🏵️Fill Nodes/Audio`

![FL Audio Segment Extractor · wiring diagram](../docs-cn/art/node-053.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio` | `AUDIO` | Audio |
| Required | `beat_positions` | `STRING` | Text |
| Required | `start_beat` | `INT` | 0 to 10000 |
| Required | `beat_count` | `INT` | 1 to 32 |
| Optional | `fps` | `INT` | 1 to 120 |
| Optional | `start_frame` | `INT` | 0 to 1000000 |
| Output 1 | `audio_segment` | `AUDIO` | Audio |
| Output 2 | `frame_count` | `INT` | Integer |
| Output 3 | `end_frame` | `INT` | Integer |

<a name="node-54"></a>

### FL Audio Separation

Workflow ID `FL_Audio_Separation` · Menu `🏵️Fill Nodes/Audio`

![FL Audio Separation · wiring diagram](../docs-cn/art/node-054.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio` | `AUDIO` | Audio |
| Optional | `chunk_length` | `FLOAT` | 1.0 to 60.0 |
| Optional | `chunk_overlap` | `FLOAT` | 0.0 to 5.0 |
| Optional | `chunk_fade_shape` | `COMBO` | Dropdown |
| Output 1 | `bass` | `AUDIO` | Audio |
| Output 2 | `drums` | `AUDIO` | Audio |
| Output 3 | `other` | `AUDIO` | Audio |
| Output 4 | `vocals` | `AUDIO` | Audio |

<a name="node-55"></a>

### FL Audio Shot Iterator

Workflow ID `FL_Audio_Shot_Iterator` · Menu `🏵️Fill Nodes/Audio`

![FL Audio Shot Iterator · wiring diagram](../docs-cn/art/node-055.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sequence_json` | `STRING` | Text |
| Required | `shot_index` | `INT` | 0 to 10000 |
| Output 1 | `frame_count` | `INT` | Integer |
| Output 2 | `start_frame` | `INT` | Integer |
| Output 3 | `end_frame` | `INT` | Integer |
| Output 4 | `start_beat` | `INT` | Integer |
| Output 5 | `beat_count` | `INT` | Integer |
| Output 6 | `start_time` | `FLOAT` | Float |
| Output 7 | `duration` | `FLOAT` | Float |
| Output 8 | `is_last_shot` | `BOOLEAN` | Boolean |
| Output 9 | `total_frames` | `INT` | Integer |

<a name="node-56"></a>

### FL Prompt Reference Library

Workflow ID `FL_Prompt_Reference_Library` · Menu `🏵️Fill Nodes/Audio`

![FL Prompt Reference Library · wiring diagram](../docs-cn/art/node-056.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `prompt_schedule` | `FL_PROMPT_SCHEDULE` | — |
| Output 1 | `reference_library` | `FL_PROMPT_REFERENCES` | — |

<a name="node-57"></a>

### FL Caption Saver V2

Workflow ID `FL_CaptionSaver_V2` · Menu `🏵️Fill Nodes/Captioning`

![FL Caption Saver V2 · wiring diagram](../docs-cn/art/node-057.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `input_type` | `COMBO` | Dropdown |
| Required | `caption_input_type` | `COMBO` | Dropdown |
| Required | `folder_name` | `STRING` | Text |
| Required | `overwrite` | `BOOLEAN` | Boolean |
| Required | `downsize_factor` | `COMBO` | Dropdown |
| Optional | `images` | `IMAGE` | Image batch |
| Optional | `mask_image` | `IMAGE` | Image batch |
| Optional | `input_directory` | `STRING` | Text |
| Optional | `single_caption` | `STRING` | Text |
| Optional | `multiple_captions` | `STRING` | Text |
| Output 1 | `STRING` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-58"></a>

### FL Caption To CSV

Workflow ID `FL_CaptionToCSV` · Menu `🏵️Fill Nodes/Captioning`

![FL Caption To CSV · wiring diagram](../docs-cn/art/node-058.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image_directory` | `STRING` | Text |
| Output 1 | `CSV` | `CSV` | — |

This node can serve as a workflow output.

<a name="node-59"></a>

### FL CSV Extractor

Workflow ID `FL_CSVExtractor` · Menu `🏵️Fill Nodes/Captioning`

![FL CSV Extractor · wiring diagram](../docs-cn/art/node-059.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `csv_data` | `CSV` | — |
| Required | `seed` | `INT` | 0 to 999999 |
| Required | `column_index` | `INT` | 0 to 1000 |
| Optional | `skip_header` | `BOOLEAN` | Boolean |
| Output 1 | `extracted_text` | `STRING` | Text |
| Output 2 | `selected_row` | `INT` | Integer |
| Output 3 | `full_row_data` | `STRING` | Text |

<a name="node-60"></a>

### FL Image Caption Layout

Workflow ID `FL_ImageCaptionLayout` · Menu `🏵️Fill Nodes/Captioning`

![FL Image Caption Layout · wiring diagram](../docs-cn/art/node-060.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image_directory` | `STRING` | Text |
| Required | `images_per_row` | `INT` | 1 to 10 |
| Required | `image_size` | `INT` | 64 to 1024 |
| Required | `caption_height` | `INT` | 32 to 256 |
| Required | `font_size` | `INT` | 8 to 32 |
| Required | `padding` | `INT` | 0 to 100 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

This node can serve as a workflow output.

[Node index](nodes.md) · [Previous](ports-05.md) · [Next](ports-07.md)
