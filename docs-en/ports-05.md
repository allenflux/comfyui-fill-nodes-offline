# Fill Nodes · Node reference

[Node index](nodes.md) · [Previous](ports-04.md) · [Next](ports-06.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `FL_Audio_Crop` · Menu `🏵️Fill Nodes/Audio`

![FL Audio Crop · wiring diagram](../docs-cn/art/node-041.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio` | `AUDIO` | Audio |
| Required | `start_time` | `STRING` | Text |
| Required | `end_time` | `STRING` | Text |
| Output 1 | `audio` | `AUDIO` | Audio |

<a name="node-42"></a>

### FL Audio Drum Detector

Workflow ID `FL_Audio_Drum_Detector` · Menu `🏵️Fill Nodes/Audio`

![FL Audio Drum Detector · wiring diagram](../docs-cn/art/node-042.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio` | `AUDIO` | Audio |
| Optional | `kick_sensitivity` | `FLOAT` | 0.0 to 1.0 |
| Optional | `snare_sensitivity` | `FLOAT` | 0.0 to 1.0 |
| Optional | `hihat_sensitivity` | `FLOAT` | 0.0 to 1.0 |
| Optional | `detection_mode` | `COMBO` | Dropdown |
| Output 1 | `drum_times_json` | `STRING` | Text |

<a name="node-43"></a>

### FL Audio Envelope Prompt

Workflow ID `FL_Audio_Envelope_Prompt` · Menu `🏵️Fill Nodes/Audio`

![FL Audio Envelope Prompt · wiring diagram](../docs-cn/art/node-043.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `envelope` | `FL_AUDIO_ENVELOPE` | — |
| Required | `reactive_prompt` | `STRING` | Text |
| Required | `threshold` | `FLOAT` | 0.0 to 0.99 |
| Required | `response_gamma` | `FLOAT` | 0.1 to 4.0 |
| Required | `floor_strength` | `FLOAT` | 0.0 to 8.0 |
| Required | `peak_strength` | `FLOAT` | 0.0 to 8.0 |
| Required | `invert` | `BOOLEAN` | Boolean |
| Output 1 | `prompt_envelope` | `FL_PROMPT_ENVELOPE` | — |
| Output 2 | `preview` | `STRING` | Text |

<a name="node-44"></a>

### FL Audio Envelope Visualizer

Workflow ID `FL_Audio_Envelope_Visualizer` · Menu `🏵️Fill Nodes/Audio`

![FL Audio Envelope Visualizer · wiring diagram](../docs-cn/art/node-044.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `envelope` | `FL_AUDIO_ENVELOPE` | — |
| Optional | `width` | `INT` | 64 to 4096 |
| Optional | `height` | `INT` | 64 to 4096 |
| Optional | `intensity` | `FLOAT` | 0.1 to 5.0 |
| Optional | `invert` | `BOOLEAN` | Boolean |
| Output 1 | `frames` | `IMAGE` | Image batch |

<a name="node-45"></a>

### FL Audio Frame Calculator

Workflow ID `FL_AudioFrameCalculator` · Menu `🏵️Fill Nodes/Audio`

![FL Audio Frame Calculator · wiring diagram](../docs-cn/art/node-045.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio` | `AUDIO` | Audio |
| Required | `fps` | `FLOAT` | 1.0 to 120.0 |
| Output 1 | `frame_count` | `INT` | Integer |

<a name="node-46"></a>

### FL Audio Music Video Sequencer

Workflow ID `FL_Audio_Music_Video_Sequencer` · Menu `🏵️Fill Nodes/Audio`

![FL Audio Music Video Sequencer · wiring diagram](../docs-cn/art/node-046.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio` | `AUDIO` | Audio |
| Required | `beat_positions` | `STRING` | Text |
| Required | `pattern_A` | `STRING` | Text |
| Optional | `pattern_B` | `STRING` | Text |
| Optional | `pattern_C` | `STRING` | Text |
| Optional | `pattern_D` | `STRING` | Text |
| Optional | `pattern_sequence` | `STRING` | Text |
| Optional | `fps` | `INT` | 1 to 120 |
| Optional | `repeat_pattern` | `BOOLEAN` | Boolean |
| Optional | `max_shots` | `INT` | 1 to 10000 |
| Output 1 | `sequence_json` | `STRING` | Text |
| Output 2 | `total_shots` | `INT` | Integer |

<a name="node-47"></a>

### FL Audio Reactive Brightness

Workflow ID `FL_Audio_Reactive_Brightness` · Menu `🏵️Fill Nodes/Audio`

![FL Audio Reactive Brightness · wiring diagram](../docs-cn/art/node-047.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `frames` | `IMAGE` | Image batch |
| Required | `envelope` | `FL_AUDIO_ENVELOPE` | — |
| Optional | `mask` | `IMAGE` | Image batch |
| Optional | `base_brightness` | `FLOAT` | 0.0 to 3.0 |
| Optional | `brightness_intensity` | `FLOAT` | -1.0 to 1.0 |
| Optional | `invert` | `BOOLEAN` | Boolean |
| Optional | `clamp_output` | `BOOLEAN` | Boolean |
| Output 1 | `frames` | `IMAGE` | Image batch |

<a name="node-48"></a>

### FL Audio Reactive Edge Glow

Workflow ID `FL_Audio_Reactive_Edge_Glow` · Menu `🏵️Fill Nodes/Audio`

![FL Audio Reactive Edge Glow · wiring diagram](../docs-cn/art/node-048.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `frames` | `IMAGE` | Image batch |
| Required | `envelope` | `FL_AUDIO_ENVELOPE` | — |
| Optional | `edge_frames` | `IMAGE` | Image batch |
| Optional | `edge_threshold` | `FLOAT` | 0.0 to 1.0 |
| Optional | `glow_intensity` | `FLOAT` | 0.0 to 2.0 |
| Optional | `envelope_intensity` | `FLOAT` | 0.0 to 2.0 |
| Optional | `glow_color` | `COMBO` | Dropdown |
| Optional | `blend_mode` | `COMBO` | `add` / `screen` / `overlay` |
| Output 1 | `frames` | `IMAGE` | Image batch |

<a name="node-49"></a>

### FL Audio Reactive Envelope

Workflow ID `FL_Audio_Reactive_Envelope` · Menu `🏵️Fill Nodes/Audio`

![FL Audio Reactive Envelope · wiring diagram](../docs-cn/art/node-049.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `drum_times_json` | `STRING` | Text |
| Required | `fps` | `INT` | 1 to 120 |
| Optional | `kick_attack_frames` | `INT` | 0 to 30 |
| Optional | `kick_decay_frames` | `INT` | 1 to 60 |
| Optional | `kick_sustain_level` | `FLOAT` | 0.0 to 1.0 |
| Optional | `kick_release_frames` | `INT` | 1 to 60 |
| Optional | `snare_attack_frames` | `INT` | 0 to 30 |
| Optional | `snare_decay_frames` | `INT` | 1 to 60 |
| Optional | `snare_sustain_level` | `FLOAT` | 0.0 to 1.0 |
| Optional | `snare_release_frames` | `INT` | 1 to 60 |
| Optional | `hihat_attack_frames` | `INT` | 0 to 30 |
| Optional | `hihat_decay_frames` | `INT` | 1 to 60 |
| Optional | `hihat_sustain_level` | `FLOAT` | 0.0 to 1.0 |
| Optional | `hihat_release_frames` | `INT` | 1 to 60 |
| Output 1 | `kick_envelope` | `FL_AUDIO_ENVELOPE` | — |
| Output 2 | `snare_envelope` | `FL_AUDIO_ENVELOPE` | — |
| Output 3 | `hihat_envelope` | `FL_AUDIO_ENVELOPE` | — |

<a name="node-50"></a>

### FL Audio Reactive Saturation

Workflow ID `FL_Audio_Reactive_Saturation` · Menu `🏵️Fill Nodes/Audio`

![FL Audio Reactive Saturation · wiring diagram](../docs-cn/art/node-050.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `frames` | `IMAGE` | Image batch |
| Required | `envelope` | `FL_AUDIO_ENVELOPE` | — |
| Optional | `mask` | `IMAGE` | Image batch |
| Optional | `base_saturation` | `FLOAT` | 0.0 to 3.0 |
| Optional | `saturation_intensity` | `FLOAT` | -1.0 to 1.0 |
| Optional | `invert` | `BOOLEAN` | Boolean |
| Output 1 | `frames` | `IMAGE` | Image batch |

[Node index](nodes.md) · [Previous](ports-04.md) · [Next](ports-06.md)
