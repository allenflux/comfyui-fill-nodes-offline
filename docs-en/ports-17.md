# Fill Nodes · Node reference

[Node index](nodes.md) · [Previous](ports-16.md) · [Next](ports-18.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FL JavaScript](#node-161) | `FL_JS` | 2 / 0 | No outputs |
| [FL Math](#node-162) | `FL_Math` | 4 / 0 | `INT` · `FLOAT` |
| [FL Model Inspector](#node-163) | `FL_ModelInspector` | 4 / 0 | `STRING` · `MODEL` |
| [FL Padding](#node-164) | `FL_Padding` | 9 / 0 | `IMAGE` |
| [FL Paste By Mask](#node-165) | `FL_PasteByMask` | 6 / 1 | `IMAGE` |
| [FL Paste On Canvas](#node-166) | `FL_PasteOnCanvas` | 11 / 2 | `IMAGE` |
| [FL Path Type Checker](#node-167) | `FL_PathTypeChecker` | 1 / 0 | `PATH` |
| [FL Random Number](#node-168) | `FL_RandomNumber` | 0 / 3 | `INT` · `FLOAT` |
| [FL SDUltimate Slices](#node-169) | `FL_SDUltimate_Slices` | 3 / 0 | `IMAGE` · `INT` · `FLOAT` |
| [FL Separate Mask Components](#node-170) | `FL_SeparateMaskComponents` | 1 / 0 | `IMAGE` · `MASK_MAPPING` |

<a name="node-161"></a>

### FL JavaScript

Workflow ID `FL_JS` · Menu `🏵️Fill Nodes/Utility`

![FL JavaScript · wiring diagram](../docs-cn/art/node-161.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `event` | `COMBO` | Dropdown |
| Required | `javascript` | `STRING` | Text |

<a name="node-162"></a>

### FL Math

Workflow ID `FL_Math` · Menu `🏵️Fill Nodes/Utility`

![FL Math · wiring diagram](../docs-cn/art/node-162.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `A` | `FLOAT` | -1000000 to 1000000 |
| Required | `B` | `FLOAT` | -1000000 to 1000000 |
| Required | `C` | `FLOAT` | -1000000 to 1000000 |
| Required | `equation` | `STRING` | Text |
| Output 1 | `INT` | `INT` | Integer |
| Output 2 | `FLOAT` | `FLOAT` | Float |

<a name="node-163"></a>

### FL Model Inspector

Workflow ID `FL_ModelInspector` · Menu `🏵️Fill Nodes/Utility`

![FL Model Inspector · wiring diagram](../docs-cn/art/node-163.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `ckpt_path` | `STRING` | Text |
| Required | `include_state_dict` | `BOOLEAN` | Boolean |
| Required | `include_layer_details` | `BOOLEAN` | Boolean |
| Required | `show_all_keys` | `BOOLEAN` | Boolean |
| Output 1 | `model_info` | `STRING` | Text |
| Output 2 | `model` | `MODEL` | Diffusion model |

<a name="node-164"></a>

### FL Padding

Workflow ID `FL_Padding` · Menu `🏵️Fill Nodes/Utility`

![FL Padding · wiring diagram](../docs-cn/art/node-164.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `padding_left` | `INT` | 0 to 4096 |
| Required | `padding_right` | `INT` | 0 to 4096 |
| Required | `padding_top` | `INT` | 0 to 4096 |
| Required | `padding_bottom` | `INT` | 0 to 4096 |
| Required | `red` | `INT` | 0 to 255 |
| Required | `green` | `INT` | 0 to 255 |
| Required | `blue` | `INT` | 0 to 255 |
| Required | `include_alpha` | `BOOLEAN` | Boolean |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-165"></a>

### FL Paste By Mask

Workflow ID `FL_PasteByMask` · Menu `🏵️Fill Nodes/Utility`

![FL Paste By Mask · wiring diagram](../docs-cn/art/node-165.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image_base` | `IMAGE` | Image batch |
| Required | `image_to_paste` | `IMAGE` | Image batch |
| Required | `mask` | `IMAGE` | Image batch |
| Required | `resize_behavior` | `COMBO` | Dropdown |
| Required | `blend_mode` | `COMBO` | Dropdown |
| Required | `feather_amount` | `INT` | 0 to 100 |
| Optional | `mask_mapping_optional` | `MASK_MAPPING` | — |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-166"></a>

### FL Paste On Canvas

Workflow ID `FL_PasteOnCanvas` · Menu `🏵️Fill Nodes/Utility`

![FL Paste On Canvas · wiring diagram](../docs-cn/art/node-166.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `canvas_width` | `INT` | 64 to 4096 |
| Required | `canvas_height` | `INT` | 64 to 4096 |
| Required | `background_red` | `INT` | 0 to 255 |
| Required | `background_green` | `INT` | 0 to 255 |
| Required | `background_blue` | `INT` | 0 to 255 |
| Required | `padding` | `INT` | 0 to 512 |
| Required | `resize_algorithm` | `COMBO` | Dropdown |
| Required | `include_alpha` | `BOOLEAN` | Boolean |
| Required | `use_full_mask` | `BOOLEAN` | Boolean |
| Required | `show_preview` | `BOOLEAN` | Boolean |
| Optional | `mask` | `IMAGE` | Image batch |
| Optional | `bg_image_optional` | `IMAGE` | Image batch |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

This node can serve as a workflow output.

<a name="node-167"></a>

### FL Path Type Checker

Workflow ID `FL_PathTypeChecker` · Menu `🏵️Fill Nodes/Utility`

![FL Path Type Checker · wiring diagram](../docs-cn/art/node-167.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `input_path` | `STRING` | Text |
| Output 1 | `PATH` | `PATH` | — |

<a name="node-168"></a>

### FL Random Number

Workflow ID `FL_RandomNumber` · Menu `🏵️Fill Nodes/Utility`

![FL Random Number · wiring diagram](../docs-cn/art/node-168.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `min_value` | `FLOAT` | -1000000.0 to 1000000.0 |
| Optional | `max_value` | `FLOAT` | -1000000.0 to 1000000.0 |
| Optional | `seed` | `INT` | 0 to 1000000 |
| Output 1 | `INT` | `INT` | Integer |
| Output 2 | `FLOAT` | `FLOAT` | Float |

<a name="node-169"></a>

### FL SDUltimate Slices

Workflow ID `FL_SDUltimate_Slices` · Menu `🏵️Fill Nodes/Utility`

![FL SDUltimate Slices · wiring diagram](../docs-cn/art/node-169.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `slicing` | `COMBO` | Dropdown |
| Required | `multiplier` | `FLOAT` | 1.0 to 4.0 |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `slice_width` | `INT` | Integer |
| Output 3 | `slice_height` | `INT` | Integer |
| Output 4 | `multiplier` | `FLOAT` | Float |

<a name="node-170"></a>

### FL Separate Mask Components

Workflow ID `FL_SeparateMaskComponents` · Menu `🏵️Fill Nodes/Utility`

![FL Separate Mask Components · wiring diagram](../docs-cn/art/node-170.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `IMAGE` | Image batch |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |
| Output 2 | `MASK_MAPPING` | `MASK_MAPPING` | — |

[Node index](nodes.md) · [Previous](ports-16.md) · [Next](ports-18.md)
