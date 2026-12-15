# Fill Nodes · Node reference

[Node index](nodes.md) · [Previous](ports-11.md) · [Next](ports-13.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FL Region PNG Overlay](#node-111) | `FL_RegionPNGOverlay` | 13 / 0 | `IMAGE` |
| [FL Replace Color](#node-112) | `FL_ReplaceColor` | 6 / 0 | `IMAGE` |
| [FL Save And Display Image](#node-113) | `FL_SaveAndDisplayImage` | 2 / 0 | `IMAGE` |
| [FL Save Images](#node-114) | `FL_SaveImages` | 6 / 1 | `STRING` |
| [FL Save RGBA Animated WebP](#node-115) | `FL_SaveRGBAAnimatedWebP` | 7 / 0 | Output node |
| [FL Save WebM](#node-116) | `FL_SaveWebM` | 7 / 1 | `STRING` |
| [FL Save WebP Image](#node-117) | `FL_SaveWebPImage(SaveImage)` | 3 / 0 | `IMAGE` · `STRING` |
| [FL Kartel Job Input](#node-118) | `FL_KartelJobInput` | 6 / 0 | `STRING` · `INT` · `FLOAT` … |
| [FL Kartel Job Output](#node-119) | `FL_KartelJobOutput` | 3 / 3 | Output node |
| [FL Context Window KSampler](#node-120) | `FL_KsamplerContextWindow` | 22 / 2 | `MODEL` · `CONDITIONING` · `LATENT` … |

<a name="node-111"></a>

### FL Region PNG Overlay

Workflow ID `FL_RegionPNGOverlay` · Menu `🏵️Fill Nodes/Image`

![FL Region PNG Overlay · wiring diagram](../docs-cn/art/node-111.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `seed` | `INT` | Integer |
| Required | `rotation_min` | `FLOAT` | -180.0 to 180.0 |
| Required | `rotation_max` | `FLOAT` | -180.0 to 180.0 |
| Required | `vignette_enabled` | `BOOLEAN` | Boolean |
| Required | `vignette_diameter` | `FLOAT` | 0.05 to 3.0 |
| Required | `vignette_skew` | `FLOAT` | 0.05 to 2.0 |
| Required | `vignette_opacity` | `FLOAT` | 0.0 to 1.0 |
| Required | `vignette_offset_x` | `INT` | -4096 to 4096 |
| Required | `vignette_offset_y` | `INT` | -4096 to 4096 |
| Required | `vignette_rotation_offset` | `FLOAT` | -180.0 to 180.0 |
| Required | `regions_json` | `STRING` | Text |
| Required | `show_canvas` | `BOOLEAN` | Boolean |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-112"></a>

### FL Replace Color

Workflow ID `FL_ReplaceColor` · Menu `🏵️Fill Nodes/Image`

![FL Replace Color · wiring diagram](../docs-cn/art/node-112.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `source_color` | `STRING` | Text |
| Required | `target_color` | `STRING` | Text |
| Required | `tolerance` | `FLOAT` | 0.0 to 1.0 |
| Required | `expand_pixels` | `INT` | 0 to 100 |
| Required | `contract_pixels` | `INT` | 0 to 100 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-113"></a>

### FL Save And Display Image

Workflow ID `FL_SaveAndDisplayImage` · Menu `🏵️Fill Nodes/Image`

![FL Save And Display Image · wiring diagram](../docs-cn/art/node-113.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `filename_prefix` | `STRING` | Text |
| Output 1 | `images` | `IMAGE` | Image batch |

This node can serve as a workflow output.

<a name="node-114"></a>

### FL Save Images

Workflow ID `FL_SaveImages` · Menu `🏵️Fill Nodes/Image`

![FL Save Images · wiring diagram](../docs-cn/art/node-114.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `base_directory` | `STRING` | Text |
| Required | `folder_structure` | `STRING` | Text |
| Required | `file_name_template` | `STRING` | Text |
| Required | `start_index` | `INT` | 0 to 1000000 |
| Required | `auto_increment` | `BOOLEAN` | Boolean |
| Optional | `metadata` | `STRING` | Text |
| Output 1 | `STRING` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-115"></a>

### FL Save RGBA Animated WebP

Workflow ID `FL_SaveRGBAAnimatedWebP` · Menu `🏵️Fill Nodes/Image`

![FL Save RGBA Animated WebP · wiring diagram](../docs-cn/art/node-115.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images_rgb` | `IMAGE` | Image batch |
| Required | `images_alpha` | `IMAGE` | Image batch |
| Required | `filename_prefix` | `STRING` | Text |
| Required | `fps` | `FLOAT` | 0.01 to 1000.0 |
| Required | `lossless` | `BOOLEAN` | Boolean |
| Required | `quality` | `INT` | 0 to 100 |
| Required | `method` | `COMBO` | `default` / `fastest` / `slowest` |

This node can serve as a workflow output.

<a name="node-116"></a>

### FL Save WebM

Workflow ID `FL_SaveWebM` · Menu `🏵️Fill Nodes/Image`

![FL Save WebM · wiring diagram](../docs-cn/art/node-116.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `directory` | `STRING` | Text |
| Required | `filename_prefix` | `STRING` | Text |
| Required | `fps` | `INT` | 1 to 60 |
| Required | `preserve_alpha` | `COMBO` | Dropdown |
| Required | `loop_count` | `INT` | 0 to 100 |
| Required | `quality` | `FLOAT` | 0.0 to 10.0 |
| Optional | `metadata_comment` | `STRING` | Text |
| Output 1 | `STRING` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-117"></a>

### FL Save WebP Image

Workflow ID `FL_SaveWebPImage(SaveImage)` · Menu `🏵️Fill Nodes/Image`

![FL Save WebP Image · wiring diagram](../docs-cn/art/node-117.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `filename_prefix` | `STRING` | Text |
| Required | `quality` | `INT` | 1 to 100 |
| Output 1 | `images` | `IMAGE` | Image batch |
| Output 2 | `STRING` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-118"></a>

### FL Kartel Job Input

Workflow ID `FL_KartelJobInput` · Menu `🏵️Fill Nodes/Kartel`

![FL Kartel Job Input · wiring diagram](../docs-cn/art/node-118.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `job_id` | `STRING` | Text |
| Required | `user_id` | `STRING` | Text |
| Required | `user_email` | `STRING` | Text |
| Required | `app_name` | `STRING` | Text |
| Required | `callback_url` | `STRING` | Text |
| Required | `params_json` | `STRING` | Text |
| Output 1 | `job_id` | `STRING` | Text |
| Output 2 | `user_id` | `STRING` | Text |
| Output 3 | `user_email` | `STRING` | Text |
| Output 4 | `app_name` | `STRING` | Text |
| Output 5 | `callback_url` | `STRING` | Text |
| Output 6 | `string_1` | `STRING` | Text |
| Output 7 | `string_2` | `STRING` | Text |
| Output 8 | `string_3` | `STRING` | Text |
| Output 9 | `string_4` | `STRING` | Text |
| Output 10 | `int_1` | `INT` | Integer |
| Output 11 | `int_2` | `INT` | Integer |
| Output 12 | `int_3` | `INT` | Integer |
| Output 13 | `int_4` | `INT` | Integer |
| Output 14 | `float_1` | `FLOAT` | Float |
| Output 15 | `float_2` | `FLOAT` | Float |
| Output 16 | `float_3` | `FLOAT` | Float |
| Output 17 | `float_4` | `FLOAT` | Float |
| Output 18 | `bool_1` | `BOOLEAN` | Boolean |
| Output 19 | `bool_2` | `BOOLEAN` | Boolean |
| Output 20 | `bool_3` | `BOOLEAN` | Boolean |
| Output 21 | `bool_4` | `BOOLEAN` | Boolean |
| Output 22 | `image_1` | `IMAGE` | Image batch |
| Output 23 | `image_2` | `IMAGE` | Image batch |
| Output 24 | `image_3` | `IMAGE` | Image batch |
| Output 25 | `image_4` | `IMAGE` | Image batch |

<a name="node-119"></a>

### FL Kartel Job Output

Workflow ID `FL_KartelJobOutput` · Menu `🏵️Fill Nodes/Kartel`

![FL Kartel Job Output · wiring diagram](../docs-cn/art/node-119.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `job_id` | `STRING` | Text |
| Required | `callback_url` | `STRING` | Text |
| Optional | `user_id` | `STRING` | Text |
| Optional | `user_email` | `STRING` | Text |
| Optional | `app_name` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-120"></a>

### FL Context Window KSampler

Workflow ID `FL_KsamplerContextWindow` · Menu `🏵️Fill Nodes/Ksamplers`

![FL Context Window KSampler · wiring diagram](../docs-cn/art/node-120.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `negative` | `CONDITIONING` | Conditioning |
| Required | `latent_image` | `LATENT` | Latent samples |
| Required | `seed` | `INT` | Integer |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `denoise` | `FLOAT` | 0.0 to 1.0 |
| Required | `context_length` | `INT` | 1 to 10000 |
| Required | `context_overlap` | `INT` | 0 to 10000 |
| Required | `context_schedule` | `COMBO` | Dropdown |
| Required | `context_stride` | `INT` | 1 to 10000 |
| Required | `fuse_method` | `COMBO` | Dropdown |
| Required | `temporal_unit` | `COMBO` | Dropdown |
| Required | `closed_loop` | `BOOLEAN` | Boolean |
| Required | `freenoise` | `BOOLEAN` | Boolean |
| Required | `causal_window_fix` | `BOOLEAN` | Boolean |
| Required | `temporal_dim` | `INT` | 0 to 5 |
| Required | `cond_retain_index_list` | `STRING` | Text |
| Required | `split_conds_to_windows` | `BOOLEAN` | Boolean |
| Optional | `vae` | `VAE` | VAE |
| Optional | `image` | `IMAGE` | Image batch |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `positive` | `CONDITIONING` | Conditioning |
| Output 3 | `negative` | `CONDITIONING` | Conditioning |
| Output 4 | `latent` | `LATENT` | Latent samples |
| Output 5 | `vae` | `VAE` | VAE |
| Output 6 | `image` | `IMAGE` | Image batch |
| Output 7 | `debug_info` | `STRING` | Text |

[Node index](nodes.md) · [Previous](ports-11.md) · [Next](ports-13.md)
