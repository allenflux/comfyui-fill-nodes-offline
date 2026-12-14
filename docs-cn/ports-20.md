# Fill Nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-19.md)　·　[下一页](ports-21.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `FL_PixelSort`　·　菜单 `🏵️Fill Nodes/VFX`

![FL PixelSort · 接线图](art/node-191.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 可选 | `direction` | `COMBO` | `Horizontal` / `Vertical` |
| 可选 | `threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `smoothing` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `rotation` | `INT` | 0 ～ 3 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-192"></a>

### FL Retro Effect

工作流标识 `FL_RetroEffect`　·　菜单 `🏵️Fill Nodes/VFX`

![FL Retro Effect · 接线图](art/node-192.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 可选 | `color_offset` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `scanline_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `vignette_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `noise_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-193"></a>

### FL Ripple

工作流标识 `FL_Ripple`　·　菜单 `🏵️Fill Nodes/VFX`

![FL Ripple · 接线图](art/node-193.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 可选 | `envelope` | `FL_AUDIO_ENVELOPE` | — |
| 可选 | `blend_intensity` | `FLOAT` | 0.0 ～ 2.0 |
| 可选 | `invert` | `BOOLEAN` | 布尔值 |
| 可选 | `mask` | `IMAGE` | 图像批次 |
| 可选 | `amplitude` | `FLOAT` | 0.1 ～ 50.0 |
| 可选 | `frequency` | `FLOAT` | 1.0 ～ 100.0 |
| 可选 | `phase` | `FLOAT` | 0.0 ～ 360.0 |
| 可选 | `center_x` | `FLOAT` | 0.0 ～ 100.0 |
| 可选 | `center_y` | `FLOAT` | 0.0 ～ 100.0 |
| 可选 | `modulation` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-194"></a>

### FL Scan Analysis

工作流标识 `FL_ScanAnalysis`　·　菜单 `🏵️Fill Nodes/VFX`

![FL Scan Analysis · 接线图](art/node-194.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `depth` | `IMAGE` | 图像批次 |
| 必填 | `normals` | `IMAGE` | 图像批次 |
| 可选 | `subject_masks` | `MASK` | 遮罩 |
| 可选 | `detections` | `FL_SCAN_TRACKS` | — |
| 可选 | `pose_keypoints` | `POSE_KEYPOINT` | — |
| 输出 1 | `analysis` | `FL_SCAN_ANALYSIS` | — |

<a name="node-195"></a>

### FL Scan Audio Edit

工作流标识 `FL_ScanAudioEdit`　·　菜单 `🏵️Fill Nodes/VFX`

![FL Scan Audio Edit · 接线图](art/node-195.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `scan_images` | `IMAGE` | 图像批次 |
| 必填 | `normal_images` | `IMAGE` | 图像批次 |
| 必填 | `kick_envelope` | `FL_AUDIO_ENVELOPE` | — |
| 必填 | `snare_envelope` | `FL_AUDIO_ENVELOPE` | — |
| 必填 | `hihat_envelope` | `FL_AUDIO_ENVELOPE` | — |
| 必填 | `shot_lengths` | `STRING` | 文本 |
| 必填 | `fps` | `INT` | 1 ～ 120 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `min_cut_frames` | `INT` | 2 ～ 120 |
| 必填 | `max_cut_frames` | `INT` | 2 ～ 240 |
| 必填 | `playback_rate` | `FLOAT` | 0.25 ～ 5 |
| 必填 | `cursor_count` | `INT` | 0 ～ 3 |
| 必填 | `cursor_scale` | `FLOAT` | 0.5 ～ 3 |
| 必填 | `reveal_strength` | `FLOAT` | 0 ～ 1 |
| 必填 | `motion_strength` | `FLOAT` | 0 ～ 2 |
| 可选 | `timing_mode` | `COMBO` | 下拉选项 |
| 输出 1 | `final` | `IMAGE` | 图像批次 |
| 输出 2 | `edited_original` | `IMAGE` | 图像批次 |
| 输出 3 | `reveal_mask` | `MASK` | 遮罩 |
| 输出 4 | `edit_report` | `STRING` | 文本 |

<a name="node-196"></a>

### FL Scan Video Detections

工作流标识 `FL_ScanVideoDetections`　·　菜单 `🏵️Fill Nodes/VFX`

![FL Scan Video Detections · 接线图](art/node-196.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `person_detector` | `SEGM_DETECTOR` | — |
| 必填 | `threshold` | `FLOAT` | 0.05 ～ 1.0 |
| 可选 | `face_detector` | `BBOX_DETECTOR` | — |
| 可选 | `hand_detector` | `BBOX_DETECTOR` | — |
| 输出 1 | `subject_masks` | `MASK` | 遮罩 |
| 输出 2 | `detections` | `FL_SCAN_TRACKS` | — |

<a name="node-197"></a>

### FL Scan Video Section

工作流标识 `FL_ScanVideoSection`　·　菜单 `🏵️Fill Nodes/VFX`

![FL Scan Video Section · 接线图](art/node-197.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `sections` | `INT` | 1 ～ 100 |
| 必填 | `section_index` | `INT` | 0 ～ 99 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-198"></a>

### FL Shadertoy

工作流标识 `FL_Shadertoy`　·　菜单 `🏵️Fill Nodes/VFX`

![FL Shadertoy · 接线图](art/node-198.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `width` | `INT` | 64 ～ 15360 |
| 必填 | `height` | `INT` | 64 ～ 15360 |
| 必填 | `frame_count` | `INT` | 1 ～ 262144 |
| 必填 | `fps` | `INT` | 1 ～ 120 |
| 必填 | `source` | `STRING` | 文本 |
| 可选 | `channel_0` | `IMAGE` | 图像批次 |
| 可选 | `channel_1` | `IMAGE` | 图像批次 |
| 可选 | `channel_2` | `IMAGE` | 图像批次 |
| 可选 | `channel_3` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-199"></a>

### FL Street Scan Composite

工作流标识 `FL_StreetScanComposite`　·　菜单 `🏵️Fill Nodes/VFX`

![FL Street Scan Composite · 接线图](art/node-199.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `depth` | `IMAGE` | 图像批次 |
| 必填 | `normals` | `IMAGE` | 图像批次 |
| 必填 | `subject_masks` | `MASK` | 遮罩 |
| 必填 | `detections` | `FL_SCAN_TRACKS` | — |
| 必填 | `fps` | `FLOAT` | 1 ～ 120 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `orbit_degrees` | `FLOAT` | 0 ～ 25 |
| 必填 | `depth_relief` | `FLOAT` | 0 ～ 3 |
| 必填 | `scene_scale` | `FLOAT` | 0.5 ～ 1.0 |
| 必填 | `raggedness` | `FLOAT` | 0 ～ 1 |
| 必填 | `normal_mix` | `FLOAT` | 0 ～ 1 |
| 必填 | `hud_opacity` | `FLOAT` | 0 ～ 1 |
| 必填 | `echo_strength` | `FLOAT` | 0 ～ 1 |
| 可选 | `pose_keypoints` | `POSE_KEYPOINT` | — |
| 可选 | `pose_opacity` | `FLOAT` | 0 ～ 1 |
| 可选 | `edge_style` | `COMBO` | 下拉选项 |
| 输出 1 | `composite` | `IMAGE` | 图像批次 |
| 输出 2 | `scene_matte` | `MASK` | 遮罩 |
| 输出 3 | `projected_normals` | `IMAGE` | 图像批次 |

<a name="node-200"></a>

### FL Text Overlay

工作流标识 `FL_TextOverlayNode`　·　菜单 `🏵️Fill Nodes/VFX`

![FL Text Overlay · 接线图](art/node-200.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `font` | `COMBO` | 下拉选项 |
| 必填 | `font_size` | `INT` | 整数 |
| 必填 | `font_color_r` | `INT` | 0 ～ 255 |
| 必填 | `font_color_g` | `INT` | 0 ～ 255 |
| 必填 | `font_color_b` | `INT` | 0 ～ 255 |
| 必填 | `x_percent` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `y_percent` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `anchor` | `COMBO` | 下拉选项 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-19.md)　·　[下一页](ports-21.md)
