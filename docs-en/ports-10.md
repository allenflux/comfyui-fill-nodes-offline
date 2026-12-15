# Fill Nodes · Node reference

[Node index](nodes.md) · [Previous](ports-09.md) · [Next](ports-11.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FL Image Add To Batch](#node-91) | `FL_ImageAddToBatch` | 2 / 0 | `IMAGE` |
| [FL Image Adjuster](#node-92) | `FL_ImageAdjuster` | 6 / 0 | `IMAGE` |
| [FL Image Aspect Cropper](#node-93) | `FL_ImageAspectCropper` | 3 / 0 | `IMAGE` |
| [FL Image Batch](#node-94) | `FL_ImageBatch` | 3 / 0 | `IMAGE` |
| [FL Image Batch To Grid](#node-95) | `FL_ImageBatchToGrid` | 2 / 0 | `IMAGE` |
| [FL Image Batch To Image List](#node-96) | `FL_ImageBatchToImageList` | 1 / 0 | `IMAGE` |
| [FL Image Blank](#node-97) | `FL_ImageBlank` | 5 / 0 | `IMAGE` |
| [FL Image Crop](#node-98) | `FL_ImageCrop` | 3 / 0 | `IMAGE` |
| [FL Image List To Image Batch](#node-99) | `FL_ImageListToImageBatch` | 1 / 0 | `IMAGE` |
| [FL Image Notes](#node-100) | `FL_ImageNotes` | 7 / 0 | `IMAGE` |

<a name="node-91"></a>

### FL Image Add To Batch

Workflow ID `FL_ImageAddToBatch` · Menu `🏵️Fill Nodes/Image`

![FL Image Add To Batch · wiring diagram](../docs-cn/art/node-091.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images1` | `IMAGE` | Image batch |
| Required | `images2` | `IMAGE` | Image batch |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-92"></a>

### FL Image Adjuster

Workflow ID `FL_ImageAdjuster` · Menu `🏵️Fill Nodes/Image`

![FL Image Adjuster · wiring diagram](../docs-cn/art/node-092.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `hue` | `FLOAT` | -180 to 180 |
| Required | `saturation` | `FLOAT` | -100 to 100 |
| Required | `brightness` | `FLOAT` | -100 to 100 |
| Required | `contrast` | `FLOAT` | -100 to 100 |
| Required | `sharpness` | `FLOAT` | 0 to 100 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

This node can serve as a workflow output.

<a name="node-93"></a>

### FL Image Aspect Cropper

Workflow ID `FL_ImageAspectCropper` · Menu `🏵️Fill Nodes/Image`

![FL Image Aspect Cropper · wiring diagram](../docs-cn/art/node-093.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `aspect_ratio_w` | `INT` | 1 to 100 |
| Required | `aspect_ratio_h` | `INT` | 1 to 100 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-94"></a>

### FL Image Batch

Workflow ID `FL_ImageBatch` · Menu `🏵️Fill Nodes/Image`

![FL Image Batch · wiring diagram](../docs-cn/art/node-094.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `inputcount` | `INT` | 2 to 100 |
| Required | `image_1` | `IMAGE` | Image batch |
| Required | `image_2` | `IMAGE` | Image batch |
| Output 1 | `images` | `IMAGE` | Image batch |

<a name="node-95"></a>

### FL Image Batch To Grid

Workflow ID `FL_ImageBatchToGrid` · Menu `🏵️Fill Nodes/Image`

![FL Image Batch To Grid · wiring diagram](../docs-cn/art/node-095.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `images_per_row` | `INT` | 1 to 20 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-96"></a>

### FL Image Batch To Image List

Workflow ID `FL_ImageBatchToImageList` · Menu `🏵️Fill Nodes/Image`

![FL Image Batch To Image List · wiring diagram](../docs-cn/art/node-096.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Output 1 | `IMAGE` | `IMAGE` | List |

<a name="node-97"></a>

### FL Image Blank

Workflow ID `FL_ImageBlank` · Menu `🏵️Fill Nodes/Image`

![FL Image Blank · wiring diagram](../docs-cn/art/node-097.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `width` | `INT` | 64 to 8192 |
| Required | `height` | `INT` | 64 to 8192 |
| Required | `red` | `INT` | 0 to 255 |
| Required | `green` | `INT` | 0 to 255 |
| Required | `blue` | `INT` | 0 to 255 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-98"></a>

### FL Image Crop

Workflow ID `FL_ImageCrop` · Menu `🏵️Fill Nodes/Image`

![FL Image Crop · wiring diagram](../docs-cn/art/node-098.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `crop_direction` | `COMBO` | Dropdown |
| Required | `crop_amount` | `INT` | 1 to 2048 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-99"></a>

### FL Image List To Image Batch

Workflow ID `FL_ImageListToImageBatch` · Menu `🏵️Fill Nodes/Image`

![FL Image List To Image Batch · wiring diagram](../docs-cn/art/node-099.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-100"></a>

### FL Image Notes

Workflow ID `FL_ImageNotes` · Menu `🏵️Fill Nodes/Image`

![FL Image Notes · wiring diagram](../docs-cn/art/node-100.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `text` | `STRING` | Text |
| Required | `bar_height` | `INT` | 10 to 200 |
| Required | `text_size` | `INT` | 10 to 100 |
| Required | `border` | `INT` | 0 to 200 |
| Required | `word_wrap` | `COMBO` | Dropdown |
| Required | `bar_position` | `COMBO` | Dropdown |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

[Node index](nodes.md) · [Previous](ports-09.md) · [Next](ports-11.md)
