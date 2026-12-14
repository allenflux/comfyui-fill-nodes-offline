# Fill Nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-04.md)　·　[下一页](ports-06.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [FL Audio Crop](#node-41) | `FL_Audio_Crop` | 3 / 0 | `AUDIO` |
| [FL Audio Drum Detector](#node-42) | `FL_Audio_Drum_Detector` | 1 / 4 | `STRING` |
| [FL Audio Envelope Prompt](#node-43) | `FL_Audio_Envelope_Prompt` | 7 / 0 | `FL_PROMPT_ENVELOPE` · `STRING` |
| [FL Audio Envelope Visualizer](#node-44) | `FL_Audio_Envelope_Visualizer` | 1 / 4 | `IMAGE` |
| [FL Audio Frame Calculator](#node-45) | `FL_AudioFrameCalculator` | 2 / 0 | `INT` |
| [FL Audio Music Video Sequencer](#node-46) | `FL_Audio_Music_Video_Sequencer` | 3 / 7 | `STRING` · `INT` |
| [FL Audio Reactive Brightness](#node-47) | `FL_Audio_Reactive_Brightness` | 2 / 5 | `IMAGE` |
| [FL Audio Reactive Edge Glow](#node-48) | `FL_Audio_Reactive_Edge_Glow` | 2 / 6 | `IMAGE` |
| [FL Audio Reactive Envelope](#node-49) | `FL_Audio_Reactive_Envelope` | 2 / 12 | `FL_AUDIO_ENVELOPE` |
| [FL Audio Reactive Saturation](#node-50) | `FL_Audio_Reactive_Saturation` | 2 / 4 | `IMAGE` |

<a name="node-41"></a>

### FL Audio Crop

工作流标识 `FL_Audio_Crop`　·　菜单 `🏵️Fill Nodes/Audio`

![FL Audio Crop · 接线图](art/node-041.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio` | `AUDIO` | 音频 |
| 必填 | `start_time` | `STRING` | 文本 |
| 必填 | `end_time` | `STRING` | 文本 |
| 输出 1 | `audio` | `AUDIO` | 音频 |

<a name="node-42"></a>

### FL Audio Drum Detector

工作流标识 `FL_Audio_Drum_Detector`　·　菜单 `🏵️Fill Nodes/Audio`

![FL Audio Drum Detector · 接线图](art/node-042.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio` | `AUDIO` | 音频 |
| 可选 | `kick_sensitivity` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `snare_sensitivity` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `hihat_sensitivity` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `detection_mode` | `COMBO` | 下拉选项 |
| 输出 1 | `drum_times_json` | `STRING` | 文本 |

<a name="node-43"></a>

### FL Audio Envelope Prompt

工作流标识 `FL_Audio_Envelope_Prompt`　·　菜单 `🏵️Fill Nodes/Audio`

![FL Audio Envelope Prompt · 接线图](art/node-043.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `envelope` | `FL_AUDIO_ENVELOPE` | — |
| 必填 | `reactive_prompt` | `STRING` | 文本 |
| 必填 | `threshold` | `FLOAT` | 0.0 ～ 0.99 |
| 必填 | `response_gamma` | `FLOAT` | 0.1 ～ 4.0 |
| 必填 | `floor_strength` | `FLOAT` | 0.0 ～ 8.0 |
| 必填 | `peak_strength` | `FLOAT` | 0.0 ～ 8.0 |
| 必填 | `invert` | `BOOLEAN` | 布尔值 |
| 输出 1 | `prompt_envelope` | `FL_PROMPT_ENVELOPE` | — |
| 输出 2 | `preview` | `STRING` | 文本 |

<a name="node-44"></a>

### FL Audio Envelope Visualizer

工作流标识 `FL_Audio_Envelope_Visualizer`　·　菜单 `🏵️Fill Nodes/Audio`

![FL Audio Envelope Visualizer · 接线图](art/node-044.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `envelope` | `FL_AUDIO_ENVELOPE` | — |
| 可选 | `width` | `INT` | 64 ～ 4096 |
| 可选 | `height` | `INT` | 64 ～ 4096 |
| 可选 | `intensity` | `FLOAT` | 0.1 ～ 5.0 |
| 可选 | `invert` | `BOOLEAN` | 布尔值 |
| 输出 1 | `frames` | `IMAGE` | 图像批次 |

<a name="node-45"></a>

### FL Audio Frame Calculator

工作流标识 `FL_AudioFrameCalculator`　·　菜单 `🏵️Fill Nodes/Audio`

![FL Audio Frame Calculator · 接线图](art/node-045.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio` | `AUDIO` | 音频 |
| 必填 | `fps` | `FLOAT` | 1.0 ～ 120.0 |
| 输出 1 | `frame_count` | `INT` | 整数 |

<a name="node-46"></a>

### FL Audio Music Video Sequencer

工作流标识 `FL_Audio_Music_Video_Sequencer`　·　菜单 `🏵️Fill Nodes/Audio`

![FL Audio Music Video Sequencer · 接线图](art/node-046.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio` | `AUDIO` | 音频 |
| 必填 | `beat_positions` | `STRING` | 文本 |
| 必填 | `pattern_A` | `STRING` | 文本 |
| 可选 | `pattern_B` | `STRING` | 文本 |
| 可选 | `pattern_C` | `STRING` | 文本 |
| 可选 | `pattern_D` | `STRING` | 文本 |
| 可选 | `pattern_sequence` | `STRING` | 文本 |
| 可选 | `fps` | `INT` | 1 ～ 120 |
| 可选 | `repeat_pattern` | `BOOLEAN` | 布尔值 |
| 可选 | `max_shots` | `INT` | 1 ～ 10000 |
| 输出 1 | `sequence_json` | `STRING` | 文本 |
| 输出 2 | `total_shots` | `INT` | 整数 |

<a name="node-47"></a>

### FL Audio Reactive Brightness

工作流标识 `FL_Audio_Reactive_Brightness`　·　菜单 `🏵️Fill Nodes/Audio`

![FL Audio Reactive Brightness · 接线图](art/node-047.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `envelope` | `FL_AUDIO_ENVELOPE` | — |
| 可选 | `mask` | `IMAGE` | 图像批次 |
| 可选 | `base_brightness` | `FLOAT` | 0.0 ～ 3.0 |
| 可选 | `brightness_intensity` | `FLOAT` | -1.0 ～ 1.0 |
| 可选 | `invert` | `BOOLEAN` | 布尔值 |
| 可选 | `clamp_output` | `BOOLEAN` | 布尔值 |
| 输出 1 | `frames` | `IMAGE` | 图像批次 |

<a name="node-48"></a>

### FL Audio Reactive Edge Glow

工作流标识 `FL_Audio_Reactive_Edge_Glow`　·　菜单 `🏵️Fill Nodes/Audio`

![FL Audio Reactive Edge Glow · 接线图](art/node-048.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `envelope` | `FL_AUDIO_ENVELOPE` | — |
| 可选 | `edge_frames` | `IMAGE` | 图像批次 |
| 可选 | `edge_threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `glow_intensity` | `FLOAT` | 0.0 ～ 2.0 |
| 可选 | `envelope_intensity` | `FLOAT` | 0.0 ～ 2.0 |
| 可选 | `glow_color` | `COMBO` | 下拉选项 |
| 可选 | `blend_mode` | `COMBO` | `add` / `screen` / `overlay` |
| 输出 1 | `frames` | `IMAGE` | 图像批次 |

<a name="node-49"></a>

### FL Audio Reactive Envelope

工作流标识 `FL_Audio_Reactive_Envelope`　·　菜单 `🏵️Fill Nodes/Audio`

![FL Audio Reactive Envelope · 接线图](art/node-049.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `drum_times_json` | `STRING` | 文本 |
| 必填 | `fps` | `INT` | 1 ～ 120 |
| 可选 | `kick_attack_frames` | `INT` | 0 ～ 30 |
| 可选 | `kick_decay_frames` | `INT` | 1 ～ 60 |
| 可选 | `kick_sustain_level` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `kick_release_frames` | `INT` | 1 ～ 60 |
| 可选 | `snare_attack_frames` | `INT` | 0 ～ 30 |
| 可选 | `snare_decay_frames` | `INT` | 1 ～ 60 |
| 可选 | `snare_sustain_level` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `snare_release_frames` | `INT` | 1 ～ 60 |
| 可选 | `hihat_attack_frames` | `INT` | 0 ～ 30 |
| 可选 | `hihat_decay_frames` | `INT` | 1 ～ 60 |
| 可选 | `hihat_sustain_level` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `hihat_release_frames` | `INT` | 1 ～ 60 |
| 输出 1 | `kick_envelope` | `FL_AUDIO_ENVELOPE` | — |
| 输出 2 | `snare_envelope` | `FL_AUDIO_ENVELOPE` | — |
| 输出 3 | `hihat_envelope` | `FL_AUDIO_ENVELOPE` | — |

<a name="node-50"></a>

### FL Audio Reactive Saturation

工作流标识 `FL_Audio_Reactive_Saturation`　·　菜单 `🏵️Fill Nodes/Audio`

![FL Audio Reactive Saturation · 接线图](art/node-050.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `envelope` | `FL_AUDIO_ENVELOPE` | — |
| 可选 | `mask` | `IMAGE` | 图像批次 |
| 可选 | `base_saturation` | `FLOAT` | 0.0 ～ 3.0 |
| 可选 | `saturation_intensity` | `FLOAT` | -1.0 ～ 1.0 |
| 可选 | `invert` | `BOOLEAN` | 布尔值 |
| 输出 1 | `frames` | `IMAGE` | 图像批次 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-04.md)　·　[下一页](ports-06.md)
