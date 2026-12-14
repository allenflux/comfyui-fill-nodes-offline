# ComfyUI\_Fill-Nodes · 接线图册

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

```mermaid
flowchart LR
    N["FL Audio Crop"]
    A["audio · AUDIO<br/>start_time · STRING<br/>end_time · STRING"] -->|必填| N
    N -->|输出| Z["audio · AUDIO"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio` | `AUDIO` | 音频 |
| 必填 | `start_time` | `STRING` | 文本 |
| 必填 | `end_time` | `STRING` | 文本 |
| 输出 1 | `audio` | `AUDIO` | 音频 |

<a name="node-42"></a>

### FL Audio Drum Detector

工作流标识 `FL_Audio_Drum_Detector`　·　菜单 `🏵️Fill Nodes/Audio`

```mermaid
flowchart LR
    N["FL Audio Drum Detector"]
    A["audio · AUDIO"] -->|必填| N
    B["kick_sensitivity · FLOAT<br/>snare_sensitivity · FLOAT<br/>hihat_sensitivity · FLOAT<br/>detection_mode · COMBO"] -->|可选| N
    N -->|输出| Z["drum_times_json · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["FL Audio Envelope Prompt"]
    A["envelope · FL_AUDIO_ENVELOPE<br/>reactive_prompt · STRING<br/>threshold · FLOAT<br/>response_gamma · FLOAT<br/>另有 3 项"] -->|必填| N
    N -->|输出| Z["prompt_envelope · FL_PROMPT_ENVELOPE<br/>preview · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["FL Audio Envelope Visualizer"]
    A["envelope · FL_AUDIO_ENVELOPE"] -->|必填| N
    B["width · INT<br/>height · INT<br/>intensity · FLOAT<br/>invert · BOOLEAN"] -->|可选| N
    N -->|输出| Z["frames · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["FL Audio Frame Calculator"]
    A["audio · AUDIO<br/>fps · FLOAT"] -->|必填| N
    N -->|输出| Z["frame_count · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio` | `AUDIO` | 音频 |
| 必填 | `fps` | `FLOAT` | 1.0 ～ 120.0 |
| 输出 1 | `frame_count` | `INT` | 整数 |

<a name="node-46"></a>

### FL Audio Music Video Sequencer

工作流标识 `FL_Audio_Music_Video_Sequencer`　·　菜单 `🏵️Fill Nodes/Audio`

```mermaid
flowchart LR
    N["FL Audio Music Video Sequencer"]
    A["audio · AUDIO<br/>beat_positions · STRING<br/>pattern_A · STRING"] -->|必填| N
    B["pattern_B · STRING<br/>pattern_C · STRING<br/>pattern_D · STRING<br/>pattern_sequence · STRING<br/>另有 3 项"] -->|可选| N
    N -->|输出| Z["sequence_json · STRING<br/>total_shots · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["FL Audio Reactive Brightness"]
    A["frames · IMAGE<br/>envelope · FL_AUDIO_ENVELOPE"] -->|必填| N
    B["mask · IMAGE<br/>base_brightness · FLOAT<br/>brightness_intensity · FLOAT<br/>invert · BOOLEAN<br/>另有 1 项"] -->|可选| N
    N -->|输出| Z["frames · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["FL Audio Reactive Edge Glow"]
    A["frames · IMAGE<br/>envelope · FL_AUDIO_ENVELOPE"] -->|必填| N
    B["edge_frames · IMAGE<br/>edge_threshold · FLOAT<br/>glow_intensity · FLOAT<br/>envelope_intensity · FLOAT<br/>另有 2 项"] -->|可选| N
    N -->|输出| Z["frames · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["FL Audio Reactive Envelope"]
    A["drum_times_json · STRING<br/>fps · INT"] -->|必填| N
    B["kick_attack_frames · INT<br/>kick_decay_frames · INT<br/>kick_sustain_level · FLOAT<br/>kick_release_frames · INT<br/>另有 8 项"] -->|可选| N
    N -->|输出| Z["kick_envelope · FL_AUDIO_ENVELOPE<br/>snare_envelope · FL_AUDIO_ENVELOPE<br/>hihat_envelope · FL_AUDIO_ENVELOPE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["FL Audio Reactive Saturation"]
    A["frames · IMAGE<br/>envelope · FL_AUDIO_ENVELOPE"] -->|必填| N
    B["mask · IMAGE<br/>base_saturation · FLOAT<br/>saturation_intensity · FLOAT<br/>invert · BOOLEAN"] -->|可选| N
    N -->|输出| Z["frames · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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
