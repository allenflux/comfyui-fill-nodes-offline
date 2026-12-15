# Fill Nodes · Node reference

[Node index](nodes.md) · [Previous](ports-22.md) · [Next](ports-24.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FL Wan First Frame Last Frame](#node-221) | `FL_WanFirstLastFrameToVideo` | 11 / 8 | `CONDITIONING` · `LATENT` |
| [FL Wan Vace To Video Multi Reference](#node-222) | `FL_WanVaceToVideoMultiRef` | 9 / 3 | `CONDITIONING` · `LATENT` · `INT` |
| [FL Wan Video Blender](#node-223) | `FL_WanVideoBlender` | 3 / 0 | `IMAGE` |
| [FL Wan Video Blender 3-Way](#node-224) | `FL_WanVideoBlender3Way` | 4 / 0 | `IMAGE` |
| [FL Wan Video Continuation Blender](#node-225) | `FL_WanVideoContinuationBlender` | 4 / 0 | `IMAGE` |
| [FL Wan Video Continue](#node-226) | `FL_WanVideoContinue` | 4 / 5 | `IMAGE` · `MASK` |
| [FL Workflow Agent](#node-227) | `FL_WF_Agent` | 4 / 1 | Output node |
| [FL Z-Image ControlNet Patch Loader](#node-228) | `FL_ZImageControlNetPatch` | 2 / 3 | `MODEL_PATCH` |
| [FL Batch Align](#node-229) | `FL_BatchAlign` | 4 / 0 | `MODEL` |
| [FL Color Picker](#node-230) | `FL_ColorPicker` | 1 / 0 | `STRING` |

<a name="node-221"></a>

### FL Wan First Frame Last Frame

Workflow ID `FL_WanFirstLastFrameToVideo` · Menu `🏵️Fill Nodes/WIP`

![FL Wan First Frame Last Frame · wiring diagram](../docs-cn/art/node-221.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `negative` | `CONDITIONING` | Conditioning |
| Required | `vae` | `VAE` | VAE |
| Required | `width` | `INT` | 16 to 8192 |
| Required | `height` | `INT` | 16 to 8192 |
| Required | `length` | `INT` | 1 to 8192 |
| Required | `batch_size` | `INT` | 1 to 4096 |
| Required | `keyframe_start_position` | `FLOAT` | 0.0 to 1.0 |
| Required | `keyframe_end_position` | `FLOAT` | 0.0 to 1.0 |
| Required | `interpolation_curve` | `COMBO` | Dropdown |
| Required | `temporal_buffer` | `INT` | 0 to 10 |
| Optional | `clip_vision_start_image` | `CLIP_VISION_OUTPUT` | — |
| Optional | `clip_vision_end_image` | `CLIP_VISION_OUTPUT` | — |
| Optional | `start_image` | `IMAGE` | Image batch |
| Optional | `end_image` | `IMAGE` | Image batch |
| Optional | `interpolation_mask` | `MASK` | Mask |
| Optional | `mask_feather` | `FLOAT` | 0.0 to 1.0 |
| Optional | `mask_invert` | `BOOLEAN` | Boolean |
| Optional | `regional_blending` | `BOOLEAN` | Boolean |
| Output 1 | `positive` | `CONDITIONING` | Conditioning |
| Output 2 | `negative` | `CONDITIONING` | Conditioning |
| Output 3 | `latent` | `LATENT` | Latent samples |

<a name="node-222"></a>

### FL Wan Vace To Video Multi Reference

Workflow ID `FL_WanVaceToVideoMultiRef` · Menu `🏵️Fill Nodes/WIP`

![FL Wan Vace To Video Multi Reference · wiring diagram](../docs-cn/art/node-222.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `negative` | `CONDITIONING` | Conditioning |
| Required | `vae` | `VAE` | VAE |
| Required | `width` | `INT` | 16 to 16384 |
| Required | `height` | `INT` | 16 to 16384 |
| Required | `length` | `INT` | 1 to 16384 |
| Required | `batch_size` | `INT` | 1 to 4096 |
| Required | `strength` | `FLOAT` | 0.0 to 1000.0 |
| Required | `max_reference_frames` | `INT` | 1 to 100 |
| Optional | `control_video` | `IMAGE` | Image batch |
| Optional | `control_masks` | `MASK` | Mask |
| Optional | `reference_video` | `IMAGE` | Image batch |
| Output 1 | `positive` | `CONDITIONING` | Conditioning |
| Output 2 | `negative` | `CONDITIONING` | Conditioning |
| Output 3 | `latent` | `LATENT` | Latent samples |
| Output 4 | `trim_latent` | `INT` | Integer |

<a name="node-223"></a>

### FL Wan Video Blender

Workflow ID `FL_WanVideoBlender` · Menu `🏵️Fill Nodes/WIP`

![FL Wan Video Blender · wiring diagram](../docs-cn/art/node-223.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `overlap_frames` | `INT` | 1 to 1000 |
| Required | `video_1` | `IMAGE` | Image batch |
| Required | `video_2` | `IMAGE` | Image batch |
| Output 1 | `blended_video_frames` | `IMAGE` | Image batch |

<a name="node-224"></a>

### FL Wan Video Blender 3-Way

Workflow ID `FL_WanVideoBlender3Way` · Menu `🏵️Fill Nodes/WIP`

![FL Wan Video Blender 3-Way · wiring diagram](../docs-cn/art/node-224.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `overlap_frames` | `INT` | 1 to 1000 |
| Required | `video_1` | `IMAGE` | Image batch |
| Required | `video_2` | `IMAGE` | Image batch |
| Required | `video_3` | `IMAGE` | Image batch |
| Output 1 | `blended_video_frames` | `IMAGE` | Image batch |

<a name="node-225"></a>

### FL Wan Video Continuation Blender

Workflow ID `FL_WanVideoContinuationBlender` · Menu `🏵️Fill Nodes/WIP`

![FL Wan Video Continuation Blender · wiring diagram](../docs-cn/art/node-225.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `overlap_frames` | `INT` | 1 to 50 |
| Required | `video_1` | `IMAGE` | Image batch |
| Required | `continuation_video` | `IMAGE` | Image batch |
| Required | `video_2` | `IMAGE` | Image batch |
| Output 1 | `blended_video_frames` | `IMAGE` | Image batch |

<a name="node-226"></a>

### FL Wan Video Continue

Workflow ID `FL_WanVideoContinue` · Menu `🏵️Fill Nodes/WIP`

![FL Wan Video Continue · wiring diagram](../docs-cn/art/node-226.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `input_video_frames` | `IMAGE` | Image batch |
| Required | `total_output_frames` | `INT` | 1 to 10000 |
| Required | `overlap_frames` | `INT` | 1 to 50 |
| Required | `empty_frame_fill_level` | `FLOAT` | 0.0 to 1.0 |
| Optional | `end_video_frames` | `IMAGE` | Image batch |
| Optional | `control_images` | `IMAGE` | Image batch |
| Optional | `inpaint_mask` | `MASK` | Mask |
| Optional | `how_to_use_control_images` | `COMBO` | Dropdown |
| Optional | `how_to_use_inpaint_masks` | `COMBO` | Dropdown |
| Output 1 | `continuation_video_frames` | `IMAGE` | Image batch |
| Output 2 | `continuation_frame_masks` | `MASK` | Mask |

<a name="node-227"></a>

### FL Workflow Agent

Workflow ID `FL_WF_Agent` · Menu `🏵️Fill Nodes/WIP`

![FL Workflow Agent · wiring diagram](../docs-cn/art/node-227.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `event` | `COMBO` | Dropdown |
| Required | `code_prompt` | `STRING` | Text |
| Required | `api_key` | `STRING` | Text |
| Required | `javascript` | `STRING` | Text |
| Optional | `scan_nodes` | `BOOLEAN` | Boolean |

This node can serve as a workflow output.

<a name="node-228"></a>

### FL Z-Image ControlNet Patch Loader

Workflow ID `FL_ZImageControlNetPatch` · Menu `🏵️Fill Nodes/WIP`

![FL Z-Image ControlNet Patch Loader · wiring diagram](../docs-cn/art/node-228.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `name` | `COMBO` | Dropdown |
| Required | `auto_config` | `BOOLEAN` | Boolean |
| Optional | `n_control_layers` | `INT` | 1 to 30 |
| Optional | `additional_in_dim` | `INT` | 0 to 64 |
| Optional | `refiner_control` | `BOOLEAN` | Boolean |
| Output 1 | `MODEL_PATCH` | `MODEL_PATCH` | — |

<a name="node-229"></a>

### FL Batch Align

Workflow ID `FL_BatchAlign` · Menu `🏵️Fill Nodes/experiments`

![FL Batch Align · wiring diagram](../docs-cn/art/node-229.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `share_norm` | `COMBO` | Dropdown |
| Required | `share_attn` | `COMBO` | Dropdown |
| Required | `scale` | `FLOAT` | -2 to 2 |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |

<a name="node-230"></a>

### FL Color Picker

Workflow ID `FL_ColorPicker` · Menu `🏵️Fill Nodes/experiments`

![FL Color Picker · wiring diagram](../docs-cn/art/node-230.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `selected_color` | `STRING` | Text |
| Output 1 | `STRING` | `STRING` | Text |

[Node index](nodes.md) · [Previous](ports-22.md) · [Next](ports-24.md)
