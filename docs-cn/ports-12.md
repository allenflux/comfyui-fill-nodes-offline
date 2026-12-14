# Fill Nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-11.md)　·　[下一页](ports-13.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [FL Region PNG Overlay](#node-111) | `FL_RegionPNGOverlay` | 13 / 0 | `IMAGE` |
| [FL Replace Color](#node-112) | `FL_ReplaceColor` | 6 / 0 | `IMAGE` |
| [FL Save And Display Image](#node-113) | `FL_SaveAndDisplayImage` | 2 / 0 | `IMAGE` |
| [FL Save Images](#node-114) | `FL_SaveImages` | 6 / 1 | `STRING` |
| [FL Save RGBA Animated WebP](#node-115) | `FL_SaveRGBAAnimatedWebP` | 7 / 0 | 执行终点 |
| [FL Save WebM](#node-116) | `FL_SaveWebM` | 7 / 1 | `STRING` |
| [FL Save WebP Image](#node-117) | `FL_SaveWebPImage(SaveImage)` | 3 / 0 | `IMAGE` · `STRING` |
| [FL Kartel Job Input](#node-118) | `FL_KartelJobInput` | 6 / 0 | `STRING` · `INT` · `FLOAT` … |
| [FL Kartel Job Output](#node-119) | `FL_KartelJobOutput` | 3 / 3 | 执行终点 |
| [FL Context Window KSampler](#node-120) | `FL_KsamplerContextWindow` | 22 / 2 | `MODEL` · `CONDITIONING` · `LATENT` … |

<a name="node-111"></a>

### FL Region PNG Overlay

工作流标识 `FL_RegionPNGOverlay`　·　菜单 `🏵️Fill Nodes/Image`

![FL Region PNG Overlay · 接线图](art/node-111.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `rotation_min` | `FLOAT` | -180.0 ～ 180.0 |
| 必填 | `rotation_max` | `FLOAT` | -180.0 ～ 180.0 |
| 必填 | `vignette_enabled` | `BOOLEAN` | 布尔值 |
| 必填 | `vignette_diameter` | `FLOAT` | 0.05 ～ 3.0 |
| 必填 | `vignette_skew` | `FLOAT` | 0.05 ～ 2.0 |
| 必填 | `vignette_opacity` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `vignette_offset_x` | `INT` | -4096 ～ 4096 |
| 必填 | `vignette_offset_y` | `INT` | -4096 ～ 4096 |
| 必填 | `vignette_rotation_offset` | `FLOAT` | -180.0 ～ 180.0 |
| 必填 | `regions_json` | `STRING` | 文本 |
| 必填 | `show_canvas` | `BOOLEAN` | 布尔值 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-112"></a>

### FL Replace Color

工作流标识 `FL_ReplaceColor`　·　菜单 `🏵️Fill Nodes/Image`

![FL Replace Color · 接线图](art/node-112.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `source_color` | `STRING` | 文本 |
| 必填 | `target_color` | `STRING` | 文本 |
| 必填 | `tolerance` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `expand_pixels` | `INT` | 0 ～ 100 |
| 必填 | `contract_pixels` | `INT` | 0 ～ 100 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-113"></a>

### FL Save And Display Image

工作流标识 `FL_SaveAndDisplayImage`　·　菜单 `🏵️Fill Nodes/Image`

![FL Save And Display Image · 接线图](art/node-113.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `filename_prefix` | `STRING` | 文本 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |

可作为工作流执行终点。

<a name="node-114"></a>

### FL Save Images

工作流标识 `FL_SaveImages`　·　菜单 `🏵️Fill Nodes/Image`

![FL Save Images · 接线图](art/node-114.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `base_directory` | `STRING` | 文本 |
| 必填 | `folder_structure` | `STRING` | 文本 |
| 必填 | `file_name_template` | `STRING` | 文本 |
| 必填 | `start_index` | `INT` | 0 ～ 1000000 |
| 必填 | `auto_increment` | `BOOLEAN` | 布尔值 |
| 可选 | `metadata` | `STRING` | 文本 |
| 输出 1 | `STRING` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-115"></a>

### FL Save RGBA Animated WebP

工作流标识 `FL_SaveRGBAAnimatedWebP`　·　菜单 `🏵️Fill Nodes/Image`

![FL Save RGBA Animated WebP · 接线图](art/node-115.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images_rgb` | `IMAGE` | 图像批次 |
| 必填 | `images_alpha` | `IMAGE` | 图像批次 |
| 必填 | `filename_prefix` | `STRING` | 文本 |
| 必填 | `fps` | `FLOAT` | 0.01 ～ 1000.0 |
| 必填 | `lossless` | `BOOLEAN` | 布尔值 |
| 必填 | `quality` | `INT` | 0 ～ 100 |
| 必填 | `method` | `COMBO` | `default` / `fastest` / `slowest` |

可作为工作流执行终点。

<a name="node-116"></a>

### FL Save WebM

工作流标识 `FL_SaveWebM`　·　菜单 `🏵️Fill Nodes/Image`

![FL Save WebM · 接线图](art/node-116.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `directory` | `STRING` | 文本 |
| 必填 | `filename_prefix` | `STRING` | 文本 |
| 必填 | `fps` | `INT` | 1 ～ 60 |
| 必填 | `preserve_alpha` | `COMBO` | 下拉选项 |
| 必填 | `loop_count` | `INT` | 0 ～ 100 |
| 必填 | `quality` | `FLOAT` | 0.0 ～ 10.0 |
| 可选 | `metadata_comment` | `STRING` | 文本 |
| 输出 1 | `STRING` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-117"></a>

### FL Save WebP Image

工作流标识 `FL_SaveWebPImage(SaveImage)`　·　菜单 `🏵️Fill Nodes/Image`

![FL Save WebP Image · 接线图](art/node-117.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `filename_prefix` | `STRING` | 文本 |
| 必填 | `quality` | `INT` | 1 ～ 100 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |
| 输出 2 | `STRING` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-118"></a>

### FL Kartel Job Input

工作流标识 `FL_KartelJobInput`　·　菜单 `🏵️Fill Nodes/Kartel`

![FL Kartel Job Input · 接线图](art/node-118.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `job_id` | `STRING` | 文本 |
| 必填 | `user_id` | `STRING` | 文本 |
| 必填 | `user_email` | `STRING` | 文本 |
| 必填 | `app_name` | `STRING` | 文本 |
| 必填 | `callback_url` | `STRING` | 文本 |
| 必填 | `params_json` | `STRING` | 文本 |
| 输出 1 | `job_id` | `STRING` | 文本 |
| 输出 2 | `user_id` | `STRING` | 文本 |
| 输出 3 | `user_email` | `STRING` | 文本 |
| 输出 4 | `app_name` | `STRING` | 文本 |
| 输出 5 | `callback_url` | `STRING` | 文本 |
| 输出 6 | `string_1` | `STRING` | 文本 |
| 输出 7 | `string_2` | `STRING` | 文本 |
| 输出 8 | `string_3` | `STRING` | 文本 |
| 输出 9 | `string_4` | `STRING` | 文本 |
| 输出 10 | `int_1` | `INT` | 整数 |
| 输出 11 | `int_2` | `INT` | 整数 |
| 输出 12 | `int_3` | `INT` | 整数 |
| 输出 13 | `int_4` | `INT` | 整数 |
| 输出 14 | `float_1` | `FLOAT` | 浮点数 |
| 输出 15 | `float_2` | `FLOAT` | 浮点数 |
| 输出 16 | `float_3` | `FLOAT` | 浮点数 |
| 输出 17 | `float_4` | `FLOAT` | 浮点数 |
| 输出 18 | `bool_1` | `BOOLEAN` | 布尔值 |
| 输出 19 | `bool_2` | `BOOLEAN` | 布尔值 |
| 输出 20 | `bool_3` | `BOOLEAN` | 布尔值 |
| 输出 21 | `bool_4` | `BOOLEAN` | 布尔值 |
| 输出 22 | `image_1` | `IMAGE` | 图像批次 |
| 输出 23 | `image_2` | `IMAGE` | 图像批次 |
| 输出 24 | `image_3` | `IMAGE` | 图像批次 |
| 输出 25 | `image_4` | `IMAGE` | 图像批次 |

<a name="node-119"></a>

### FL Kartel Job Output

工作流标识 `FL_KartelJobOutput`　·　菜单 `🏵️Fill Nodes/Kartel`

![FL Kartel Job Output · 接线图](art/node-119.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `job_id` | `STRING` | 文本 |
| 必填 | `callback_url` | `STRING` | 文本 |
| 可选 | `user_id` | `STRING` | 文本 |
| 可选 | `user_email` | `STRING` | 文本 |
| 可选 | `app_name` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-120"></a>

### FL Context Window KSampler

工作流标识 `FL_KsamplerContextWindow`　·　菜单 `🏵️Fill Nodes/Ksamplers`

![FL Context Window KSampler · 接线图](art/node-120.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `negative` | `CONDITIONING` | 条件数据 |
| 必填 | `latent_image` | `LATENT` | 潜空间样本 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `context_length` | `INT` | 1 ～ 10000 |
| 必填 | `context_overlap` | `INT` | 0 ～ 10000 |
| 必填 | `context_schedule` | `COMBO` | 下拉选项 |
| 必填 | `context_stride` | `INT` | 1 ～ 10000 |
| 必填 | `fuse_method` | `COMBO` | 下拉选项 |
| 必填 | `temporal_unit` | `COMBO` | 下拉选项 |
| 必填 | `closed_loop` | `BOOLEAN` | 布尔值 |
| 必填 | `freenoise` | `BOOLEAN` | 布尔值 |
| 必填 | `causal_window_fix` | `BOOLEAN` | 布尔值 |
| 必填 | `temporal_dim` | `INT` | 0 ～ 5 |
| 必填 | `cond_retain_index_list` | `STRING` | 文本 |
| 必填 | `split_conds_to_windows` | `BOOLEAN` | 布尔值 |
| 可选 | `vae` | `VAE` | 图像编解码器 |
| 可选 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 3 | `negative` | `CONDITIONING` | 条件数据 |
| 输出 4 | `latent` | `LATENT` | 潜空间样本 |
| 输出 5 | `vae` | `VAE` | 图像编解码器 |
| 输出 6 | `image` | `IMAGE` | 图像批次 |
| 输出 7 | `debug_info` | `STRING` | 文本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-11.md)　·　[下一页](ports-13.md)
