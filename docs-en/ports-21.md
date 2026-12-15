# Fill Nodes · Node reference

[Node index](nodes.md) · [Previous](ports-20.md) · [Next](ports-22.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FL Voxel Normal Relief](#node-201) | `FL_VoxelNormalRelief` | 8 / 0 | `IMAGE` |
| [FL\_ScanAnalysisCollect](#node-202) | `FL_ScanAnalysisCollect` | 1 / 0 | `FL_SCAN_ANALYSIS` |
| [FL\_ScanVideoShots](#node-203) | `FL_ScanVideoShots` | 1 / 1 | `IMAGE` |
| [FL FILM Frame Interpolation](#node-204) | `FL_FILM` | 2 / 0 | `IMAGE` |
| [FL Load Video](#node-205) | `FL_LoadVideo` | 2 / 0 | `IMAGE` · `AUDIO` · `VIDEO` … |
| [FL ProRes Video](#node-206) | `FL_ProResVideo` | 4 / 0 | `STRING` |
| [FL RIFE Frame Interpolation](#node-207) | `FL_RIFE` | 4 / 0 | `IMAGE` |
| [FL Video Batch Splitter](#node-208) | `FL_VideoBatchSplitter` | 3 / 0 | `IMAGE` |
| [FL Video Cadence](#node-209) | `FL_VideoCadence` | 7 / 0 | `STRING` |
| [FL Video Cadence Compile](#node-210) | `FL_VideoCadenceCompile` | 3 / 0 | `IMAGE` |

<a name="node-201"></a>

### FL Voxel Normal Relief

Workflow ID `FL_VoxelNormalRelief` · Menu `🏵️Fill Nodes/VFX`

![FL Voxel Normal Relief · wiring diagram](../docs-cn/art/node-201.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `normals` | `IMAGE` | Image batch |
| Required | `depth` | `IMAGE` | Image batch |
| Required | `cube_size` | `INT` | 4 to 64 |
| Required | `relief` | `FLOAT` | 0 to 2 |
| Required | `animation` | `FLOAT` | 0 to 1 |
| Required | `speed` | `FLOAT` | 0 to 5 |
| Required | `fps` | `FLOAT` | 1 to 120 |
| Required | `seed` | `INT` | Integer |
| Output 1 | `voxel_normals` | `IMAGE` | Image batch |

<a name="node-202"></a>

### FL\_ScanAnalysisCollect

Workflow ID `FL_ScanAnalysisCollect` · Menu `🏵️Fill Nodes/VFX`

![FL_ScanAnalysisCollect · wiring diagram](../docs-cn/art/node-202.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `analysis` | `FL_SCAN_ANALYSIS` | — |
| Output 1 | `FL_SCAN_ANALYSIS` | `FL_SCAN_ANALYSIS` | — |

<a name="node-203"></a>

### FL\_ScanVideoShots

Workflow ID `FL_ScanVideoShots` · Menu `🏵️Fill Nodes/VFX`

![FL_ScanVideoShots · wiring diagram](../docs-cn/art/node-203.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Optional | `prompt_schedule` | `FL_PROMPT_SCHEDULE` | — |
| Output 1 | `IMAGE` | `IMAGE` | List |

<a name="node-204"></a>

### FL FILM Frame Interpolation

Workflow ID `FL_FILM` · Menu `🏵️Fill Nodes/Video`

![FL FILM Frame Interpolation · wiring diagram](../docs-cn/art/node-204.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `multiplier` | `INT` | 2 to 10 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-205"></a>

### FL Load Video

Workflow ID `FL_LoadVideo` · Menu `🏵️Fill Nodes/Video`

![FL Load Video · wiring diagram](../docs-cn/art/node-205.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `video` | `COMBO` | Dropdown |
| Required | `load_settings` | `STRING` | Text |
| Output 1 | `images` | `IMAGE` | Image batch |
| Output 2 | `audio` | `AUDIO` | Audio |
| Output 3 | `video` | `VIDEO` | Video |
| Output 4 | `fps` | `FLOAT` | Float |
| Output 5 | `frame_count` | `INT` | Integer |

<a name="node-206"></a>

### FL ProRes Video

Workflow ID `FL_ProResVideo` · Menu `🏵️Fill Nodes/Video`

![FL ProRes Video · wiring diagram](../docs-cn/art/node-206.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `fps` | `FLOAT` | 1 to 120 |
| Required | `filename` | `STRING` | Text |
| Required | `save_directory` | `STRING` | Text |
| Output 1 | `STRING` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-207"></a>

### FL RIFE Frame Interpolation

Workflow ID `FL_RIFE` · Menu `🏵️Fill Nodes/Video`

![FL RIFE Frame Interpolation · wiring diagram](../docs-cn/art/node-207.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `ckpt_name` | `COMBO` | Dropdown |
| Required | `multiplier` | `INT` | 2 to 10 |
| Required | `ensemble` | `BOOLEAN` | Boolean |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-208"></a>

### FL Video Batch Splitter

Workflow ID `FL_VideoBatchSplitter` · Menu `🏵️Fill Nodes/Video`

![FL Video Batch Splitter · wiring diagram](../docs-cn/art/node-208.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `frames_per_batch` | `INT` | 1 to 1000 |
| Required | `output_count` | `INT` | 1 to 20 |
| Output 1 | `batch_1` | `IMAGE` | Image batch |
| Output 2 | `batch_2` | `IMAGE` | Image batch |
| Output 3 | `batch_3` | `IMAGE` | Image batch |
| Output 4 | `batch_4` | `IMAGE` | Image batch |
| Output 5 | `batch_5` | `IMAGE` | Image batch |
| Output 6 | `batch_6` | `IMAGE` | Image batch |
| Output 7 | `batch_7` | `IMAGE` | Image batch |
| Output 8 | `batch_8` | `IMAGE` | Image batch |
| Output 9 | `batch_9` | `IMAGE` | Image batch |
| Output 10 | `batch_10` | `IMAGE` | Image batch |
| Output 11 | `batch_11` | `IMAGE` | Image batch |
| Output 12 | `batch_12` | `IMAGE` | Image batch |
| Output 13 | `batch_13` | `IMAGE` | Image batch |
| Output 14 | `batch_14` | `IMAGE` | Image batch |
| Output 15 | `batch_15` | `IMAGE` | Image batch |
| Output 16 | `batch_16` | `IMAGE` | Image batch |
| Output 17 | `batch_17` | `IMAGE` | Image batch |
| Output 18 | `batch_18` | `IMAGE` | Image batch |
| Output 19 | `batch_19` | `IMAGE` | Image batch |
| Output 20 | `batch_20` | `IMAGE` | Image batch |

<a name="node-209"></a>

### FL Video Cadence

Workflow ID `FL_VideoCadence` · Menu `🏵️Fill Nodes/Video`

![FL Video Cadence · wiring diagram](../docs-cn/art/node-209.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `fps` | `INT` | 1 to 120 |
| Required | `threshold` | `FLOAT` | 1.0 to 100.0 |
| Required | `min_scene_length` | `INT` | 2 to 1000 |
| Required | `detection_method` | `COMBO` | Dropdown |
| Required | `downsample_detection` | `BOOLEAN` | Boolean |
| Required | `use_gpu_acceleration` | `BOOLEAN` | Boolean |
| Output 1 | `scene_lengths_str` | `STRING` | Text |

<a name="node-210"></a>

### FL Video Cadence Compile

Workflow ID `FL_VideoCadenceCompile` · Menu `🏵️Fill Nodes/Video`

![FL Video Cadence Compile · wiring diagram](../docs-cn/art/node-210.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `cadence_list_str` | `STRING` | Text |
| Required | `video_directory` | `STRING` | Text |
| Required | `use_gpu_acceleration` | `BOOLEAN` | Boolean |
| Output 1 | `image_batch` | `IMAGE` | Image batch |

[Node index](nodes.md) · [Previous](ports-20.md) · [Next](ports-22.md)
