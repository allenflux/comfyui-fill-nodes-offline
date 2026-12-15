# Fill Nodes · Node reference

[Node index](nodes.md) · [Next](ports-02.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FL Krea Reference](#node-1) | `FL_KreaReference` | 9 / 0 | `FL_KREA_REFERENCE` |
| [FL Krea Reference Guider](#node-2) | `FL_KreaReferenceGuider` | 4 / 3 | `GUIDER` · `MODEL` · `CONDITIONING` |
| [FL KSampler SEG Krea](#node-3) | `FL_KsamplerSEG_Krea` | 7 / 0 | `MODEL` · `SEG_REGIONS` · `CONDITIONING` |
| [FL Layered Parallax](#node-4) | `FL_LayeredParallax` | 9 / 11 | `IMAGE` |
| [FL Parallax Depth Sources](#node-5) | `FL_ParallaxDepthSources` | 2 / 0 | `IMAGE` |
| [FL Parallax Layer](#node-6) | `FL_ParallaxLayer` | 6 / 1 | `FL_PARALLAX_LAYER` · `IMAGE` |
| [FL Parallax Stack From RGBA Batch](#node-7) | `FL_ParallaxStackFromBatch` | 3 / 0 | `FL_PARALLAX_STACK` |
| [FL Image Layer Planner](#node-8) | `FL_PosterLayerPlanner` | 5 / 2 | `FL_POSTER_LAYER_PLAN` · `STRING` |
| [FL Poster Layers](#node-9) | `FL_PosterLayers` | 11 / 0 | `FL_PARALLAX_STACK` |
| [FL\_PosterLayerAsset](#node-10) | `FL_PosterLayerAsset` | 2 / 0 | `FL_POSTER_LAYER_ASSET` |

<a name="node-1"></a>

### FL Krea Reference

Workflow ID `FL_KreaReference` · Menu `Fill Nodes/Conditioning`

![FL Krea Reference · wiring diagram](../docs-cn/art/node-001.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `enabled` | `BOOLEAN` | Boolean |
| Required | `role` | `COMBO` | Dropdown |
| Required | `weight` | `FLOAT` | 0.0 to 1.0 |
| Required | `resolution` | `COMBO` | Dropdown |
| Required | `start` | `FLOAT` | 0.0 to 1.0 |
| Required | `end` | `FLOAT` | 0.0 to 1.0 |
| Required | `fade` | `FLOAT` | 0.0 to 0.5 |
| Required | `reference_mode` | `COMBO` | Dropdown |
| Output 1 | `reference` | `FL_KREA_REFERENCE` | — |

<a name="node-2"></a>

### FL Krea Reference Guider

Workflow ID `FL_KreaReferenceGuider` · Menu `Fill Nodes/Conditioning`

![FL Krea Reference Guider · wiring diagram](../docs-cn/art/node-002.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `prompt` | `STRING` | Text |
| Required | `influence` | `FLOAT` | 0.0 to 1.0 |
| Optional | `references` | `COMFY_AUTOGROW_V3` | — |
| Optional | `blend_mode` | `COMBO` | Dropdown |
| Optional | `average_amount` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `GUIDER` | `GUIDER` | — |
| Output 2 | `MODEL` | `MODEL` | Diffusion model |
| Output 3 | `CONDITIONING` | `CONDITIONING` | Conditioning |

<a name="node-3"></a>

### FL KSampler SEG Krea

Workflow ID `FL_KsamplerSEG_Krea` · Menu `Fill Nodes/Ksamplers`

![FL KSampler SEG Krea · wiring diagram](../docs-cn/art/node-003.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `regions` | `SEG_REGIONS` | — |
| Required | `source_image` | `IMAGE` | Image batch |
| Required | `prompt` | `STRING` | Text |
| Required | `reference_strength` | `FLOAT` | 0.0 to 1.0 |
| Required | `reference_resolution` | `COMBO` | Dropdown |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `regions` | `SEG_REGIONS` | — |
| Output 3 | `conditioning` | `CONDITIONING` | Conditioning |

<a name="node-4"></a>

### FL Layered Parallax

Workflow ID `FL_LayeredParallax` · Menu `Fill Nodes/VFX`

![FL Layered Parallax · wiring diagram](../docs-cn/art/node-004.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `width` | `INT` | 64 to 4096 |
| Required | `height` | `INT` | 64 to 4096 |
| Required | `motion` | `COMBO` | Dropdown |
| Required | `travel_x` | `FLOAT` | -2 to 2 |
| Required | `travel_y` | `FLOAT` | -2 to 2 |
| Required | `push_in` | `FLOAT` | -0.2 to 0.2 |
| Required | `background_depth` | `FLOAT` | 0.25 to 100 |
| Required | `overscan` | `FLOAT` | 1 to 2 |
| Required | `device` | `COMBO` | Dropdown |
| Optional | `background` | `IMAGE` | Image batch |
| Optional | `layers` | `COMFY_AUTOGROW_V3` | — |
| Optional | `frames` | `INT` | 0 to 4096 |
| Optional | `layer_stack` | `FL_PARALLAX_STACK` | — |
| Optional | `layer_fit` | `COMBO` | Dropdown |
| Optional | `depth_maps` | `IMAGE` | Image batch |
| Optional | `relief_scope` | `COMBO` | Dropdown |
| Optional | `relief_strength` | `FLOAT` | 0 to 0.5 |
| Optional | `relief_anchor` | `FLOAT` | 0 to 1 |
| Optional | `depth_invert` | `BOOLEAN` | Boolean |
| Optional | `depth_smoothing` | `INT` | 0 to 16 |
| Output 1 | `parallax` | `IMAGE` | Image batch |
| Output 2 | `locked_composite` | `IMAGE` | Image batch |
| Output 3 | `depth_preview` | `IMAGE` | Image batch |

<a name="node-5"></a>

### FL Parallax Depth Sources

Workflow ID `FL_ParallaxDepthSources` · Menu `Fill Nodes/VFX`

![FL Parallax Depth Sources · wiring diagram](../docs-cn/art/node-005.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `layer_stack` | `FL_PARALLAX_STACK` | — |
| Required | `resolution` | `INT` | 126 to 1024 |
| Output 1 | `depth_analysis_images` | `IMAGE` | Image batch |

<a name="node-6"></a>

### FL Parallax Layer

Workflow ID `FL_ParallaxLayer` · Menu `Fill Nodes/VFX`

![FL Parallax Layer · wiring diagram](../docs-cn/art/node-006.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `depth` | `FLOAT` | 0.25 to 100 |
| Required | `scale` | `FLOAT` | 0.1 to 4 |
| Required | `offset_x` | `FLOAT` | -2 to 2 |
| Required | `offset_y` | `FLOAT` | -2 to 2 |
| Required | `opacity` | `FLOAT` | 0 to 1 |
| Optional | `mask` | `MASK` | Mask |
| Output 1 | `layer` | `FL_PARALLAX_LAYER` | — |
| Output 2 | `matte_check` | `IMAGE` | Image batch |

<a name="node-7"></a>

### FL Parallax Stack From RGBA Batch

Workflow ID `FL_ParallaxStackFromBatch` · Menu `Fill Nodes/VFX`

![FL Parallax Stack From RGBA Batch · wiring diagram](../docs-cn/art/node-007.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `near_depth` | `FLOAT` | 0.25 to 100 |
| Required | `far_depth` | `FLOAT` | 0.25 to 100 |
| Output 1 | `layer_stack` | `FL_PARALLAX_STACK` | — |

<a name="node-8"></a>

### FL Image Layer Planner

Workflow ID `FL_PosterLayerPlanner` · Menu `Fill Nodes/VFX/Poster`

![FL Image Layer Planner · wiring diagram](../docs-cn/art/node-008.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `mode` | `COMBO` | Dropdown |
| Required | `maximum_layers` | `INT` | 1 to 32 |
| Required | `grouping` | `COMBO` | Dropdown |
| Required | `manual_plan` | `STRING` | Text |
| Optional | `vision_clip` | `CLIP` | Text encoder |
| Optional | `artwork_type` | `COMBO` | Dropdown |
| Output 1 | `plan` | `FL_POSTER_LAYER_PLAN` | — |
| Output 2 | `plan_json` | `STRING` | Text |

<a name="node-9"></a>

### FL Poster Layers

Workflow ID `FL_PosterLayers` · Menu `Fill Nodes/VFX/Poster`

![FL Poster Layers · wiring diagram](../docs-cn/art/node-009.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `plan` | `FL_POSTER_LAYER_PLAN` | — |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `vae` | `VAE` | VAE |
| Required | `image` | `IMAGE` | Image batch |
| Required | `seed` | `INT` | Integer |
| Required | `steps` | `INT` | 1 to 100 |
| Required | `cfg` | `FLOAT` | 0 to 20 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `overrides` | `STRING` | Text |
| Output 1 | `layer_stack` | `FL_PARALLAX_STACK` | — |

<a name="node-10"></a>

### FL\_PosterLayerAsset

Workflow ID `FL_PosterLayerAsset` · Menu `Fill Nodes/VFX/Poster/Internal`

![FL_PosterLayerAsset · wiring diagram](../docs-cn/art/node-010.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `layer_id` | `STRING` | Text |
| Output 1 | `FL_POSTER_LAYER_ASSET` | `FL_POSTER_LAYER_ASSET` | — |

This node can serve as a workflow output.

[Node index](nodes.md) · [Next](ports-02.md)
