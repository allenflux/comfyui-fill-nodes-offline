# Fill Nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-21.md)　·　[下一页](ports-23.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [FL Video Combine](#node-211) | `FL_VideoCombine` | 2 / 1 | `STRING` |
| [FL Video Crossfade](#node-212) | `FL_VideoCrossfade` | 6 / 0 | `IMAGE` |
| [FL Video Cut Detector](#node-213) | `FL_VideoCut` | 10 / 0 | `STRING` |
| [FL Video Picker](#node-214) | `FL_VideoPicker` | 5 / 0 | `IMAGE` · `STRING` |
| [FL Video Trim](#node-215) | `FL_VideoTrim` | 3 / 0 | `IMAGE` |
| [FL Animated Shape Patterns](#node-216) | `FL_AnimatedShapePatterns` | 12 / 9 | `IMAGE` · `MASK` |
| [FL Fractal KSampler](#node-217) | `FL_FractalKSampler` | 13 / 1 | `LATENT` · `VAE` |
| [FL LTXV Masked IC-LoRA Guide](#node-218) | `FL_LTXVMaskedICLoRAGuide` | 18 / 1 | `CONDITIONING` · `LATENT` |
| [FL Qwen Image Edit with Strength](#node-219) | `FL_QwenImageEditStrength` | 3 / 7 | `CONDITIONING` |
| [FL Time Line](#node-220) | `FL_TimeLine` | 2 / 6 | `MODEL` |

<a name="node-211"></a>

### FL Video Combine

工作流标识 `FL_VideoCombine`　·　菜单 `🏵️Fill Nodes/Video`

![FL Video Combine · 接线图](art/node-211.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `render_settings` | `STRING` | 文本 |
| 可选 | `audio` | `AUDIO` | 音频 |
| 输出 1 | `filepath` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-212"></a>

### FL Video Crossfade

工作流标识 `FL_VideoCrossfade`　·　菜单 `🏵️Fill Nodes/Video`

![FL Video Crossfade · 接线图](art/node-212.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images_a` | `IMAGE` | 图像批次 |
| 必填 | `images_b` | `IMAGE` | 图像批次 |
| 必填 | `crossfade_frames` | `INT` | 1 ～ 1000 |
| 必填 | `blend_mode` | `COMBO` | `normal` / `multiply` / `screen` / `overlay` / `soft_light` / `add` / `subtract` |
| 必填 | `target_width` | `INT` | 64 ～ 4096 |
| 必填 | `target_height` | `INT` | 64 ～ 4096 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-213"></a>

### FL Video Cut Detector

工作流标识 `FL_VideoCut`　·　菜单 `🏵️Fill Nodes/Video`

![FL Video Cut Detector · 接线图](art/node-213.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `output_folder` | `STRING` | 文本 |
| 必填 | `fps` | `INT` | 1 ～ 120 |
| 必填 | `threshold` | `FLOAT` | 1.0 ～ 100.0 |
| 必填 | `min_scene_length` | `INT` | 2 ～ 1000 |
| 必填 | `output_quality` | `INT` | 1 ～ 100 |
| 必填 | `detection_method` | `COMBO` | 下拉选项 |
| 必填 | `max_workers` | `INT` | 1 ～ 16 |
| 必填 | `downsample_detection` | `BOOLEAN` | 布尔值 |
| 必填 | `use_gpu_acceleration` | `BOOLEAN` | 布尔值 |
| 输出 1 | `video_paths` | `STRING` | 文本 |
| 输出 2 | `output_folder` | `STRING` | 文本 |

<a name="node-214"></a>

### FL Video Picker

工作流标识 `FL_VideoPicker`　·　菜单 `🏵️Fill Nodes/Video`

![FL Video Picker · 接线图](art/node-214.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `x_slices` | `INT` | 1 ～ 8 |
| 必填 | `y_slices` | `INT` | 1 ～ 8 |
| 必填 | `frame_rate` | `FLOAT` | 1.0 ～ 120.0 |
| 必填 | `timeout_seconds` | `INT` | 30 ～ 3600 |
| 输出 1 | `selected_videos` | `IMAGE` | 列表 |
| 输出 2 | `selection_info` | `STRING` | 文本 |
| 输出 3 | `selected_indexes` | `STRING` | 文本 |

<a name="node-215"></a>

### FL Video Trim

工作流标识 `FL_VideoTrim`　·　菜单 `🏵️Fill Nodes/Video`

![FL Video Trim · 接线图](art/node-215.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `trim_start` | `INT` | 0 ～ 1000 |
| 必填 | `trim_end` | `INT` | 0 ～ 1000 |
| 输出 1 | `trimmed_video` | `IMAGE` | 图像批次 |
| 输出 2 | `start_frames` | `IMAGE` | 图像批次 |
| 输出 3 | `end_frames` | `IMAGE` | 图像批次 |

<a name="node-216"></a>

### FL Animated Shape Patterns

工作流标识 `FL_AnimatedShapePatterns`　·　菜单 `🏵️Fill Nodes/WIP`

![FL Animated Shape Patterns · 接线图](art/node-216.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pattern_type` | `COMBO` | 下拉选项 |
| 必填 | `frame_count` | `INT` | 1 ～ 500 |
| 必填 | `frame_width` | `INT` | 64 ～ 4096 |
| 必填 | `frame_height` | `INT` | 64 ～ 4096 |
| 必填 | `shape` | `COMBO` | 下拉选项 |
| 必填 | `shape_size` | `INT` | 2 ～ 500 |
| 必填 | `shape_color` | `STRING` | 文本 |
| 必填 | `bg_color` | `STRING` | 文本 |
| 必填 | `count` | `INT` | 1 ～ 100 |
| 必填 | `speed` | `FLOAT` | 0.1 ～ 10.0 |
| 必填 | `amplitude` | `FLOAT` | 0.0 ～ 500.0 |
| 必填 | `frequency` | `FLOAT` | 0.1 ～ 10.0 |
| 可选 | `blur_radius` | `FLOAT` | 0.0 ～ 50.0 |
| 可选 | `trail_length` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `size_variation` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `rotation` | `FLOAT` | -360.0 ～ 360.0 |
| 可选 | `phase_offset` | `FLOAT` | 0.0 ～ 6.28 |
| 可选 | `intensity` | `FLOAT` | 0.01 ～ 10.0 |
| 可选 | `border_width` | `INT` | 0 ～ 20 |
| 可选 | `border_color` | `STRING` | 文本 |
| 可选 | `seed` | `INT` | 整数 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |

<a name="node-217"></a>

### FL Fractal KSampler

工作流标识 `FL_FractalKSampler`　·　菜单 `🏵️Fill Nodes/WIP`

![FL Fractal KSampler · 接线图](art/node-217.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `vae` | `VAE` | 图像编解码器 |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `negative` | `CONDITIONING` | 条件数据 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `scale_factor` | `FLOAT` | 1.1 ～ 2.0 |
| 必填 | `blend_factor` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `fractal_levels` | `INT` | 1 ～ 5 |
| 可选 | `latent_image` | `LATENT` | 潜空间样本 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |
| 输出 2 | `VAE` | `VAE` | 图像编解码器 |

<a name="node-218"></a>

### FL LTXV Masked IC-LoRA Guide

工作流标识 `FL_LTXVMaskedICLoRAGuide`　·　菜单 `🏵️Fill Nodes/WIP`

![FL LTXV Masked IC-LoRA Guide · 接线图](art/node-218.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `negative` | `CONDITIONING` | 条件数据 |
| 必填 | `vae` | `VAE` | 图像编解码器 |
| 必填 | `latent` | `LATENT` | 潜空间样本 |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `frame_idx` | `INT` | -9999 ～ 9999 |
| 必填 | `guide_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `denoise_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `attention_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `mask_mode` | `COMBO` | 下拉选项 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 必填 | `inpaint_preprocess` | `BOOLEAN` | 布尔值 |
| 必填 | `write_source_to_latent` | `BOOLEAN` | 布尔值 |
| 必填 | `latent_downscale_factor` | `FLOAT` | 1.0 ～ 10.0 |
| 必填 | `crop` | `COMBO` | 下拉选项 |
| 必填 | `use_tiled_encode` | `BOOLEAN` | 布尔值 |
| 必填 | `tile_size` | `INT` | 64 ～ 1024 |
| 必填 | `tile_overlap` | `INT` | 16 ～ 512 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 2 | `negative` | `CONDITIONING` | 条件数据 |
| 输出 3 | `latent` | `LATENT` | 潜空间样本 |

<a name="node-219"></a>

### FL Qwen Image Edit with Strength

工作流标识 `FL_QwenImageEditStrength`　·　菜单 `🏵️Fill Nodes/WIP`

![FL Qwen Image Edit with Strength · 接线图](art/node-219.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `interpolation_method` | `COMBO` | 下拉选项 |
| 可选 | `vae` | `VAE` | 图像编解码器 |
| 可选 | `image1` | `IMAGE` | 图像批次 |
| 可选 | `image1_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 可选 | `image2` | `IMAGE` | 图像批次 |
| 可选 | `image2_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 可选 | `image3` | `IMAGE` | 图像批次 |
| 可选 | `image3_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 输出 1 | `CONDITIONING` | `CONDITIONING` | 条件数据 |

<a name="node-220"></a>

### FL Time Line

工作流标识 `FL_TimeLine`　·　菜单 `🏵️Fill Nodes/WIP`

![FL Time Line · 接线图](art/node-220.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `timeline_data` | `STRING` | 文本 |
| 可选 | `ipadapter_preset` | `COMBO` | 下拉选项 |
| 可选 | `video_width` | `INT` | 64 ～ 2048 |
| 可选 | `video_height` | `INT` | 64 ～ 2048 |
| 可选 | `interpolation_mode` | `COMBO` | 下拉选项 |
| 可选 | `number_animation_frames` | `INT` | 1 ～ 1000 |
| 可选 | `frames_per_second` | `INT` | 1 ～ 60 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-21.md)　·　[下一页](ports-23.md)
