# Fill Nodes · Node reference

[Node index](nodes.md) · [Previous](ports-15.md) · [Next](ports-17.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FL Prompt Multi](#node-151) | `FL_PromptMulti` | 2 / 1 | `STRING` |
| [FL Prompt Selector](#node-152) | `FL_PromptSelector` | 4 / 0 | `STRING` |
| [FL Prompt Selector Basic](#node-153) | `FL_PromptSelectorBasic` | 2 / 0 | `STRING` |
| [FL Clip Scanner (Kytra)](#node-154) | `FL_ClipScanner` | 2 / 0 | `STRING` |
| [FL Directory Crawl](#node-155) | `FL_DirectoryCrawl` | 4 / 0 | `IMAGE` · `STRING` |
| [FL Float](#node-156) | `FL_Float` | 1 / 0 | `FLOAT` |
| [FL Float to Int](#node-157) | `FL_FloatToInt` | 2 / 0 | `INT` |
| [FL Inpaint Crop](#node-158) | `FL_InpaintCrop` | 10 / 1 | `STITCH` · `IMAGE` · `MASK` |
| [FL Inpaint Stitch](#node-159) | `FL_Inpaint_Stitch` | 2 / 0 | `IMAGE` |
| [FL Int to Float](#node-160) | `FL_IntToFloat` | 1 / 0 | `FLOAT` |

<a name="node-151"></a>

### FL Prompt Multi

Workflow ID `FL_PromptMulti` · Menu `🏵️Fill Nodes/Prompting`

![FL Prompt Multi · wiring diagram](../docs-cn/art/node-151.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `positive_text` | `STRING` | Text |
| Required | `negative_text` | `STRING` | Text |
| Optional | `name_prefix` | `STRING` | Text |
| Output 1 | `positive` | `STRING` | List |
| Output 2 | `negative` | `STRING` | List |
| Output 3 | `name` | `STRING` | List |

<a name="node-152"></a>

### FL Prompt Selector

Workflow ID `FL_PromptSelector` · Menu `🏵️Fill Nodes/Prompting`

![FL Prompt Selector · wiring diagram](../docs-cn/art/node-152.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `prepend_text` | `STRING` | Text |
| Required | `prompts` | `STRING` | Text |
| Required | `append_text` | `STRING` | Text |
| Required | `index` | `INT` | 0 to 6969 |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-153"></a>

### FL Prompt Selector Basic

Workflow ID `FL_PromptSelectorBasic` · Menu `🏵️Fill Nodes/Prompting`

![FL Prompt Selector Basic · wiring diagram](../docs-cn/art/node-153.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `prompts` | `STRING` | Text |
| Required | `index` | `INT` | 0 to 6969 |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-154"></a>

### FL Clip Scanner (Kytra)

Workflow ID `FL_ClipScanner` · Menu `🏵️Fill Nodes/Utility`

![FL Clip Scanner (Kytra) · wiring diagram](../docs-cn/art/node-154.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model_type` | `COMBO` | Dropdown |
| Required | `text` | `STRING` | Text |
| Output 1 | `STRING` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-155"></a>

### FL Directory Crawl

Workflow ID `FL_DirectoryCrawl` · Menu `🏵️Fill Nodes/Utility`

![FL Directory Crawl · wiring diagram](../docs-cn/art/node-155.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `directory_path` | `STRING` | Text |
| Required | `file_type` | `COMBO` | Dropdown |
| Required | `max_files` | `INT` | 1 to 10000 |
| Required | `start_index` | `INT` | 0 to 10000 |
| Output 1 | `image_batch` | `IMAGE` | Image batch |
| Output 2 | `text_content` | `STRING` | Text |
| Output 3 | `image_list` | `IMAGE` | List |

<a name="node-156"></a>

### FL Float

Workflow ID `FL_Float` · Menu `🏵️Fill Nodes/Utility`

![FL Float · wiring diagram](../docs-cn/art/node-156.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `value` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `value` | `FLOAT` | Float |

<a name="node-157"></a>

### FL Float to Int

Workflow ID `FL_FloatToInt` · Menu `🏵️Fill Nodes/Utility`

![FL Float to Int · wiring diagram](../docs-cn/art/node-157.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `float_value` | `FLOAT` | Float |
| Required | `rounding_mode` | `COMBO` | Dropdown |
| Output 1 | `int_value` | `INT` | Integer |

<a name="node-158"></a>

### FL Inpaint Crop

Workflow ID `FL_InpaintCrop` · Menu `🏵️Fill Nodes/Utility`

![FL Inpaint Crop · wiring diagram](../docs-cn/art/node-158.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `mask` | `MASK` | Mask |
| Required | `context_factor` | `FLOAT` | 1.0 to 3.0 |
| Required | `target_size` | `INT` | 0 to 4096 |
| Required | `resize_mode` | `COMBO` | Dropdown |
| Required | `force_square` | `BOOLEAN` | Boolean |
| Required | `divisible_by` | `INT` | 1 to 32 |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Required | `fill_mask_holes` | `BOOLEAN` | Boolean |
| Required | `use_gpu` | `BOOLEAN` | Boolean |
| Optional | `optional_context_mask` | `MASK` | Mask |
| Output 1 | `stitch` | `STITCH` | — |
| Output 2 | `cropped_image` | `IMAGE` | Image batch |
| Output 3 | `cropped_mask` | `MASK` | Mask |

<a name="node-159"></a>

### FL Inpaint Stitch

Workflow ID `FL_Inpaint_Stitch` · Menu `🏵️Fill Nodes/Utility`

![FL Inpaint Stitch · wiring diagram](../docs-cn/art/node-159.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `stitch` | `STITCH` | — |
| Required | `inpainted_image` | `IMAGE` | Image batch |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-160"></a>

### FL Int to Float

Workflow ID `FL_IntToFloat` · Menu `🏵️Fill Nodes/Utility`

![FL Int to Float · wiring diagram](../docs-cn/art/node-160.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `int_value` | `INT` | Integer |
| Output 1 | `float_value` | `FLOAT` | Float |

[Node index](nodes.md) · [Previous](ports-15.md) · [Next](ports-17.md)
