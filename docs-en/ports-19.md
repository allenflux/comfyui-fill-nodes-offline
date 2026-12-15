# Fill Nodes · Node reference

[Node index](nodes.md) · [Previous](ports-18.md) · [Next](ports-20.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FL Dither](#node-181) | `FL_Dither` | 3 / 0 | `IMAGE` |
| [FL Glitch](#node-182) | `FL_Glitch` | 1 / 7 | `IMAGE` |
| [FL Halftone](#node-183) | `FL_HalftonePattern` | 1 / 2 | `IMAGE` |
| [FL Hexagonal Pattern](#node-184) | `FL_HexagonalPattern` | 1 / 6 | `IMAGE` |
| [FL Image Collage](#node-185) | `FL_ImageCollage` | 4 / 0 | `IMAGE` |
| [FL Image Pixelator](#node-186) | `FL_ImagePixelator` | 1 / 7 | `IMAGE` |
| [FL Infinite Zoom](#node-187) | `FL_InfiniteZoom` | 1 / 10 | `IMAGE` |
| [FL Interactive Scan FX](#node-188) | `FL_InteractiveScanFX` | 14 / 0 | `IMAGE` · `MASK` · `STRING` |
| [FL Paper Drawn](#node-189) | `FL_PaperDrawn` | 1 / 9 | `IMAGE` |
| [FL Pixel Art](#node-190) | `FL_PixelArtShader` | 1 / 9 | `IMAGE` |

<a name="node-181"></a>

### FL Dither

Workflow ID `FL_Dither` · Menu `🏵️Fill Nodes/VFX`

![FL Dither · wiring diagram](../docs-cn/art/node-181.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `dither_method` | `COMBO` | Dropdown |
| Required | `num_colors` | `INT` | 2 to 256 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-182"></a>

### FL Glitch

Workflow ID `FL_Glitch` · Menu `🏵️Fill Nodes/VFX`

![FL Glitch · wiring diagram](../docs-cn/art/node-182.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Optional | `envelope` | `FL_AUDIO_ENVELOPE` | — |
| Optional | `blend_intensity` | `FLOAT` | 0.0 to 2.0 |
| Optional | `invert` | `BOOLEAN` | Boolean |
| Optional | `mask` | `IMAGE` | Image batch |
| Optional | `glitch_amount` | `FLOAT` | 0.1 to 10.0 |
| Optional | `color_offset` | `COMBO` | Dropdown |
| Optional | `seed` | `INT` | 0 to 100 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-183"></a>

### FL Halftone

Workflow ID `FL_HalftonePattern` · Menu `🏵️Fill Nodes/VFX`

![FL Halftone · wiring diagram](../docs-cn/art/node-183.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Optional | `dot_size` | `INT` | 1 to 20 |
| Optional | `dot_spacing` | `INT` | 5 to 50 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-184"></a>

### FL Hexagonal Pattern

Workflow ID `FL_HexagonalPattern` · Menu `🏵️Fill Nodes/VFX`

![FL Hexagonal Pattern · wiring diagram](../docs-cn/art/node-184.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Optional | `hexagon_size` | `INT` | 50 to 500 |
| Optional | `shadow_offset` | `INT` | 0 to 20 |
| Optional | `shadow_color` | `STRING` | Text |
| Optional | `background_color` | `STRING` | Text |
| Optional | `rotation` | `FLOAT` | 0.0 to 360.0 |
| Optional | `spacing` | `FLOAT` | 0.5 to 2.0 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-185"></a>

### FL Image Collage

Workflow ID `FL_ImageCollage` · Menu `🏵️Fill Nodes/VFX`

![FL Image Collage · wiring diagram](../docs-cn/art/node-185.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `base_image` | `IMAGE` | Image batch |
| Required | `tile_image` | `IMAGE` | Image batch |
| Required | `tile_size` | `INT` | 8 to 256 |
| Required | `spacing` | `INT` | 0 to 64 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-186"></a>

### FL Image Pixelator

Workflow ID `FL_ImagePixelator` · Menu `🏵️Fill Nodes/VFX`

![FL Image Pixelator · wiring diagram](../docs-cn/art/node-186.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `envelope` | `FL_AUDIO_ENVELOPE` | — |
| Optional | `blend_intensity` | `FLOAT` | 0.0 to 2.0 |
| Optional | `invert` | `BOOLEAN` | Boolean |
| Optional | `mask` | `IMAGE` | Image batch |
| Optional | `scale_factor` | `FLOAT` | 0.01 to 0.2 |
| Optional | `kernel_size` | `INT` | Integer |
| Optional | `modulation` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-187"></a>

### FL Infinite Zoom

Workflow ID `FL_InfiniteZoom` · Menu `🏵️Fill Nodes/VFX`

![FL Infinite Zoom · wiring diagram](../docs-cn/art/node-187.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Optional | `envelope` | `FL_AUDIO_ENVELOPE` | — |
| Optional | `blend_intensity` | `FLOAT` | 0.0 to 2.0 |
| Optional | `invert` | `BOOLEAN` | Boolean |
| Optional | `mask` | `IMAGE` | Image batch |
| Optional | `scale` | `FLOAT` | 1.1 to 10.0 |
| Optional | `mirror` | `COMBO` | Dropdown |
| Optional | `mirror_warp` | `FLOAT` | 0.5 to 1.5 |
| Optional | `iterations` | `INT` | 1 to 100 |
| Optional | `speed` | `FLOAT` | 0.1 to 10.0 |
| Optional | `fps` | `INT` | 1 to 120 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-188"></a>

### FL Interactive Scan FX

Workflow ID `FL_InteractiveScanFX` · Menu `🏵️Fill Nodes/VFX`

![FL Interactive Scan FX · wiring diagram](../docs-cn/art/node-188.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `analysis` | `COMFY_AUTOGROW_V3` | — |
| Required | `kick_envelope` | `FL_AUDIO_ENVELOPE` | — |
| Required | `snare_envelope` | `FL_AUDIO_ENVELOPE` | — |
| Required | `hihat_envelope` | `FL_AUDIO_ENVELOPE` | — |
| Required | `fps` | `INT` | 1 to 120 |
| Required | `cube_size` | `INT` | 4 to 64 |
| Required | `relief` | `FLOAT` | 0 to 2 |
| Required | `animation` | `FLOAT` | 0 to 1 |
| Required | `speed` | `FLOAT` | 0 to 5 |
| Required | `cursor_count` | `INT` | 0 to 3 |
| Required | `motion_strength` | `FLOAT` | 0 to 2 |
| Required | `seed` | `INT` | Integer |
| Required | `advanced_settings` | `STRING` | Text |
| Output 1 | `final` | `IMAGE` | Image batch |
| Output 2 | `projected_surface` | `IMAGE` | Image batch |
| Output 3 | `reveal_mask` | `MASK` | Mask |
| Output 4 | `report` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-189"></a>

### FL Paper Drawn

Workflow ID `FL_PaperDrawn` · Menu `🏵️Fill Nodes/VFX`

![FL Paper Drawn · wiring diagram](../docs-cn/art/node-189.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Optional | `envelope` | `FL_AUDIO_ENVELOPE` | — |
| Optional | `blend_intensity` | `FLOAT` | 0.0 to 2.0 |
| Optional | `invert` | `BOOLEAN` | Boolean |
| Optional | `mask` | `IMAGE` | Image batch |
| Optional | `angle_num` | `FLOAT` | 1.0 to 10.0 |
| Optional | `samp_num` | `FLOAT` | 1.0 to 10.0 |
| Optional | `line_width` | `FLOAT` | 0.1 to 10.0 |
| Optional | `vignette` | `FLOAT` | 0.0 to 1.0 |
| Optional | `fps` | `INT` | 1 to 120 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-190"></a>

### FL Pixel Art

Workflow ID `FL_PixelArtShader` · Menu `🏵️Fill Nodes/VFX`

![FL Pixel Art · wiring diagram](../docs-cn/art/node-190.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Optional | `envelope` | `FL_AUDIO_ENVELOPE` | — |
| Optional | `blend_intensity` | `FLOAT` | 0.0 to 2.0 |
| Optional | `invert` | `BOOLEAN` | Boolean |
| Optional | `mask` | `IMAGE` | Image batch |
| Optional | `pixel_size` | `FLOAT` | 1.0 to 100.0 |
| Optional | `color_depth` | `FLOAT` | 1.0 to 255.0 |
| Optional | `use_aspect_ratio` | `BOOLEAN` | Boolean |
| Optional | `palette_image` | `IMAGE` | Image batch |
| Optional | `palette_colors` | `INT` | 2 to 16 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

[Node index](nodes.md) · [Previous](ports-18.md) · [Next](ports-20.md)
