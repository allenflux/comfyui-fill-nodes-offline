# Fill Nodes · Node reference

[Node index](nodes.md) · [Previous](ports-23.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FL Grad Generator](#node-231) | `FL_GradGenerator` | 5 / 0 | `IMAGE` |
| [FL NFT Generator](#node-232) | `FL_NFTGenerator` | 2 / 0 | `IMAGE` |
| [FL Video Recompose](#node-233) | `FL_VideoRecompose` | 3 / 0 | `IMAGE` |
| [FL BulletHell Game](#node-234) | `FL_BulletHellGame` | 0 / 0 | No outputs |
| [FL Tetris Game](#node-235) | `FL_TetrisGame` | 0 / 0 | No outputs |
| [FL Random Shape Generator](#node-236) | `FL_RandomShapeGenerator` | 12 / 1 | `IMAGE` · `LATENT` |

<a name="node-231"></a>

### FL Grad Generator

Workflow ID `FL_GradGenerator` · Menu `🏵️Fill Nodes/experiments`

![FL Grad Generator · wiring diagram](../docs-cn/art/node-231.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `width` | `INT` | 64 to 4096 |
| Required | `height` | `INT` | 64 to 4096 |
| Required | `color_mode` | `COMBO` | Dropdown |
| Required | `interpolation` | `COMBO` | `Linear` / `Ease In` / `Ease Out` / `Ease In-Out` |
| Required | `gradient_colors` | `STRING` | Text |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-232"></a>

### FL NFT Generator

Workflow ID `FL_NFTGenerator` · Menu `🏵️Fill Nodes/experiments`

![FL NFT Generator · wiring diagram](../docs-cn/art/node-232.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `folder_path` | `STRING` | Text |
| Required | `dummy_seed` | `INT` | 0 to 1000000 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |
| Output 2 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-233"></a>

### FL Video Recompose

Workflow ID `FL_VideoRecompose` · Menu `🏵️Fill Nodes/experiments`

![FL Video Recompose · wiring diagram](../docs-cn/art/node-233.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `original_video` | `IMAGE` | Image batch |
| Required | `cropped_video` | `IMAGE` | Image batch |
| Required | `crop_data` | `CROP_DATA` | — |
| Output 1 | `output_video` | `IMAGE` | Image batch |

<a name="node-234"></a>

### FL BulletHell Game

Workflow ID `FL_BulletHellGame` · Menu `🏵️Fill Nodes/games`

![FL BulletHell Game · wiring diagram](../docs-cn/art/node-234.svg)

<a name="node-235"></a>

### FL Tetris Game

Workflow ID `FL_TetrisGame` · Menu `🏵️Fill Nodes/games`

![FL Tetris Game · wiring diagram](../docs-cn/art/node-235.svg)

<a name="node-236"></a>

### FL Random Shape Generator

Workflow ID `FL_RandomShapeGenerator` · Menu `🏵️Fill Nodes/utility`

![FL Random Shape Generator · wiring diagram](../docs-cn/art/node-236.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `width` | `INT` | 64 to 4096 |
| Required | `height` | `INT` | 64 to 4096 |
| Required | `batch_size` | `INT` | 1 to 64 |
| Required | `num_shapes` | `INT` | 1 to 100 |
| Required | `min_shape_size` | `INT` | 5 to 500 |
| Required | `max_shape_size` | `INT` | 10 to 1000 |
| Required | `shape_types` | `COMBO` | Dropdown |
| Required | `color_mode` | `COMBO` | Dropdown |
| Required | `opacity_min` | `FLOAT` | 0.0 to 1.0 |
| Required | `opacity_max` | `FLOAT` | 0.0 to 1.0 |
| Required | `background_color` | `COMBO` | Dropdown |
| Required | `seed` | `INT` | Integer |
| Optional | `vae` | `VAE` | VAE |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `latent` | `LATENT` | Latent samples |

[Node index](nodes.md) · [Previous](ports-23.md)
