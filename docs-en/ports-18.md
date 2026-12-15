# Fill Nodes · Node reference

[Node index](nodes.md) · [Previous](ports-17.md) · [Next](ports-19.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FL Show Text](#node-171) | `FL_ShowText` | 1 / 0 | `STRING` |
| [FL String To Lora Name](#node-172) | `FL_StringToLoraName` | 1 / 0 | `COMBO` |
| [FL Switch](#node-173) | `FL_Switch` | 3 / 0 | `*` |
| [FL Switch Big](#node-174) | `FL_Switch_Big` | 7 / 5 | `*` |
| [FL System Check](#node-175) | `FL_SystemCheck` | 0 / 0 | Output node |
| [FL Unload All Models](#node-176) | `FL_UnloadAllModels` | 1 / 0 | `*` |
| [FL Unload Model](#node-177) | `FL_UnloadModel` | 1 / 1 | `*` |
| [FL Video CropMask](#node-178) | `FL_VideoCropMask` | 6 / 0 | `IMAGE` · `CROP_DATA` |
| [FL Ascii](#node-179) | `FL_Ascii` | 6 / 4 | `IMAGE` |
| [FL Depth Blur](#node-180) | `FL_DepthBlur` | 17 / 1 | `IMAGE` · `MASK` |

<a name="node-171"></a>

### FL Show Text

Workflow ID `FL_ShowText` · Menu `🏵️Fill Nodes/Utility`

![FL Show Text · wiring diagram](../docs-cn/art/node-171.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Connected input |
| Output 1 | `text` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-172"></a>

### FL String To Lora Name

Workflow ID `FL_StringToLoraName` · Menu `🏵️Fill Nodes/Utility`

![FL String To Lora Name · wiring diagram](../docs-cn/art/node-172.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `lora_name` | `STRING` | Text |
| Output 1 | `lora_name` | `COMBO` | Dropdown |

<a name="node-173"></a>

### FL Switch

Workflow ID `FL_Switch` · Menu `🏵️Fill Nodes/Utility`

![FL Switch · wiring diagram](../docs-cn/art/node-173.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `switch` | `BOOLEAN` | Boolean |
| Required | `on_false` | `*` | Wildcard |
| Required | `on_true` | `*` | Wildcard |
| Output 1 | `*` | `*` | Wildcard |

<a name="node-174"></a>

### FL Switch Big

Workflow ID `FL_Switch_Big` · Menu `🏵️Fill Nodes/Utility`

![FL Switch Big · wiring diagram](../docs-cn/art/node-174.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `switch_condition` | `STRING` | Text |
| Required | `case_1` | `STRING` | Text |
| Required | `case_2` | `STRING` | Text |
| Required | `case_3` | `STRING` | Text |
| Required | `case_4` | `STRING` | Text |
| Required | `case_5` | `STRING` | Text |
| Required | `input_default` | `*` | Wildcard |
| Optional | `input_1` | `*` | Wildcard |
| Optional | `input_2` | `*` | Wildcard |
| Optional | `input_3` | `*` | Wildcard |
| Optional | `input_4` | `*` | Wildcard |
| Optional | `input_5` | `*` | Wildcard |
| Output 1 | `output` | `*` | Wildcard |

<a name="node-175"></a>

### FL System Check

Workflow ID `FL_SystemCheck` · Menu `🏵️Fill Nodes/Utility`

![FL System Check · wiring diagram](../docs-cn/art/node-175.svg)

This node can serve as a workflow output.

<a name="node-176"></a>

### FL Unload All Models

Workflow ID `FL_UnloadAllModels` · Menu `🏵️Fill Nodes/Utility`

![FL Unload All Models · wiring diagram](../docs-cn/art/node-176.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `value` | `*` | Wildcard |
| Output 1 | `*` | `*` | Wildcard |

<a name="node-177"></a>

### FL Unload Model

Workflow ID `FL_UnloadModel` · Menu `🏵️Fill Nodes/Utility`

![FL Unload Model · wiring diagram](../docs-cn/art/node-177.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `value` | `*` | Wildcard |
| Optional | `model` | `*` | Wildcard |
| Output 1 | `*` | `*` | Wildcard |

<a name="node-178"></a>

### FL Video CropMask

Workflow ID `FL_VideoCropMask` · Menu `🏵️Fill Nodes/Utility`

![FL Video CropMask · wiring diagram](../docs-cn/art/node-178.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `video` | `IMAGE` | Image batch |
| Required | `mask` | `IMAGE` | Image batch |
| Required | `output_width` | `INT` | 64 to 2048 |
| Required | `output_height` | `INT` | 64 to 2048 |
| Required | `padding` | `INT` | 0 to 100 |
| Required | `smoothing_factor` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `cropped_video` | `IMAGE` | Image batch |
| Output 2 | `mask` | `IMAGE` | Image batch |
| Output 3 | `original_video` | `IMAGE` | Image batch |
| Output 4 | `crop_data` | `CROP_DATA` | — |

<a name="node-179"></a>

### FL Ascii

Workflow ID `FL_Ascii` · Menu `🏵️Fill Nodes/VFX`

![FL Ascii · wiring diagram](../docs-cn/art/node-179.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `spacing` | `INT` | Integer |
| Required | `font_size` | `INT` | Integer |
| Required | `characters` | `STRING` | Text |
| Required | `font` | `COMBO` | Dropdown |
| Required | `sequence_toggle` | `BOOLEAN` | Boolean |
| Optional | `envelope` | `FL_AUDIO_ENVELOPE` | — |
| Optional | `blend_intensity` | `FLOAT` | 0.0 to 2.0 |
| Optional | `invert` | `BOOLEAN` | Boolean |
| Optional | `mask` | `IMAGE` | Image batch |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-180"></a>

### FL Depth Blur

Workflow ID `FL_DepthBlur` · Menu `🏵️Fill Nodes/VFX`

![FL Depth Blur · wiring diagram](../docs-cn/art/node-180.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `depth_map` | `IMAGE` | Image batch |
| Required | `focal_depth` | `FLOAT` | 0.0 to 1.0 |
| Required | `focal_range` | `FLOAT` | 0.0 to 1.0 |
| Required | `max_blur` | `FLOAT` | 0.0 to 64.0 |
| Required | `depth_invert` | `BOOLEAN` | Boolean |
| Required | `falloff_curve` | `COMBO` | Dropdown |
| Required | `near_blur_strength` | `FLOAT` | 0.0 to 1.0 |
| Required | `far_blur_strength` | `FLOAT` | 0.0 to 1.0 |
| Required | `blur_mode` | `COMBO` | Dropdown |
| Required | `quality_steps` | `INT` | 4 to 24 |
| Required | `depth_smoothing` | `FLOAT` | 0.0 to 10.0 |
| Required | `depth_remap_low` | `FLOAT` | 0.0 to 1.0 |
| Required | `depth_remap_high` | `FLOAT` | 0.0 to 1.0 |
| Required | `bokeh_brightness_boost` | `FLOAT` | 1.0 to 4.0 |
| Required | `mask_feather` | `FLOAT` | 0.0 to 32.0 |
| Required | `show_preview` | `BOOLEAN` | Boolean |
| Optional | `protect_mask` | `MASK` | Mask |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `blur_amount_viz` | `IMAGE` | Image batch |
| Output 3 | `in_focus_mask` | `MASK` | Mask |

This node can serve as a workflow output.

[Node index](nodes.md) · [Previous](ports-17.md) · [Next](ports-19.md)
