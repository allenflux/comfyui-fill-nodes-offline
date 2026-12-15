# Fill Nodes · Node reference

[Node index](nodes.md) · [Previous](ports-10.md) · [Next](ports-12.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FL Image Overlay](#node-101) | `FL_ImageOverlay` | 13 / 0 | `IMAGE` |
| [FL Image Picker](#node-102) | `FL_ImagePicker` | 2 / 0 | `IMAGE` · `STRING` |
| [FL Image Randomizer](#node-103) | `FL_ImageRandomizer` | 4 / 0 | `IMAGE` · `PATH` · `STRING` |
| [FL Image Replace](#node-104) | `FL_ImageReplace` | 4 / 2 | `IMAGE` · `MASK` |
| [FL Image Selector](#node-105) | `FL_ImageSelector` | 2 / 0 | `IMAGE` |
| [FL Image Size](#node-106) | `FL_ImageDimensionDisplay` | 1 / 0 | `STRING` |
| [FL Image Slicer](#node-107) | `FL_ImageSlicer` | 3 / 0 | `IMAGE` |
| [FL Image To Mask](#node-108) | `FL_ImageToMask` | 2 / 0 | `MASK` |
| [FL Load Image](#node-109) | `FL_LoadImage` | 1 / 5 | `IMAGE` · `STRING` |
| [FL Padding Remover](#node-110) | `FL_PaddingRemover` | 7 / 0 | `IMAGE` |

<a name="node-101"></a>

### FL Image Overlay

Workflow ID `FL_ImageOverlay` · Menu `🏵️Fill Nodes/Image`

![FL Image Overlay · wiring diagram](../docs-cn/art/node-101.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `base_image` | `IMAGE` | Image batch |
| Required | `overlay_image` | `IMAGE` | Image batch |
| Required | `mask` | `MASK` | Mask |
| Required | `x_offset` | `INT` | -8192 to 8192 |
| Required | `y_offset` | `INT` | -8192 to 8192 |
| Required | `alignment` | `COMBO` | Dropdown |
| Required | `resize_overlay` | `COMBO` | Dropdown |
| Required | `blend_mode` | `COMBO` | `normal` / `multiply` / `screen` / `overlay` / `add` |
| Required | `opacity` | `FLOAT` | 0.0 to 1.0 |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Required | `mask_feather` | `INT` | 0 to 100 |
| Required | `boundary_behavior` | `COMBO` | Dropdown |
| Required | `show_preview` | `BOOLEAN` | Boolean |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

This node can serve as a workflow output.

<a name="node-102"></a>

### FL Image Picker

Workflow ID `FL_ImagePicker` · Menu `🏵️Fill Nodes/Image`

![FL Image Picker · wiring diagram](../docs-cn/art/node-102.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `timeout_seconds` | `INT` | 30 to 3600 |
| Output 1 | `selected_images` | `IMAGE` | Image batch |
| Output 2 | `selection_info` | `STRING` | Text |
| Output 3 | `selected_indexes` | `STRING` | Text |

<a name="node-103"></a>

### FL Image Randomizer

Workflow ID `FL_ImageRandomizer` · Menu `🏵️Fill Nodes/Image`

![FL Image Randomizer · wiring diagram](../docs-cn/art/node-103.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mode` | `COMBO` | `Image` / `Video` |
| Required | `directory_path` | `STRING` | Text |
| Required | `seed` | `INT` | Integer |
| Required | `search_subdirectories` | `BOOLEAN` | Boolean |
| Output 1 | `image_batch` | `IMAGE` | Image batch |
| Output 2 | `selected_path` | `PATH` | — |
| Output 3 | `image_list` | `IMAGE` | List |
| Output 4 | `filename` | `STRING` | Text |

<a name="node-104"></a>

### FL Image Replace

Workflow ID `FL_ImageReplace` · Menu `🏵️Fill Nodes/Image`

![FL Image Replace · wiring diagram](../docs-cn/art/node-104.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `replacement` | `IMAGE` | Image batch |
| Required | `index` | `INT` | -100 to 9999 |
| Required | `show_preview` | `BOOLEAN` | Boolean |
| Optional | `masks` | `MASK` | Mask |
| Optional | `replacement_mask` | `MASK` | Mask |
| Output 1 | `images` | `IMAGE` | Image batch |
| Output 2 | `masks` | `MASK` | Mask |

This node can serve as a workflow output.

<a name="node-105"></a>

### FL Image Selector

Workflow ID `FL_ImageSelector` · Menu `🏵️Fill Nodes/Image`

![FL Image Selector · wiring diagram](../docs-cn/art/node-105.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `indices` | `STRING` | Text |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-106"></a>

### FL Image Size

Workflow ID `FL_ImageDimensionDisplay` · Menu `🏵️Fill Nodes/Image`

![FL Image Size · wiring diagram](../docs-cn/art/node-106.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-107"></a>

### FL Image Slicer

Workflow ID `FL_ImageSlicer` · Menu `🏵️Fill Nodes/Image`

![FL Image Slicer · wiring diagram](../docs-cn/art/node-107.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `width_subdivisions` | `INT` | 1 to 100 |
| Required | `height_subdivisions` | `INT` | 1 to 100 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-108"></a>

### FL Image To Mask

Workflow ID `FL_ImageToMask` · Menu `🏵️Fill Nodes/Image`

![FL Image To Mask · wiring diagram](../docs-cn/art/node-108.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `channel` | `COMBO` | Dropdown |
| Output 1 | `mask` | `MASK` | Mask |

<a name="node-109"></a>

### FL Load Image

Workflow ID `FL_LoadImage` · Menu `🏵️Fill Nodes/Image`

![FL Load Image · wiring diagram](../docs-cn/art/node-109.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `root_directory` | `STRING` | Text |
| Optional | `selected_file` | `STRING` | Text |
| Optional | `image` | `COMBO` | Dropdown |
| Optional | `load_settings` | `STRING` | Text |
| Optional | `width_override` | `INT` | Connected input |
| Optional | `height_override` | `INT` | Connected input |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `file_path` | `STRING` | Text |

<a name="node-110"></a>

### FL Padding Remover

Workflow ID `FL_PaddingRemover` · Menu `🏵️Fill Nodes/Image`

![FL Padding Remover · wiring diagram](../docs-cn/art/node-110.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `tolerance` | `INT` | 0 to 255 |
| Required | `min_content_size` | `INT` | 1 to 1000 |
| Required | `sides_trim` | `INT` | 0 to 256 |
| Required | `top_bottom_trim` | `INT` | 0 to 256 |
| Required | `debug_view` | `BOOLEAN` | Boolean |
| Required | `use_gpu` | `BOOLEAN` | Boolean |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

[Node index](nodes.md) · [Previous](ports-10.md) · [Next](ports-12.md)
