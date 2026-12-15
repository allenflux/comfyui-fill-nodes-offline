# Fill Nodes · Node reference

[Node index](nodes.md) · [Previous](ports-12.md) · [Next](ports-14.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FL KSampler Basic](#node-121) | `FL_KsamplerBasic` | 9 / 3 | `MODEL` · `CONDITIONING` · `LATENT` … |
| [FL KSampler Plus](#node-122) | `FL_KsamplerPlus` | 15 / 3 | `MODEL` · `CONDITIONING` · `LATENT` … |
| [FL KSampler Plus V2](#node-123) | `FL_KsamplerPlusV2` | 17 / 3 | `MODEL` · `CONDITIONING` · `LATENT` … |
| [FL KSampler SEG](#node-124) | `FL_KsamplerSEG` | 12 / 0 | `LATENT` |
| [FL KSampler SEG Advanced](#node-125) | `FL_KsamplerSEGAdvanced` | 15 / 0 | `LATENT` |
| [FL KSampler SEG Captioner](#node-126) | `FL_KsamplerSEG_Captioner` | 12 / 1 | `SEG_REGIONS` · `IMAGE` |
| [FL KSampler SEG Encoder](#node-127) | `FL_KsamplerSEG_Encoder` | 4 / 0 | `SEG_REGIONS` |
| [FL KSampler SEG Regions](#node-128) | `FL_KsamplerSEG_Regions` | 10 / 7 | `SEG_REGIONS` · `IMAGE` · `INT` |
| [FL KSampler Settings](#node-129) | `FL_KsamplerSettings` | 2 / 9 | `INT` · `FLOAT` · `COMBO` |
| [FL KSampler Sigma](#node-130) | `FL_KsamplerSigma` | 11 / 3 | `MODEL` · `CONDITIONING` · `LATENT` … |

<a name="node-121"></a>

### FL KSampler Basic

Workflow ID `FL_KsamplerBasic` · Menu `🏵️Fill Nodes/Ksamplers`

![FL KSampler Basic · wiring diagram](../docs-cn/art/node-121.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `negative` | `CONDITIONING` | Conditioning |
| Required | `seed` | `INT` | Integer |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `denoise` | `FLOAT` | 0.0 to 1.0 |
| Optional | `latent_image` | `LATENT` | Latent samples |
| Optional | `vae` | `VAE` | VAE |
| Optional | `image` | `IMAGE` | Image batch |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `positive` | `CONDITIONING` | Conditioning |
| Output 3 | `negative` | `CONDITIONING` | Conditioning |
| Output 4 | `latent` | `LATENT` | Latent samples |
| Output 5 | `vae` | `VAE` | VAE |
| Output 6 | `image` | `IMAGE` | Image batch |

<a name="node-122"></a>

### FL KSampler Plus

Workflow ID `FL_KsamplerPlus` · Menu `🏵️Fill Nodes/Ksamplers`

![FL KSampler Plus · wiring diagram](../docs-cn/art/node-122.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `negative` | `CONDITIONING` | Conditioning |
| Required | `seed` | `INT` | Integer |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `denoise` | `FLOAT` | 0.0 to 1.0 |
| Required | `input_type` | `COMBO` | Dropdown |
| Required | `x_slices` | `INT` | 1 to 8 |
| Required | `y_slices` | `INT` | 1 to 8 |
| Required | `overlap` | `FLOAT` | 0.0 to 0.9 |
| Required | `batch_size` | `INT` | 1 to 64 |
| Required | `use_sliced_conditioning` | `BOOLEAN` | Boolean |
| Optional | `latent_image` | `LATENT` | Latent samples |
| Optional | `vae` | `VAE` | VAE |
| Optional | `image` | `IMAGE` | Image batch |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `positive` | `CONDITIONING` | Conditioning |
| Output 3 | `negative` | `CONDITIONING` | Conditioning |
| Output 4 | `latent` | `LATENT` | Latent samples |
| Output 5 | `vae` | `VAE` | VAE |
| Output 6 | `image` | `IMAGE` | Image batch |

<a name="node-123"></a>

### FL KSampler Plus V2

Workflow ID `FL_KsamplerPlusV2` · Menu `🏵️Fill Nodes/Ksamplers`

![FL KSampler Plus V2 · wiring diagram](../docs-cn/art/node-123.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `negative` | `CONDITIONING` | Conditioning |
| Required | `seed` | `INT` | Integer |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `denoise` | `FLOAT` | 0.0 to 1.0 |
| Required | `input_type` | `COMBO` | Dropdown |
| Required | `x_slices` | `INT` | 1 to 8 |
| Required | `y_slices` | `INT` | 1 to 8 |
| Required | `overlap` | `FLOAT` | 0.0 to 0.9 |
| Required | `batch_size` | `INT` | 1 to 64 |
| Required | `use_sliced_conditioning` | `BOOLEAN` | Boolean |
| Required | `conditioning_strength` | `FLOAT` | 0.1 to 5.0 |
| Required | `debug_mode` | `BOOLEAN` | Boolean |
| Optional | `latent_image` | `LATENT` | Latent samples |
| Optional | `vae` | `VAE` | VAE |
| Optional | `image` | `IMAGE` | Image batch |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `positive` | `CONDITIONING` | Conditioning |
| Output 3 | `negative` | `CONDITIONING` | Conditioning |
| Output 4 | `latent` | `LATENT` | Latent samples |
| Output 5 | `vae` | `VAE` | VAE |
| Output 6 | `image` | `IMAGE` | Image batch |
| Output 7 | `debug_info` | `STRING` | Text |

<a name="node-124"></a>

### FL KSampler SEG

Workflow ID `FL_KsamplerSEG` · Menu `🏵️Fill Nodes/Ksamplers`

![FL KSampler SEG · wiring diagram](../docs-cn/art/node-124.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `regions` | `SEG_REGIONS` | — |
| Required | `latent_image` | `LATENT` | Latent samples |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `negative` | `CONDITIONING` | Conditioning |
| Required | `seed` | `INT` | Integer |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `denoise` | `FLOAT` | 0.0 to 1.0 |
| Required | `cascade_start_corner` | `COMBO` | Dropdown |
| Output 1 | `latent` | `LATENT` | Latent samples |

<a name="node-125"></a>

### FL KSampler SEG Advanced

Workflow ID `FL_KsamplerSEGAdvanced` · Menu `🏵️Fill Nodes/Ksamplers`

![FL KSampler SEG Advanced · wiring diagram](../docs-cn/art/node-125.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `regions` | `SEG_REGIONS` | — |
| Required | `latent_image` | `LATENT` | Latent samples |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `negative` | `CONDITIONING` | Conditioning |
| Required | `add_noise` | `COMBO` | Dropdown |
| Required | `noise_seed` | `INT` | Integer |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `start_at_step` | `INT` | 0 to 10000 |
| Required | `end_at_step` | `INT` | 0 to 10000 |
| Required | `return_with_leftover_noise` | `COMBO` | Dropdown |
| Required | `cascade_start_corner` | `COMBO` | Dropdown |
| Output 1 | `latent` | `LATENT` | Latent samples |

<a name="node-126"></a>

### FL KSampler SEG Captioner

Workflow ID `FL_KsamplerSEG_Captioner` · Menu `🏵️Fill Nodes/Ksamplers`

![FL KSampler SEG Captioner · wiring diagram](../docs-cn/art/node-126.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `regions` | `SEG_REGIONS` | — |
| Required | `source_image` | `IMAGE` | Image batch |
| Required | `api_key` | `STRING` | Text |
| Required | `model` | `COMBO` | Dropdown |
| Required | `prompt_template` | `STRING` | Text |
| Required | `prefix` | `STRING` | Text |
| Required | `suffix` | `STRING` | Text |
| Required | `max_tokens` | `INT` | 10 to 200 |
| Required | `parallel_requests` | `INT` | 1 to 10 |
| Required | `default_negative_prompt` | `STRING` | Text |
| Required | `caption_first_frame_only` | `BOOLEAN` | Boolean |
| Required | `show_preview` | `BOOLEAN` | Boolean |
| Optional | `custom_model` | `STRING` | Text |
| Output 1 | `regions` | `SEG_REGIONS` | — |
| Output 2 | `preview_image` | `IMAGE` | Image batch |

<a name="node-127"></a>

### FL KSampler SEG Encoder

Workflow ID `FL_KsamplerSEG_Encoder` · Menu `🏵️Fill Nodes/Ksamplers`

![FL KSampler SEG Encoder · wiring diagram](../docs-cn/art/node-127.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `regions` | `SEG_REGIONS` | — |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `default_positive` | `STRING` | Text |
| Required | `default_negative` | `STRING` | Text |
| Output 1 | `regions` | `SEG_REGIONS` | — |

<a name="node-128"></a>

### FL KSampler SEG Regions

Workflow ID `FL_KsamplerSEG_Regions` · Menu `🏵️Fill Nodes/Ksamplers`

![FL KSampler SEG Regions · wiring diagram](../docs-cn/art/node-128.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `num_regions` | `INT` | 4 to 64 |
| Required | `relaxation_iterations` | `INT` | 0 to 8 |
| Required | `region_overlap_factor` | `FLOAT` | 0.0 to 0.5 |
| Required | `edge_softness` | `FLOAT` | 0.0 to 0.5 |
| Required | `context_padding_factor` | `FLOAT` | 0.0 to 1.0 |
| Required | `safe_zone_feather_px` | `FLOAT` | 0.0 to 32.0 |
| Required | `downscale_ratio` | `INT` | 1 to 16 |
| Required | `seed` | `INT` | Integer |
| Required | `show_preview` | `BOOLEAN` | Boolean |
| Required | `preview_mode` | `COMBO` | Dropdown |
| Optional | `image` | `IMAGE` | Image batch |
| Optional | `latent` | `LATENT` | Latent samples |
| Optional | `safe_zone_mask` | `MASK` | Mask |
| Optional | `margin_mode` | `COMBO` | Dropdown |
| Optional | `overlap_width_px` | `INT` | 0 to 4096 |
| Optional | `feather_width_px` | `INT` | 0 to 2048 |
| Optional | `context_padding_px` | `INT` | 0 to 4096 |
| Output 1 | `regions` | `SEG_REGIONS` | — |
| Output 2 | `preview_image` | `IMAGE` | Image batch |
| Output 3 | `effective_count` | `INT` | Integer |

<a name="node-129"></a>

### FL KSampler Settings

Workflow ID `FL_KsamplerSettings` · Menu `🏵️Fill Nodes/Ksamplers`

![FL KSampler Settings · wiring diagram](../docs-cn/art/node-129.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `Aspect_Ratio` | `COMBO` | Dropdown |
| Required | `rotation` | `COMBO` | Dropdown |
| Optional | `batch` | `INT` | 1 to 10000 |
| Optional | `Pass_1_steps` | `INT` | 1 to 10000 |
| Optional | `Pass_2_steps` | `INT` | 1 to 10000 |
| Optional | `Pass_1_CFG` | `FLOAT` | -10.0 to 100.0 |
| Optional | `Pass_2_CFG` | `FLOAT` | -10.0 to 100.0 |
| Optional | `Pass_2_denoise` | `FLOAT` | -10.0 to 100.0 |
| Optional | `scale_factor` | `FLOAT` | 1.0 to 10.0 |
| Optional | `sampler` | `COMBO` | Dropdown |
| Optional | `scheduler` | `COMBO` | Dropdown |
| Output 1 | `WIDTH` | `INT` | Integer |
| Output 2 | `HEIGHT` | `INT` | Integer |
| Output 3 | `BATCH_SIZE` | `INT` | Integer |
| Output 4 | `Pass_1_steps` | `INT` | Integer |
| Output 5 | `Pass_2_steps` | `INT` | Integer |
| Output 6 | `Pass_1_CFG` | `FLOAT` | Float |
| Output 7 | `Pass_2_CFG` | `FLOAT` | Float |
| Output 8 | `Pass_2_denoise` | `FLOAT` | Float |
| Output 9 | `SCALE` | `FLOAT` | Float |
| Output 10 | `SAMPLER` | `COMBO` | Dropdown |
| Output 11 | `SCHEDULER` | `COMBO` | Dropdown |

<a name="node-130"></a>

### FL KSampler Sigma

Workflow ID `FL_KsamplerSigma` · Menu `🏵️Fill Nodes/Ksamplers`

![FL KSampler Sigma · wiring diagram](../docs-cn/art/node-130.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `negative` | `CONDITIONING` | Conditioning |
| Required | `seed` | `INT` | Integer |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `denoise` | `FLOAT` | 0.0 to 1.0 |
| Required | `sigma_max_hint` | `FLOAT` | 0.001 to 1000.0 |
| Required | `sigma_min_hint` | `FLOAT` | 0.0 to 1000.0 |
| Required | `schedule_curve` | `STRING` | Text |
| Optional | `latent_image` | `LATENT` | Latent samples |
| Optional | `vae` | `VAE` | VAE |
| Optional | `image` | `IMAGE` | Image batch |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `positive` | `CONDITIONING` | Conditioning |
| Output 3 | `negative` | `CONDITIONING` | Conditioning |
| Output 4 | `latent` | `LATENT` | Latent samples |
| Output 5 | `vae` | `VAE` | VAE |
| Output 6 | `image` | `IMAGE` | Image batch |
| Output 7 | `sigmas` | `SIGMAS` | Sigma schedule |

[Node index](nodes.md) · [Previous](ports-12.md) · [Next](ports-14.md)
