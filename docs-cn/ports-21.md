# Fill Nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-20.md)　·　[下一页](ports-22.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `FL_VoxelNormalRelief`　·　菜单 `🏵️Fill Nodes/VFX`

![FL Voxel Normal Relief · 接线图](art/node-201.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `normals` | `IMAGE` | 图像批次 |
| 必填 | `depth` | `IMAGE` | 图像批次 |
| 必填 | `cube_size` | `INT` | 4 ～ 64 |
| 必填 | `relief` | `FLOAT` | 0 ～ 2 |
| 必填 | `animation` | `FLOAT` | 0 ～ 1 |
| 必填 | `speed` | `FLOAT` | 0 ～ 5 |
| 必填 | `fps` | `FLOAT` | 1 ～ 120 |
| 必填 | `seed` | `INT` | 整数 |
| 输出 1 | `voxel_normals` | `IMAGE` | 图像批次 |

<a name="node-202"></a>

### FL\_ScanAnalysisCollect

工作流标识 `FL_ScanAnalysisCollect`　·　菜单 `🏵️Fill Nodes/VFX`

![FL_ScanAnalysisCollect · 接线图](art/node-202.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `analysis` | `FL_SCAN_ANALYSIS` | — |
| 输出 1 | `FL_SCAN_ANALYSIS` | `FL_SCAN_ANALYSIS` | — |

<a name="node-203"></a>

### FL\_ScanVideoShots

工作流标识 `FL_ScanVideoShots`　·　菜单 `🏵️Fill Nodes/VFX`

![FL_ScanVideoShots · 接线图](art/node-203.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 可选 | `prompt_schedule` | `FL_PROMPT_SCHEDULE` | — |
| 输出 1 | `IMAGE` | `IMAGE` | 列表 |

<a name="node-204"></a>

### FL FILM Frame Interpolation

工作流标识 `FL_FILM`　·　菜单 `🏵️Fill Nodes/Video`

![FL FILM Frame Interpolation · 接线图](art/node-204.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `multiplier` | `INT` | 2 ～ 10 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-205"></a>

### FL Load Video

工作流标识 `FL_LoadVideo`　·　菜单 `🏵️Fill Nodes/Video`

![FL Load Video · 接线图](art/node-205.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `video` | `COMBO` | 下拉选项 |
| 必填 | `load_settings` | `STRING` | 文本 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |
| 输出 2 | `audio` | `AUDIO` | 音频 |
| 输出 3 | `video` | `VIDEO` | 视频 |
| 输出 4 | `fps` | `FLOAT` | 浮点数 |
| 输出 5 | `frame_count` | `INT` | 整数 |

<a name="node-206"></a>

### FL ProRes Video

工作流标识 `FL_ProResVideo`　·　菜单 `🏵️Fill Nodes/Video`

![FL ProRes Video · 接线图](art/node-206.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `fps` | `FLOAT` | 1 ～ 120 |
| 必填 | `filename` | `STRING` | 文本 |
| 必填 | `save_directory` | `STRING` | 文本 |
| 输出 1 | `STRING` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-207"></a>

### FL RIFE Frame Interpolation

工作流标识 `FL_RIFE`　·　菜单 `🏵️Fill Nodes/Video`

![FL RIFE Frame Interpolation · 接线图](art/node-207.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `ckpt_name` | `COMBO` | 下拉选项 |
| 必填 | `multiplier` | `INT` | 2 ～ 10 |
| 必填 | `ensemble` | `BOOLEAN` | 布尔值 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-208"></a>

### FL Video Batch Splitter

工作流标识 `FL_VideoBatchSplitter`　·　菜单 `🏵️Fill Nodes/Video`

![FL Video Batch Splitter · 接线图](art/node-208.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `frames_per_batch` | `INT` | 1 ～ 1000 |
| 必填 | `output_count` | `INT` | 1 ～ 20 |
| 输出 1 | `batch_1` | `IMAGE` | 图像批次 |
| 输出 2 | `batch_2` | `IMAGE` | 图像批次 |
| 输出 3 | `batch_3` | `IMAGE` | 图像批次 |
| 输出 4 | `batch_4` | `IMAGE` | 图像批次 |
| 输出 5 | `batch_5` | `IMAGE` | 图像批次 |
| 输出 6 | `batch_6` | `IMAGE` | 图像批次 |
| 输出 7 | `batch_7` | `IMAGE` | 图像批次 |
| 输出 8 | `batch_8` | `IMAGE` | 图像批次 |
| 输出 9 | `batch_9` | `IMAGE` | 图像批次 |
| 输出 10 | `batch_10` | `IMAGE` | 图像批次 |
| 输出 11 | `batch_11` | `IMAGE` | 图像批次 |
| 输出 12 | `batch_12` | `IMAGE` | 图像批次 |
| 输出 13 | `batch_13` | `IMAGE` | 图像批次 |
| 输出 14 | `batch_14` | `IMAGE` | 图像批次 |
| 输出 15 | `batch_15` | `IMAGE` | 图像批次 |
| 输出 16 | `batch_16` | `IMAGE` | 图像批次 |
| 输出 17 | `batch_17` | `IMAGE` | 图像批次 |
| 输出 18 | `batch_18` | `IMAGE` | 图像批次 |
| 输出 19 | `batch_19` | `IMAGE` | 图像批次 |
| 输出 20 | `batch_20` | `IMAGE` | 图像批次 |

<a name="node-209"></a>

### FL Video Cadence

工作流标识 `FL_VideoCadence`　·　菜单 `🏵️Fill Nodes/Video`

![FL Video Cadence · 接线图](art/node-209.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `fps` | `INT` | 1 ～ 120 |
| 必填 | `threshold` | `FLOAT` | 1.0 ～ 100.0 |
| 必填 | `min_scene_length` | `INT` | 2 ～ 1000 |
| 必填 | `detection_method` | `COMBO` | 下拉选项 |
| 必填 | `downsample_detection` | `BOOLEAN` | 布尔值 |
| 必填 | `use_gpu_acceleration` | `BOOLEAN` | 布尔值 |
| 输出 1 | `scene_lengths_str` | `STRING` | 文本 |

<a name="node-210"></a>

### FL Video Cadence Compile

工作流标识 `FL_VideoCadenceCompile`　·　菜单 `🏵️Fill Nodes/Video`

![FL Video Cadence Compile · 接线图](art/node-210.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `cadence_list_str` | `STRING` | 文本 |
| 必填 | `video_directory` | `STRING` | 文本 |
| 必填 | `use_gpu_acceleration` | `BOOLEAN` | 布尔值 |
| 输出 1 | `image_batch` | `IMAGE` | 图像批次 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-20.md)　·　[下一页](ports-22.md)
