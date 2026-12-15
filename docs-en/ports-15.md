# Fill Nodes · Node reference

[Node index](nodes.md) · [Previous](ports-14.md) · [Next](ports-16.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `FL_PDFImageExtractor` · Menu `🏵️Fill Nodes/PDF`

![FL PDF Image Extractor · wiring diagram](../docs-cn/art/node-141.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pdf` | `PDF` | — |
| Required | `min_width` | `INT` | 1 to 1000 |
| Required | `min_height` | `INT` | 1 to 1000 |
| Output 1 | `images` | `IMAGE` | Image batch |

This node can serve as a workflow output.

<a name="node-142"></a>

### FL PDF Loader

Workflow ID `FL_PDFLoader` · Menu `🏵️Fill Nodes/PDF`

![FL PDF Loader · wiring diagram](../docs-cn/art/node-142.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pdf_path` | `STRING` | Text |
| Output 1 | `PDF` | `PDF` | — |

<a name="node-143"></a>

### FL PDF Merger

Workflow ID `FL_PDFMerger` · Menu `🏵️Fill Nodes/PDF`

![FL PDF Merger · wiring diagram](../docs-cn/art/node-143.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pdf1` | `PDF` | — |
| Required | `pdf2` | `PDF` | — |
| Output 1 | `PDF` | `PDF` | — |

<a name="node-144"></a>

### FL PDF Saver

Workflow ID `FL_PDFSaver` · Menu `🏵️Fill Nodes/PDF`

![FL PDF Saver · wiring diagram](../docs-cn/art/node-144.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pdf` | `PDF` | — |
| Required | `output_directory` | `STRING` | Text |
| Required | `filename` | `STRING` | Text |
| Output 1 | `STRING` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-145"></a>

### FL PDF Text Extractor

Workflow ID `FL_PDFTextExtractor` · Menu `🏵️Fill Nodes/PDF`

![FL PDF Text Extractor · wiring diagram](../docs-cn/art/node-145.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pdf` | `PDF` | — |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-146"></a>

### FL PDF To Images

Workflow ID `FL_PDFToImages` · Menu `🏵️Fill Nodes/PDF`

![FL PDF To Images · wiring diagram](../docs-cn/art/node-146.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pdf` | `PDF` | — |
| Required | `dpi` | `INT` | 72 to 600 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-147"></a>

### FL Text To PDF

Workflow ID `FL_TextToPDF` · Menu `🏵️Fill Nodes/PDF`

![FL Text To PDF · wiring diagram](../docs-cn/art/node-147.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Text |
| Required | `page_size` | `COMBO` | Dropdown |
| Required | `font_size` | `INT` | 6 to 36 |
| Required | `margin` | `INT` | 36 to 144 |
| Required | `title` | `STRING` | Text |
| Output 1 | `PDF` | `PDF` | — |

<a name="node-148"></a>

### FL Generate Text

Workflow ID `FL_GenerateText` · Menu `🏵️Fill Nodes/Prompting`

![FL Generate Text · wiring diagram](../docs-cn/art/node-148.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `clip` | `CLIP` | Text encoder |
| Required | `system_prompt` | `STRING` | Text |
| Required | `prompt` | `STRING` | Text |
| Required | `max_length` | `INT` | 1 to 32768 |
| Required | `sampling` | `COMBO` | Dropdown |
| Required | `temperature` | `FLOAT` | 0.01 to 2.0 |
| Required | `top_k` | `INT` | 0 to 1000 |
| Required | `top_p` | `FLOAT` | 0.0 to 1.0 |
| Required | `min_p` | `FLOAT` | 0.0 to 1.0 |
| Required | `repetition_penalty` | `FLOAT` | 0.0 to 5.0 |
| Required | `presence_penalty` | `FLOAT` | 0.0 to 5.0 |
| Required | `seed` | `INT` | Integer |
| Required | `thinking` | `BOOLEAN` | Boolean |
| Output 1 | `generated_text` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-149"></a>

### FL MadLib Generator

Workflow ID `FL_MadLibGenerator` · Menu `🏵️Fill Nodes/Prompting`

![FL MadLib Generator · wiring diagram](../docs-cn/art/node-149.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `template` | `STRING` | Text |
| Required | `delimiter_1` | `STRING` | Text |
| Required | `delimiter_2` | `STRING` | Text |
| Required | `delimiter_3` | `STRING` | Text |
| Required | `delimiter_4` | `STRING` | Text |
| Required | `delimiter_5` | `STRING` | Text |
| Required | `word_list_1` | `STRING` | Text |
| Required | `word_list_2` | `STRING` | Text |
| Required | `word_list_3` | `STRING` | Text |
| Required | `word_list_4` | `STRING` | Text |
| Required | `word_list_5` | `STRING` | Text |
| Optional | `seed` | `INT` | Integer |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-150"></a>

### FL Prompt Basic

Workflow ID `FL_PromptBasic` · Menu `🏵️Fill Nodes/Prompting`

![FL Prompt Basic · wiring diagram](../docs-cn/art/node-150.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `prepend` | `STRING` | Text |
| Required | `prompt` | `STRING` | Text |
| Required | `append` | `STRING` | Text |
| Output 1 | `STRING` | `STRING` | Text |

[Node index](nodes.md) · [Previous](ports-14.md) · [Next](ports-16.md)
