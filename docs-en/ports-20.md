# Fill Nodes · Node reference

[Node index](nodes.md) · [Previous](ports-19.md) · [Next](ports-21.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FL PixelSort](#node-191) | `FL_PixelSort` | 1 / 4 | `IMAGE` |
| [FL Retro Effect](#node-192) | `FL_RetroEffect` | 1 / 4 | `IMAGE` |
| [FL Ripple](#node-193) | `FL_Ripple` | 1 / 10 | `IMAGE` |
| [FL Scan Analysis](#node-194) | `FL_ScanAnalysis` | 2 / 3 | `FL_SCAN_ANALYSIS` |
| [FL Scan Audio Edit](#node-195) | `FL_ScanAudioEdit` | 16 / 1 | `IMAGE` · `MASK` · `STRING` |
| [FL Scan Video Detections](#node-196) | `FL_ScanVideoDetections` | 3 / 2 | `MASK` · `FL_SCAN_TRACKS` |
| [FL Scan Video Section](#node-197) | `FL_ScanVideoSection` | 3 / 0 | `IMAGE` |
| [FL Shadertoy](#node-198) | `FL_Shadertoy` | 5 / 4 | `IMAGE` |
| [FL Street Scan Composite](#node-199) | `FL_StreetScanComposite` | 14 / 3 | `IMAGE` · `MASK` |
| [FL Text Overlay](#node-200) | `FL_TextOverlayNode` | 10 / 0 | `IMAGE` |

<a name="node-191"></a>

### FL PixelSort

Workflow ID `FL_PixelSort` · Menu `🏵️Fill Nodes/VFX`

![FL PixelSort · wiring diagram](../docs-cn/art/node-191.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Optional | `direction` | `COMBO` | `Horizontal` / `Vertical` |
| Optional | `threshold` | `FLOAT` | 0.0 to 1.0 |
| Optional | `smoothing` | `FLOAT` | 0.0 to 1.0 |
| Optional | `rotation` | `INT` | 0 to 3 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-192"></a>

### FL Retro Effect

Workflow ID `FL_RetroEffect` · Menu `🏵️Fill Nodes/VFX`

![FL Retro Effect · wiring diagram](../docs-cn/art/node-192.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Optional | `color_offset` | `FLOAT` | 0.0 to 1.0 |
| Optional | `scanline_strength` | `FLOAT` | 0.0 to 1.0 |
| Optional | `vignette_strength` | `FLOAT` | 0.0 to 1.0 |
| Optional | `noise_strength` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-193"></a>

### FL Ripple

Workflow ID `FL_Ripple` · Menu `🏵️Fill Nodes/VFX`

![FL Ripple · wiring diagram](../docs-cn/art/node-193.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Optional | `envelope` | `FL_AUDIO_ENVELOPE` | — |
| Optional | `blend_intensity` | `FLOAT` | 0.0 to 2.0 |
| Optional | `invert` | `BOOLEAN` | Boolean |
| Optional | `mask` | `IMAGE` | Image batch |
| Optional | `amplitude` | `FLOAT` | 0.1 to 50.0 |
| Optional | `frequency` | `FLOAT` | 1.0 to 100.0 |
| Optional | `phase` | `FLOAT` | 0.0 to 360.0 |
| Optional | `center_x` | `FLOAT` | 0.0 to 100.0 |
| Optional | `center_y` | `FLOAT` | 0.0 to 100.0 |
| Optional | `modulation` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-194"></a>

### FL Scan Analysis

Workflow ID `FL_ScanAnalysis` · Menu `🏵️Fill Nodes/VFX`

![FL Scan Analysis · wiring diagram](../docs-cn/art/node-194.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `depth` | `IMAGE` | Image batch |
| Required | `normals` | `IMAGE` | Image batch |
| Optional | `subject_masks` | `MASK` | Mask |
| Optional | `detections` | `FL_SCAN_TRACKS` | — |
| Optional | `pose_keypoints` | `POSE_KEYPOINT` | — |
| Output 1 | `analysis` | `FL_SCAN_ANALYSIS` | — |

<a name="node-195"></a>

### FL Scan Audio Edit

Workflow ID `FL_ScanAudioEdit` · Menu `🏵️Fill Nodes/VFX`

![FL Scan Audio Edit · wiring diagram](../docs-cn/art/node-195.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `scan_images` | `IMAGE` | Image batch |
| Required | `normal_images` | `IMAGE` | Image batch |
| Required | `kick_envelope` | `FL_AUDIO_ENVELOPE` | — |
| Required | `snare_envelope` | `FL_AUDIO_ENVELOPE` | — |
| Required | `hihat_envelope` | `FL_AUDIO_ENVELOPE` | — |
| Required | `shot_lengths` | `STRING` | Text |
| Required | `fps` | `INT` | 1 to 120 |
| Required | `seed` | `INT` | Integer |
| Required | `min_cut_frames` | `INT` | 2 to 120 |
| Required | `max_cut_frames` | `INT` | 2 to 240 |
| Required | `playback_rate` | `FLOAT` | 0.25 to 5 |
| Required | `cursor_count` | `INT` | 0 to 3 |
| Required | `cursor_scale` | `FLOAT` | 0.5 to 3 |
| Required | `reveal_strength` | `FLOAT` | 0 to 1 |
| Required | `motion_strength` | `FLOAT` | 0 to 2 |
| Optional | `timing_mode` | `COMBO` | Dropdown |
| Output 1 | `final` | `IMAGE` | Image batch |
| Output 2 | `edited_original` | `IMAGE` | Image batch |
| Output 3 | `reveal_mask` | `MASK` | Mask |
| Output 4 | `edit_report` | `STRING` | Text |

<a name="node-196"></a>

### FL Scan Video Detections

Workflow ID `FL_ScanVideoDetections` · Menu `🏵️Fill Nodes/VFX`

![FL Scan Video Detections · wiring diagram](../docs-cn/art/node-196.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `person_detector` | `SEGM_DETECTOR` | — |
| Required | `threshold` | `FLOAT` | 0.05 to 1.0 |
| Optional | `face_detector` | `BBOX_DETECTOR` | — |
| Optional | `hand_detector` | `BBOX_DETECTOR` | — |
| Output 1 | `subject_masks` | `MASK` | Mask |
| Output 2 | `detections` | `FL_SCAN_TRACKS` | — |

<a name="node-197"></a>

### FL Scan Video Section

Workflow ID `FL_ScanVideoSection` · Menu `🏵️Fill Nodes/VFX`

![FL Scan Video Section · wiring diagram](../docs-cn/art/node-197.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `sections` | `INT` | 1 to 100 |
| Required | `section_index` | `INT` | 0 to 99 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-198"></a>

### FL Shadertoy

Workflow ID `FL_Shadertoy` · Menu `🏵️Fill Nodes/VFX`

![FL Shadertoy · wiring diagram](../docs-cn/art/node-198.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `width` | `INT` | 64 to 15360 |
| Required | `height` | `INT` | 64 to 15360 |
| Required | `frame_count` | `INT` | 1 to 262144 |
| Required | `fps` | `INT` | 1 to 120 |
| Required | `source` | `STRING` | Text |
| Optional | `channel_0` | `IMAGE` | Image batch |
| Optional | `channel_1` | `IMAGE` | Image batch |
| Optional | `channel_2` | `IMAGE` | Image batch |
| Optional | `channel_3` | `IMAGE` | Image batch |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-199"></a>

### FL Street Scan Composite

Workflow ID `FL_StreetScanComposite` · Menu `🏵️Fill Nodes/VFX`

![FL Street Scan Composite · wiring diagram](../docs-cn/art/node-199.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `depth` | `IMAGE` | Image batch |
| Required | `normals` | `IMAGE` | Image batch |
| Required | `subject_masks` | `MASK` | Mask |
| Required | `detections` | `FL_SCAN_TRACKS` | — |
| Required | `fps` | `FLOAT` | 1 to 120 |
| Required | `seed` | `INT` | Integer |
| Required | `orbit_degrees` | `FLOAT` | 0 to 25 |
| Required | `depth_relief` | `FLOAT` | 0 to 3 |
| Required | `scene_scale` | `FLOAT` | 0.5 to 1.0 |
| Required | `raggedness` | `FLOAT` | 0 to 1 |
| Required | `normal_mix` | `FLOAT` | 0 to 1 |
| Required | `hud_opacity` | `FLOAT` | 0 to 1 |
| Required | `echo_strength` | `FLOAT` | 0 to 1 |
| Optional | `pose_keypoints` | `POSE_KEYPOINT` | — |
| Optional | `pose_opacity` | `FLOAT` | 0 to 1 |
| Optional | `edge_style` | `COMBO` | Dropdown |
| Output 1 | `composite` | `IMAGE` | Image batch |
| Output 2 | `scene_matte` | `MASK` | Mask |
| Output 3 | `projected_normals` | `IMAGE` | Image batch |

<a name="node-200"></a>

### FL Text Overlay

Workflow ID `FL_TextOverlayNode` · Menu `🏵️Fill Nodes/VFX`

![FL Text Overlay · wiring diagram](../docs-cn/art/node-200.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `text` | `STRING` | Text |
| Required | `font` | `COMBO` | Dropdown |
| Required | `font_size` | `INT` | Integer |
| Required | `font_color_r` | `INT` | 0 to 255 |
| Required | `font_color_g` | `INT` | 0 to 255 |
| Required | `font_color_b` | `INT` | 0 to 255 |
| Required | `x_percent` | `FLOAT` | 0.0 to 100.0 |
| Required | `y_percent` | `FLOAT` | 0.0 to 100.0 |
| Required | `anchor` | `COMBO` | Dropdown |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

[Node index](nodes.md) · [Previous](ports-19.md) · [Next](ports-21.md)
