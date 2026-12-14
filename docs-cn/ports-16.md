# Fill Nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-15.md)　·　[下一页](ports-17.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `FL_PromptMulti`　·　菜单 `🏵️Fill Nodes/Prompting`

![FL Prompt Multi · 接线图](art/node-151.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `positive_text` | `STRING` | 文本 |
| 必填 | `negative_text` | `STRING` | 文本 |
| 可选 | `name_prefix` | `STRING` | 文本 |
| 输出 1 | `positive` | `STRING` | 列表 |
| 输出 2 | `negative` | `STRING` | 列表 |
| 输出 3 | `name` | `STRING` | 列表 |

<a name="node-152"></a>

### FL Prompt Selector

工作流标识 `FL_PromptSelector`　·　菜单 `🏵️Fill Nodes/Prompting`

![FL Prompt Selector · 接线图](art/node-152.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `prepend_text` | `STRING` | 文本 |
| 必填 | `prompts` | `STRING` | 文本 |
| 必填 | `append_text` | `STRING` | 文本 |
| 必填 | `index` | `INT` | 0 ～ 6969 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-153"></a>

### FL Prompt Selector Basic

工作流标识 `FL_PromptSelectorBasic`　·　菜单 `🏵️Fill Nodes/Prompting`

![FL Prompt Selector Basic · 接线图](art/node-153.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `prompts` | `STRING` | 文本 |
| 必填 | `index` | `INT` | 0 ～ 6969 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-154"></a>

### FL Clip Scanner (Kytra)

工作流标识 `FL_ClipScanner`　·　菜单 `🏵️Fill Nodes/Utility`

![FL Clip Scanner (Kytra) · 接线图](art/node-154.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model_type` | `COMBO` | 下拉选项 |
| 必填 | `text` | `STRING` | 文本 |
| 输出 1 | `STRING` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-155"></a>

### FL Directory Crawl

工作流标识 `FL_DirectoryCrawl`　·　菜单 `🏵️Fill Nodes/Utility`

![FL Directory Crawl · 接线图](art/node-155.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `directory_path` | `STRING` | 文本 |
| 必填 | `file_type` | `COMBO` | 下拉选项 |
| 必填 | `max_files` | `INT` | 1 ～ 10000 |
| 必填 | `start_index` | `INT` | 0 ～ 10000 |
| 输出 1 | `image_batch` | `IMAGE` | 图像批次 |
| 输出 2 | `text_content` | `STRING` | 文本 |
| 输出 3 | `image_list` | `IMAGE` | 列表 |

<a name="node-156"></a>

### FL Float

工作流标识 `FL_Float`　·　菜单 `🏵️Fill Nodes/Utility`

![FL Float · 接线图](art/node-156.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `value` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `value` | `FLOAT` | 浮点数 |

<a name="node-157"></a>

### FL Float to Int

工作流标识 `FL_FloatToInt`　·　菜单 `🏵️Fill Nodes/Utility`

![FL Float to Int · 接线图](art/node-157.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `float_value` | `FLOAT` | 浮点数 |
| 必填 | `rounding_mode` | `COMBO` | 下拉选项 |
| 输出 1 | `int_value` | `INT` | 整数 |

<a name="node-158"></a>

### FL Inpaint Crop

工作流标识 `FL_InpaintCrop`　·　菜单 `🏵️Fill Nodes/Utility`

![FL Inpaint Crop · 接线图](art/node-158.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `context_factor` | `FLOAT` | 1.0 ～ 3.0 |
| 必填 | `target_size` | `INT` | 0 ～ 4096 |
| 必填 | `resize_mode` | `COMBO` | 下拉选项 |
| 必填 | `force_square` | `BOOLEAN` | 布尔值 |
| 必填 | `divisible_by` | `INT` | 1 ～ 32 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 必填 | `fill_mask_holes` | `BOOLEAN` | 布尔值 |
| 必填 | `use_gpu` | `BOOLEAN` | 布尔值 |
| 可选 | `optional_context_mask` | `MASK` | 遮罩 |
| 输出 1 | `stitch` | `STITCH` | — |
| 输出 2 | `cropped_image` | `IMAGE` | 图像批次 |
| 输出 3 | `cropped_mask` | `MASK` | 遮罩 |

<a name="node-159"></a>

### FL Inpaint Stitch

工作流标识 `FL_Inpaint_Stitch`　·　菜单 `🏵️Fill Nodes/Utility`

![FL Inpaint Stitch · 接线图](art/node-159.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `stitch` | `STITCH` | — |
| 必填 | `inpainted_image` | `IMAGE` | 图像批次 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-160"></a>

### FL Int to Float

工作流标识 `FL_IntToFloat`　·　菜单 `🏵️Fill Nodes/Utility`

![FL Int to Float · 接线图](art/node-160.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `int_value` | `INT` | 整数 |
| 输出 1 | `float_value` | `FLOAT` | 浮点数 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-15.md)　·　[下一页](ports-17.md)
