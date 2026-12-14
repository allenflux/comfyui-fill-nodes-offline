# ComfyUI\_Fill-Nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-14.md)　·　[下一页](ports-16.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [FL PDF Image Extractor](#node-141) | `FL_PDFImageExtractor` | 3 / 0 | `IMAGE` |
| [FL PDF Loader](#node-142) | `FL_PDFLoader` | 1 / 0 | `PDF` |
| [FL PDF Merger](#node-143) | `FL_PDFMerger` | 2 / 0 | `PDF` |
| [FL PDF Saver](#node-144) | `FL_PDFSaver` | 3 / 0 | `STRING` |
| [FL PDF Text Extractor](#node-145) | `FL_PDFTextExtractor` | 1 / 0 | `STRING` |
| [FL PDF To Images](#node-146) | `FL_PDFToImages` | 2 / 0 | `IMAGE` |
| [FL Text To PDF](#node-147) | `FL_TextToPDF` | 5 / 0 | `PDF` |
| [FL Generate Text](#node-148) | `FL_GenerateText` | 13 / 0 | `STRING` |
| [FL MadLib Generator](#node-149) | `FL_MadLibGenerator` | 11 / 1 | `STRING` |
| [FL Prompt Basic](#node-150) | `FL_PromptBasic` | 3 / 0 | `STRING` |

<a name="node-141"></a>

### FL PDF Image Extractor

工作流标识 `FL_PDFImageExtractor`　·　菜单 `🏵️Fill Nodes/PDF`

```mermaid
flowchart LR
    N["FL PDF Image Extractor"]
    A["pdf · PDF<br/>min_width · INT<br/>min_height · INT"] -->|必填| N
    N -->|输出| Z["images · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pdf` | `PDF` | — |
| 必填 | `min_width` | `INT` | 1 ～ 1000 |
| 必填 | `min_height` | `INT` | 1 ～ 1000 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |

可作为工作流执行终点。

<a name="node-142"></a>

### FL PDF Loader

工作流标识 `FL_PDFLoader`　·　菜单 `🏵️Fill Nodes/PDF`

```mermaid
flowchart LR
    N["FL PDF Loader"]
    A["pdf_path · STRING"] -->|必填| N
    N -->|输出| Z["PDF"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pdf_path` | `STRING` | 文本 |
| 输出 1 | `PDF` | `PDF` | — |

<a name="node-143"></a>

### FL PDF Merger

工作流标识 `FL_PDFMerger`　·　菜单 `🏵️Fill Nodes/PDF`

```mermaid
flowchart LR
    N["FL PDF Merger"]
    A["pdf1 · PDF<br/>pdf2 · PDF"] -->|必填| N
    N -->|输出| Z["PDF"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pdf1` | `PDF` | — |
| 必填 | `pdf2` | `PDF` | — |
| 输出 1 | `PDF` | `PDF` | — |

<a name="node-144"></a>

### FL PDF Saver

工作流标识 `FL_PDFSaver`　·　菜单 `🏵️Fill Nodes/PDF`

```mermaid
flowchart LR
    N["FL PDF Saver"]
    A["pdf · PDF<br/>output_directory · STRING<br/>filename · STRING"] -->|必填| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pdf` | `PDF` | — |
| 必填 | `output_directory` | `STRING` | 文本 |
| 必填 | `filename` | `STRING` | 文本 |
| 输出 1 | `STRING` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-145"></a>

### FL PDF Text Extractor

工作流标识 `FL_PDFTextExtractor`　·　菜单 `🏵️Fill Nodes/PDF`

```mermaid
flowchart LR
    N["FL PDF Text Extractor"]
    A["pdf · PDF"] -->|必填| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pdf` | `PDF` | — |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-146"></a>

### FL PDF To Images

工作流标识 `FL_PDFToImages`　·　菜单 `🏵️Fill Nodes/PDF`

```mermaid
flowchart LR
    N["FL PDF To Images"]
    A["pdf · PDF<br/>dpi · INT"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pdf` | `PDF` | — |
| 必填 | `dpi` | `INT` | 72 ～ 600 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-147"></a>

### FL Text To PDF

工作流标识 `FL_TextToPDF`　·　菜单 `🏵️Fill Nodes/PDF`

```mermaid
flowchart LR
    N["FL Text To PDF"]
    A["text · STRING<br/>page_size · COMBO<br/>font_size · INT<br/>margin · INT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["PDF"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `page_size` | `COMBO` | 下拉选项 |
| 必填 | `font_size` | `INT` | 6 ～ 36 |
| 必填 | `margin` | `INT` | 36 ～ 144 |
| 必填 | `title` | `STRING` | 文本 |
| 输出 1 | `PDF` | `PDF` | — |

<a name="node-148"></a>

### FL Generate Text

工作流标识 `FL_GenerateText`　·　菜单 `🏵️Fill Nodes/Prompting`

```mermaid
flowchart LR
    N["FL Generate Text"]
    A["clip · CLIP<br/>system_prompt · STRING<br/>prompt · STRING<br/>max_length · INT<br/>另有 9 项"] -->|必填| N
    N -->|输出| Z["generated_text · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `system_prompt` | `STRING` | 文本 |
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `max_length` | `INT` | 1 ～ 32768 |
| 必填 | `sampling` | `COMBO` | 下拉选项 |
| 必填 | `temperature` | `FLOAT` | 0.01 ～ 2.0 |
| 必填 | `top_k` | `INT` | 0 ～ 1000 |
| 必填 | `top_p` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `min_p` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `repetition_penalty` | `FLOAT` | 0.0 ～ 5.0 |
| 必填 | `presence_penalty` | `FLOAT` | 0.0 ～ 5.0 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `thinking` | `BOOLEAN` | 布尔值 |
| 输出 1 | `generated_text` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-149"></a>

### FL MadLib Generator

工作流标识 `FL_MadLibGenerator`　·　菜单 `🏵️Fill Nodes/Prompting`

```mermaid
flowchart LR
    N["FL MadLib Generator"]
    A["template · STRING<br/>delimiter_1 · STRING<br/>delimiter_2 · STRING<br/>delimiter_3 · STRING<br/>另有 7 项"] -->|必填| N
    B["seed · INT"] -->|可选| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `template` | `STRING` | 文本 |
| 必填 | `delimiter_1` | `STRING` | 文本 |
| 必填 | `delimiter_2` | `STRING` | 文本 |
| 必填 | `delimiter_3` | `STRING` | 文本 |
| 必填 | `delimiter_4` | `STRING` | 文本 |
| 必填 | `delimiter_5` | `STRING` | 文本 |
| 必填 | `word_list_1` | `STRING` | 文本 |
| 必填 | `word_list_2` | `STRING` | 文本 |
| 必填 | `word_list_3` | `STRING` | 文本 |
| 必填 | `word_list_4` | `STRING` | 文本 |
| 必填 | `word_list_5` | `STRING` | 文本 |
| 可选 | `seed` | `INT` | 整数 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-150"></a>

### FL Prompt Basic

工作流标识 `FL_PromptBasic`　·　菜单 `🏵️Fill Nodes/Prompting`

```mermaid
flowchart LR
    N["FL Prompt Basic"]
    A["prepend · STRING<br/>prompt · STRING<br/>append · STRING"] -->|必填| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `prepend` | `STRING` | 文本 |
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `append` | `STRING` | 文本 |
| 输出 1 | `STRING` | `STRING` | 文本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-14.md)　·　[下一页](ports-16.md)
