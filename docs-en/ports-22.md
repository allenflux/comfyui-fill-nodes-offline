# Fill Nodes · Node reference

[Node index](nodes.md) · [Previous](ports-21.md) · [Next](ports-23.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `FL_VideoCombine` · Menu `🏵️Fill Nodes/Video`

![FL Video Combine · wiring diagram](../docs-cn/art/node-211.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `render_settings` | `STRING` | Text |
| Optional | `audio` | `AUDIO` | Audio |
| Output 1 | `filepath` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-212"></a>

### FL Video Crossfade

Workflow ID `FL_VideoCrossfade` · Menu `🏵️Fill Nodes/Video`

![FL Video Crossfade · wiring diagram](../docs-cn/art/node-212.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images_a` | `IMAGE` | Image batch |
| Required | `images_b` | `IMAGE` | Image batch |
| Required | `crossfade_frames` | `INT` | 1 to 1000 |
| Required | `blend_mode` | `COMBO` | `normal` / `multiply` / `screen` / `overlay` / `soft_light` / `add` / `subtract` |
| Required | `target_width` | `INT` | 64 to 4096 |
| Required | `target_height` | `INT` | 64 to 4096 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-213"></a>

### FL Video Cut Detector

Workflow ID `FL_VideoCut` · Menu `🏵️Fill Nodes/Video`

![FL Video Cut Detector · wiring diagram](../docs-cn/art/node-213.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `output_folder` | `STRING` | Text |
| Required | `fps` | `INT` | 1 to 120 |
| Required | `threshold` | `FLOAT` | 1.0 to 100.0 |
| Required | `min_scene_length` | `INT` | 2 to 1000 |
| Required | `output_quality` | `INT` | 1 to 100 |
| Required | `detection_method` | `COMBO` | Dropdown |
| Required | `max_workers` | `INT` | 1 to 16 |
| Required | `downsample_detection` | `BOOLEAN` | Boolean |
| Required | `use_gpu_acceleration` | `BOOLEAN` | Boolean |
| Output 1 | `video_paths` | `STRING` | Text |
| Output 2 | `output_folder` | `STRING` | Text |

<a name="node-214"></a>

### FL Video Picker

Workflow ID `FL_VideoPicker` · Menu `🏵️Fill Nodes/Video`

![FL Video Picker · wiring diagram](../docs-cn/art/node-214.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `x_slices` | `INT` | 1 to 8 |
| Required | `y_slices` | `INT` | 1 to 8 |
| Required | `frame_rate` | `FLOAT` | 1.0 to 120.0 |
| Required | `timeout_seconds` | `INT` | 30 to 3600 |
| Output 1 | `selected_videos` | `IMAGE` | List |
| Output 2 | `selection_info` | `STRING` | Text |
| Output 3 | `selected_indexes` | `STRING` | Text |

<a name="node-215"></a>

### FL Video Trim

Workflow ID `FL_VideoTrim` · Menu `🏵️Fill Nodes/Video`

![FL Video Trim · wiring diagram](../docs-cn/art/node-215.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `trim_start` | `INT` | 0 to 1000 |
| Required | `trim_end` | `INT` | 0 to 1000 |
| Output 1 | `trimmed_video` | `IMAGE` | Image batch |
| Output 2 | `start_frames` | `IMAGE` | Image batch |
| Output 3 | `end_frames` | `IMAGE` | Image batch |

<a name="node-216"></a>

### FL Animated Shape Patterns

Workflow ID `FL_AnimatedShapePatterns` · Menu `🏵️Fill Nodes/WIP`

![FL Animated Shape Patterns · wiring diagram](../docs-cn/art/node-216.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pattern_type` | `COMBO` | Dropdown |
| Required | `frame_count` | `INT` | 1 to 500 |
| Required | `frame_width` | `INT` | 64 to 4096 |
| Required | `frame_height` | `INT` | 64 to 4096 |
| Required | `shape` | `COMBO` | Dropdown |
| Required | `shape_size` | `INT` | 2 to 500 |
| Required | `shape_color` | `STRING` | Text |
| Required | `bg_color` | `STRING` | Text |
| Required | `count` | `INT` | 1 to 100 |
| Required | `speed` | `FLOAT` | 0.1 to 10.0 |
| Required | `amplitude` | `FLOAT` | 0.0 to 500.0 |
| Required | `frequency` | `FLOAT` | 0.1 to 10.0 |
| Optional | `blur_radius` | `FLOAT` | 0.0 to 50.0 |
| Optional | `trail_length` | `FLOAT` | 0.0 to 1.0 |
| Optional | `size_variation` | `FLOAT` | 0.0 to 1.0 |
| Optional | `rotation` | `FLOAT` | -360.0 to 360.0 |
| Optional | `phase_offset` | `FLOAT` | 0.0 to 6.28 |
| Optional | `intensity` | `FLOAT` | 0.01 to 10.0 |
| Optional | `border_width` | `INT` | 0 to 20 |
| Optional | `border_color` | `STRING` | Text |
| Optional | `seed` | `INT` | Integer |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |

<a name="node-217"></a>

### FL Fractal KSampler

Workflow ID `FL_FractalKSampler` · Menu `🏵️Fill Nodes/WIP`

![FL Fractal KSampler · wiring diagram](../docs-cn/art/node-217.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `vae` | `VAE` | VAE |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `negative` | `CONDITIONING` | Conditioning |
| Required | `seed` | `INT` | Integer |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `denoise` | `FLOAT` | 0.0 to 1.0 |
| Required | `scale_factor` | `FLOAT` | 1.1 to 2.0 |
| Required | `blend_factor` | `FLOAT` | 0.0 to 1.0 |
| Required | `fractal_levels` | `INT` | 1 to 5 |
| Optional | `latent_image` | `LATENT` | Latent samples |
| Output 1 | `LATENT` | `LATENT` | Latent samples |
| Output 2 | `VAE` | `VAE` | VAE |

<a name="node-218"></a>

### FL LTXV Masked IC-LoRA Guide

Workflow ID `FL_LTXVMaskedICLoRAGuide` · Menu `🏵️Fill Nodes/WIP`

![FL LTXV Masked IC-LoRA Guide · wiring diagram](../docs-cn/art/node-218.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `negative` | `CONDITIONING` | Conditioning |
| Required | `vae` | `VAE` | VAE |
| Required | `latent` | `LATENT` | Latent samples |
| Required | `image` | `IMAGE` | Image batch |
| Required | `frame_idx` | `INT` | -9999 to 9999 |
| Required | `guide_strength` | `FLOAT` | 0.0 to 1.0 |
| Required | `denoise_strength` | `FLOAT` | 0.0 to 1.0 |
| Required | `attention_strength` | `FLOAT` | 0.0 to 1.0 |
| Required | `mask_mode` | `COMBO` | Dropdown |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Required | `inpaint_preprocess` | `BOOLEAN` | Boolean |
| Required | `write_source_to_latent` | `BOOLEAN` | Boolean |
| Required | `latent_downscale_factor` | `FLOAT` | 1.0 to 10.0 |
| Required | `crop` | `COMBO` | Dropdown |
| Required | `use_tiled_encode` | `BOOLEAN` | Boolean |
| Required | `tile_size` | `INT` | 64 to 1024 |
| Required | `tile_overlap` | `INT` | 16 to 512 |
| Optional | `mask` | `MASK` | Mask |
| Output 1 | `positive` | `CONDITIONING` | Conditioning |
| Output 2 | `negative` | `CONDITIONING` | Conditioning |
| Output 3 | `latent` | `LATENT` | Latent samples |

<a name="node-219"></a>

### FL Qwen Image Edit with Strength

Workflow ID `FL_QwenImageEditStrength` · Menu `🏵️Fill Nodes/WIP`

![FL Qwen Image Edit with Strength · wiring diagram](../docs-cn/art/node-219.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `clip` | `CLIP` | Text encoder |
| Required | `prompt` | `STRING` | Text |
| Required | `interpolation_method` | `COMBO` | Dropdown |
| Optional | `vae` | `VAE` | VAE |
| Optional | `image1` | `IMAGE` | Image batch |
| Optional | `image1_strength` | `FLOAT` | -10.0 to 10.0 |
| Optional | `image2` | `IMAGE` | Image batch |
| Optional | `image2_strength` | `FLOAT` | -10.0 to 10.0 |
| Optional | `image3` | `IMAGE` | Image batch |
| Optional | `image3_strength` | `FLOAT` | -10.0 to 10.0 |
| Output 1 | `CONDITIONING` | `CONDITIONING` | Conditioning |

<a name="node-220"></a>

### FL Time Line

Workflow ID `FL_TimeLine` · Menu `🏵️Fill Nodes/WIP`

![FL Time Line · wiring diagram](../docs-cn/art/node-220.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `timeline_data` | `STRING` | Text |
| Optional | `ipadapter_preset` | `COMBO` | Dropdown |
| Optional | `video_width` | `INT` | 64 to 2048 |
| Optional | `video_height` | `INT` | 64 to 2048 |
| Optional | `interpolation_mode` | `COMBO` | Dropdown |
| Optional | `number_animation_frames` | `INT` | 1 to 1000 |
| Optional | `frames_per_second` | `INT` | 1 to 60 |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |

[Node index](nodes.md) · [Previous](ports-21.md) · [Next](ports-23.md)
