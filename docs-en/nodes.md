# Fill Nodes · Node index

[Back to README](../README.en.md) · [简体中文](../docs-cn/nodes.md)

Nodes are grouped by ComfyUI menu. Select a node for its wiring diagram, parameters and outputs. Use the exact `class_type` in API workflows.

Solid lines indicate required inputs and outputs. Dashed lines indicate optional inputs. Diagrams show up to four ports per group. The tables list every port in order.

<details>
<summary>Jump to a menu</summary>

- [Fill Nodes/Conditioning](#group-1) (2)
- [Fill Nodes/Ksamplers](#group-2) (1)
- [Fill Nodes/VFX](#group-3) (4)
- [Fill Nodes/VFX/Poster](#group-4) (2)
- [Fill Nodes/VFX/Poster/Internal](#group-5) (2)
- [🎨 FL Path Animator](#group-6) (1)
- [🏵️Fill Nodes/AI](#group-7) (22)
- [🏵️Fill Nodes/API Tools](#group-8) (2)
- [🏵️Fill Nodes/Audio](#group-9) (20)
- [🏵️Fill Nodes/Captioning](#group-10) (12)
- [🏵️Fill Nodes/Discord](#group-11) (1)
- [🏵️Fill Nodes/File Operations](#group-12) (2)
- [🏵️Fill Nodes/GPT](#group-13) (6)
- [🏵️Fill Nodes/Google Drive](#group-14) (3)
- [🏵️Fill Nodes/Hugging Face](#group-15) (4)
- [🏵️Fill Nodes/Image](#group-16) (33)
- [🏵️Fill Nodes/Kartel](#group-17) (2)
- [🏵️Fill Nodes/Ksamplers](#group-18) (14)
- [🏵️Fill Nodes/Loaders](#group-19) (3)
- [🏵️Fill Nodes/Model](#group-20) (1)
- [🏵️Fill Nodes/PDF](#group-21) (10)
- [🏵️Fill Nodes/Prompting](#group-22) (6)
- [🏵️Fill Nodes/Utility](#group-23) (25)
- [🏵️Fill Nodes/VFX](#group-24) (25)
- [🏵️Fill Nodes/Video](#group-25) (12)
- [🏵️Fill Nodes/WIP](#group-26) (13)
- [🏵️Fill Nodes/experiments](#group-27) (5)
- [🏵️Fill Nodes/games](#group-28) (2)
- [🏵️Fill Nodes/utility](#group-29) (1)

</details>

<a name="group-1"></a>

### Fill Nodes/Conditioning

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FL Krea Reference](ports-01.md#node-1) | `FL_KreaReference` | 9 / 0 | `FL_KREA_REFERENCE` |
| [FL Krea Reference Guider](ports-01.md#node-2) | `FL_KreaReferenceGuider` | 4 / 3 | `GUIDER` · `MODEL` · `CONDITIONING` |

<a name="group-2"></a>

### Fill Nodes/Ksamplers

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FL KSampler SEG Krea](ports-01.md#node-3) | `FL_KsamplerSEG_Krea` | 7 / 0 | `MODEL` · `SEG_REGIONS` · `CONDITIONING` |

<a name="group-3"></a>

### Fill Nodes/VFX

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FL Layered Parallax](ports-01.md#node-4) | `FL_LayeredParallax` | 9 / 11 | `IMAGE` |
| [FL Parallax Depth Sources](ports-01.md#node-5) | `FL_ParallaxDepthSources` | 2 / 0 | `IMAGE` |
| [FL Parallax Layer](ports-01.md#node-6) | `FL_ParallaxLayer` | 6 / 1 | `FL_PARALLAX_LAYER` · `IMAGE` |
| [FL Parallax Stack From RGBA Batch](ports-01.md#node-7) | `FL_ParallaxStackFromBatch` | 3 / 0 | `FL_PARALLAX_STACK` |

<a name="group-4"></a>

### Fill Nodes/VFX/Poster

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FL Image Layer Planner](ports-01.md#node-8) | `FL_PosterLayerPlanner` | 5 / 2 | `FL_POSTER_LAYER_PLAN` · `STRING` |
| [FL Poster Layers](ports-01.md#node-9) | `FL_PosterLayers` | 11 / 0 | `FL_PARALLAX_STACK` |

<a name="group-5"></a>

### Fill Nodes/VFX/Poster/Internal

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FL\_PosterLayerAsset](ports-01.md#node-10) | `FL_PosterLayerAsset` | 2 / 0 | `FL_POSTER_LAYER_ASSET` |
| [FL\_PosterLayerStack](ports-02.md#node-11) | `FL_PosterLayerStack` | 3 / 0 | `FL_PARALLAX_STACK` |

<a name="group-6"></a>

### 🎨 FL Path Animator

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FL Path Animator](ports-02.md#node-12) | `FL_PathAnimator` | 7 / 8 | `IMAGE` · `MASK` · `STRING` |

<a name="group-7"></a>

### 🏵️Fill Nodes/AI

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FL Fal Gemini Image Edit](ports-02.md#node-13) | `FL_Fal_Gemini_ImageEdit` | 9 / 11 | `IMAGE` · `STRING` |
| [FL Fal GPT-Image-2 Edit](ports-02.md#node-14) | `FL_Fal_GPTImage2_Edit` | 11 / 3 | `IMAGE` · `STRING` |
| [FL Fal Kling AI Avatar](ports-02.md#node-15) | `FL_Fal_Kling_AIAvatar` | 5 / 1 | `IMAGE` · `AUDIO` · `STRING` |
| [FL Fal Kontext API](ports-02.md#node-16) | `FL_Fal_Kontext` | 10 / 3 | `IMAGE` · `STRING` |
| [FL Fal Pixverse API](ports-02.md#node-17) | `FL_Fal_Pixverse` | 8 / 4 | `IMAGE` · `STRING` |
| [FL Fal Pixverse LipSync](ports-02.md#node-18) | `FL_Fal_Pixverse_LipSync` | 5 / 3 | `IMAGE` · `AUDIO` · `STRING` |
| [FL Fal Pixverse Transition](ports-02.md#node-19) | `FL_Fal_Pixverse_Transition` | 8 / 4 | `IMAGE` · `STRING` |
| [FL Fal Seedance 2.0 Reference to Video](ports-02.md#node-20) | `FL_Fal_Seedance2_ReferenceToVideo` | 9 / 2 | `VIDEO` · `STRING` · `INT` |
| [FL Fal Seedance i2v](ports-03.md#node-21) | `FL_Fal_Seedance_i2v` | 11 / 0 | `IMAGE` · `STRING` |
| [FL Fal Seedream Edit](ports-03.md#node-22) | `FL_Fal_Seedream_Edit` | 7 / 15 | `IMAGE` · `STRING` |
| [FL Fal SeedVR Upscale](ports-03.md#node-23) | `FL_Fal_SeedVR_Upscale` | 4 / 0 | `IMAGE` · `STRING` · `INT` |
| [FL Fal Sora 2](ports-03.md#node-24) | `FL_Fal_Sora` | 8 / 1 | `IMAGE` · `AUDIO` · `STRING` |
| [FL Gemini Image Editor](ports-03.md#node-25) | `FL_GeminiImageEditor` | 9 / 5 | `IMAGE` · `STRING` |
| [FL Gemini Image Gen ADV](ports-03.md#node-26) | `FL_GeminiImageGenADV` | 9 / 3 | `IMAGE` · `STRING` |
| [FL Gemini Text API](ports-03.md#node-27) | `FL_GeminiTextAPI` | 6 / 8 | `STRING` |
| [FL Gemini Video Captioner](ports-03.md#node-28) | `FL_GeminiVideoCaptioner` | 12 / 3 | `STRING` · `IMAGE` |
| [FL Hedra API](ports-03.md#node-29) | `FL_Hedra_API` | 6 / 2 | `IMAGE` · `STRING` |
| [FL PixVerse API](ports-03.md#node-30) | `FL_PixVerseAPI` | 10 / 3 | `IMAGE` · `STRING` |
| [FL Runway Act2](ports-04.md#node-31) | `FL_RunwayAct2` | 4 / 11 | `IMAGE` · `STRING` |
| [FL Runway Image API](ports-04.md#node-32) | `FL_RunwayImageAPI` | 4 / 12 | `IMAGE` · `STRING` |
| [FL Vertex Gemini 2.5 Flash Image](ports-04.md#node-33) | `FL_VertexGemini25FlashImage` | 5 / 3 | `IMAGE` · `STRING` |
| [FL Vertex Veo3](ports-04.md#node-34) | `FL_Veo3VideoGen` | 8 / 4 | `IMAGE` · `STRING` |

<a name="group-8"></a>

### 🏵️Fill Nodes/API Tools

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FL API Base64 Image Loader](ports-04.md#node-35) | `FL_API_Base64_ImageLoader` | 4 / 4 | `IMAGE` · `INT` · `STRING` |
| [FL API Image Saver](ports-04.md#node-36) | `FL_API_ImageSaver` | 7 / 0 | `STRING` |

<a name="group-9"></a>

### 🏵️Fill Nodes/Audio

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FL Audio Beat Prompt Envelope](ports-04.md#node-37) | `FL_Audio_Beat_Prompt_Envelope` | 11 / 0 | `FL_PROMPT_ENVELOPE` · `FL_AUDIO_ENVELOPE` · `STRING` |
| [FL Audio Beat Prompt Schedule](ports-04.md#node-38) | `FL_Audio_Beat_Prompt_Schedule` | 15 / 3 | `FL_PROMPT_SCHEDULE` · `INT` · `AUDIO` … |
| [FL Audio Beat Visualizer](ports-04.md#node-39) | `FL_Audio_Beat_Visualizer` | 1 / 5 | `IMAGE` |
| [FL Audio BPM Analyzer](ports-04.md#node-40) | `FL_Audio_BPM_Analyzer` | 1 / 2 | `AUDIO` · `FLOAT` · `STRING` … |
| [FL Audio Crop](ports-05.md#node-41) | `FL_Audio_Crop` | 3 / 0 | `AUDIO` |
| [FL Audio Drum Detector](ports-05.md#node-42) | `FL_Audio_Drum_Detector` | 1 / 4 | `STRING` |
| [FL Audio Envelope Prompt](ports-05.md#node-43) | `FL_Audio_Envelope_Prompt` | 7 / 0 | `FL_PROMPT_ENVELOPE` · `STRING` |
| [FL Audio Envelope Visualizer](ports-05.md#node-44) | `FL_Audio_Envelope_Visualizer` | 1 / 4 | `IMAGE` |
| [FL Audio Frame Calculator](ports-05.md#node-45) | `FL_AudioFrameCalculator` | 2 / 0 | `INT` |
| [FL Audio Music Video Sequencer](ports-05.md#node-46) | `FL_Audio_Music_Video_Sequencer` | 3 / 7 | `STRING` · `INT` |
| [FL Audio Reactive Brightness](ports-05.md#node-47) | `FL_Audio_Reactive_Brightness` | 2 / 5 | `IMAGE` |
| [FL Audio Reactive Edge Glow](ports-05.md#node-48) | `FL_Audio_Reactive_Edge_Glow` | 2 / 6 | `IMAGE` |
| [FL Audio Reactive Envelope](ports-05.md#node-49) | `FL_Audio_Reactive_Envelope` | 2 / 12 | `FL_AUDIO_ENVELOPE` |
| [FL Audio Reactive Saturation](ports-05.md#node-50) | `FL_Audio_Reactive_Saturation` | 2 / 4 | `IMAGE` |
| [FL Audio Reactive Scale](ports-06.md#node-51) | `FL_Audio_Reactive_Scale` | 2 / 5 | `IMAGE` |
| [FL Audio Reactive Speed](ports-06.md#node-52) | `FL_Audio_Reactive_Speed` | 2 / 5 | `IMAGE` |
| [FL Audio Segment Extractor](ports-06.md#node-53) | `FL_Audio_Segment_Extractor` | 4 / 2 | `AUDIO` · `INT` |
| [FL Audio Separation](ports-06.md#node-54) | `FL_Audio_Separation` | 1 / 3 | `AUDIO` |
| [FL Audio Shot Iterator](ports-06.md#node-55) | `FL_Audio_Shot_Iterator` | 2 / 0 | `INT` · `FLOAT` · `BOOLEAN` |
| [FL Prompt Reference Library](ports-06.md#node-56) | `FL_Prompt_Reference_Library` | 1 / 0 | `FL_PROMPT_REFERENCES` |

<a name="group-10"></a>

### 🏵️Fill Nodes/Captioning

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FL Caption Saver V2](ports-06.md#node-57) | `FL_CaptionSaver_V2` | 5 / 5 | `STRING` |
| [FL Caption To CSV](ports-06.md#node-58) | `FL_CaptionToCSV` | 1 / 0 | `CSV` |
| [FL CSV Extractor](ports-06.md#node-59) | `FL_CSVExtractor` | 3 / 1 | `STRING` · `INT` |
| [FL Image Caption Layout](ports-06.md#node-60) | `FL_ImageCaptionLayout` | 6 / 0 | `IMAGE` |
| [FL Image Caption Layout PDF](ports-07.md#node-61) | `FL_ImageCaptionLayoutPDF` | 9 / 0 | `STRING` · `IMAGE` · `PDF` |
| [FL Image Caption Saver](ports-07.md#node-62) | `FL_ImageCaptionSaver` | 4 / 0 | `STRING` |
| [FL Load CSV](ports-07.md#node-63) | `FL_LoadCSV` | 1 / 0 | `CSV` · `INT` |
| [FL Mirror And Append Captions](ports-07.md#node-64) | `FL_MirrorAndAppendCaptions` | 5 / 0 | `STRING` |
| [FL Ollama Captioner by Cosmic](ports-07.md#node-65) | `FL_OllamaCaptioner` | 6 / 0 | `STRING` |
| [FL Save CSV](ports-07.md#node-66) | `FL_SaveCSV` | 3 / 0 | Output node |
| [FL Video Caption Saver](ports-07.md#node-67) | `FL_VideoCaptionSaver` | 8 / 0 | `STRING` |
| [FL Word Frequency Graph](ports-07.md#node-68) | `FL_WordFrequencyGraph` | 8 / 0 | `IMAGE` |

<a name="group-11"></a>

### 🏵️Fill Nodes/Discord

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FL Kytra Discord Webhook](ports-07.md#node-69) | `FL_SendToDiscordWebhook` | 6 / 1 | `STRING` |

<a name="group-12"></a>

### 🏵️Fill Nodes/File Operations

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FL Zip Directory](ports-07.md#node-70) | `FL_ZipDirectory` | 2 / 0 | `ZIP` |
| [FL\_ZipSave](ports-08.md#node-71) | `FL_ZipSave` | 3 / 0 | `STRING` |

<a name="group-13"></a>

### 🏵️Fill Nodes/GPT

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FL Dalle 3](ports-08.md#node-72) | `FL_Dalle3` | 7 / 2 | `IMAGE` · `INT` · `STRING` |
| [FL GPT Captions](ports-08.md#node-73) | `FL_GPT_Vision` | 9 / 3 | `STRING` |
| [FL GPT Image-1](ports-08.md#node-74) | `FL_GPT_Image1` | 7 / 5 | `IMAGE` · `STRING` |
| [FL GPT Image1 ADV](ports-08.md#node-75) | `FL_GPT_Image1_ADV` | 7 / 2 | `IMAGE` · `STRING` |
| [FL GPT Text](ports-08.md#node-76) | `FL_GPT_Text` | 9 / 4 | `STRING` |
| [FL Simple GPT Vision](ports-08.md#node-77) | `FL_SimpleGPTVision` | 7 / 1 | `STRING` |

<a name="group-14"></a>

### 🏵️Fill Nodes/Google Drive

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FL Google Cloud Storage Uploader](ports-08.md#node-78) | `FL_GoogleCloudStorage` | 12 / 1 | `STRING` |
| [FL Google Drive Downloader](ports-08.md#node-79) | `FL_GoogleDriveDownloader` | 2 / 0 | `STRING` |
| [FL Google Drive Image Downloader](ports-08.md#node-80) | `FL_GoogleDriveImageDownloader` | 3 / 0 | `IMAGE` |

<a name="group-15"></a>

### 🏵️Fill Nodes/Hugging Face

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FL HF Character](ports-09.md#node-81) | `FL_HF_Character` | 8 / 5 | `STRING` |
| [FL HF Dataset Downloader](ports-09.md#node-82) | `FL_HFDatasetDownloader` | 5 / 0 | `STRING` |
| [FL HF Uploader Absolute](ports-09.md#node-83) | `FL_HF_UploaderAbsolute` | 5 / 5 | `STRING` |
| [FL HFHub Model Uploader](ports-09.md#node-84) | `FL_HFHubModelUploader` | 7 / 7 | `STRING` |

<a name="group-16"></a>

### 🏵️Fill Nodes/Image

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FL Anime Line Extractor](ports-09.md#node-85) | `FL_AnimeLineExtractor` | 6 / 0 | `IMAGE` |
| [FL Apply Mask](ports-09.md#node-86) | `FL_ApplyMask` | 3 / 0 | `IMAGE` |
| [FL Black Frame Reject](ports-09.md#node-87) | `FL_BlackFrameReject` | 3 / 3 | `IMAGE` · `INT` |
| [FL CoTracker](ports-09.md#node-88) | `FL_CoTracker` | 4 / 5 | `STRING` · `IMAGE` |
| [FL Create Shape Image On Path](ports-09.md#node-89) | `FL_CreateShapeImageOnPath` | 10 / 4 | `IMAGE` · `MASK` |
| [FL Image Add Noise](ports-09.md#node-90) | `FL_ImageAddNoise` | 3 / 0 | `IMAGE` |
| [FL Image Add To Batch](ports-10.md#node-91) | `FL_ImageAddToBatch` | 2 / 0 | `IMAGE` |
| [FL Image Adjuster](ports-10.md#node-92) | `FL_ImageAdjuster` | 6 / 0 | `IMAGE` |
| [FL Image Aspect Cropper](ports-10.md#node-93) | `FL_ImageAspectCropper` | 3 / 0 | `IMAGE` |
| [FL Image Batch](ports-10.md#node-94) | `FL_ImageBatch` | 3 / 0 | `IMAGE` |
| [FL Image Batch To Grid](ports-10.md#node-95) | `FL_ImageBatchToGrid` | 2 / 0 | `IMAGE` |
| [FL Image Batch To Image List](ports-10.md#node-96) | `FL_ImageBatchToImageList` | 1 / 0 | `IMAGE` |
| [FL Image Blank](ports-10.md#node-97) | `FL_ImageBlank` | 5 / 0 | `IMAGE` |
| [FL Image Crop](ports-10.md#node-98) | `FL_ImageCrop` | 3 / 0 | `IMAGE` |
| [FL Image List To Image Batch](ports-10.md#node-99) | `FL_ImageListToImageBatch` | 1 / 0 | `IMAGE` |
| [FL Image Notes](ports-10.md#node-100) | `FL_ImageNotes` | 7 / 0 | `IMAGE` |
| [FL Image Overlay](ports-11.md#node-101) | `FL_ImageOverlay` | 13 / 0 | `IMAGE` |
| [FL Image Picker](ports-11.md#node-102) | `FL_ImagePicker` | 2 / 0 | `IMAGE` · `STRING` |
| [FL Image Randomizer](ports-11.md#node-103) | `FL_ImageRandomizer` | 4 / 0 | `IMAGE` · `PATH` · `STRING` |
| [FL Image Replace](ports-11.md#node-104) | `FL_ImageReplace` | 4 / 2 | `IMAGE` · `MASK` |
| [FL Image Selector](ports-11.md#node-105) | `FL_ImageSelector` | 2 / 0 | `IMAGE` |
| [FL Image Size](ports-11.md#node-106) | `FL_ImageDimensionDisplay` | 1 / 0 | `STRING` |
| [FL Image Slicer](ports-11.md#node-107) | `FL_ImageSlicer` | 3 / 0 | `IMAGE` |
| [FL Image To Mask](ports-11.md#node-108) | `FL_ImageToMask` | 2 / 0 | `MASK` |
| [FL Load Image](ports-11.md#node-109) | `FL_LoadImage` | 1 / 5 | `IMAGE` · `STRING` |
| [FL Padding Remover](ports-11.md#node-110) | `FL_PaddingRemover` | 7 / 0 | `IMAGE` |
| [FL Region PNG Overlay](ports-12.md#node-111) | `FL_RegionPNGOverlay` | 13 / 0 | `IMAGE` |
| [FL Replace Color](ports-12.md#node-112) | `FL_ReplaceColor` | 6 / 0 | `IMAGE` |
| [FL Save And Display Image](ports-12.md#node-113) | `FL_SaveAndDisplayImage` | 2 / 0 | `IMAGE` |
| [FL Save Images](ports-12.md#node-114) | `FL_SaveImages` | 6 / 1 | `STRING` |
| [FL Save RGBA Animated WebP](ports-12.md#node-115) | `FL_SaveRGBAAnimatedWebP` | 7 / 0 | Output node |
| [FL Save WebM](ports-12.md#node-116) | `FL_SaveWebM` | 7 / 1 | `STRING` |
| [FL Save WebP Image](ports-12.md#node-117) | `FL_SaveWebPImage(SaveImage)` | 3 / 0 | `IMAGE` · `STRING` |

<a name="group-17"></a>

### 🏵️Fill Nodes/Kartel

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FL Kartel Job Input](ports-12.md#node-118) | `FL_KartelJobInput` | 6 / 0 | `STRING` · `INT` · `FLOAT` … |
| [FL Kartel Job Output](ports-12.md#node-119) | `FL_KartelJobOutput` | 3 / 3 | Output node |

<a name="group-18"></a>

### 🏵️Fill Nodes/Ksamplers

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FL Context Window KSampler](ports-12.md#node-120) | `FL_KsamplerContextWindow` | 22 / 2 | `MODEL` · `CONDITIONING` · `LATENT` … |
| [FL KSampler Basic](ports-13.md#node-121) | `FL_KsamplerBasic` | 9 / 3 | `MODEL` · `CONDITIONING` · `LATENT` … |
| [FL KSampler Plus](ports-13.md#node-122) | `FL_KsamplerPlus` | 15 / 3 | `MODEL` · `CONDITIONING` · `LATENT` … |
| [FL KSampler Plus V2](ports-13.md#node-123) | `FL_KsamplerPlusV2` | 17 / 3 | `MODEL` · `CONDITIONING` · `LATENT` … |
| [FL KSampler SEG](ports-13.md#node-124) | `FL_KsamplerSEG` | 12 / 0 | `LATENT` |
| [FL KSampler SEG Advanced](ports-13.md#node-125) | `FL_KsamplerSEGAdvanced` | 15 / 0 | `LATENT` |
| [FL KSampler SEG Captioner](ports-13.md#node-126) | `FL_KsamplerSEG_Captioner` | 12 / 1 | `SEG_REGIONS` · `IMAGE` |
| [FL KSampler SEG Encoder](ports-13.md#node-127) | `FL_KsamplerSEG_Encoder` | 4 / 0 | `SEG_REGIONS` |
| [FL KSampler SEG Regions](ports-13.md#node-128) | `FL_KsamplerSEG_Regions` | 10 / 7 | `SEG_REGIONS` · `IMAGE` · `INT` |
| [FL KSampler Settings](ports-13.md#node-129) | `FL_KsamplerSettings` | 2 / 9 | `INT` · `FLOAT` · `COMBO` |
| [FL KSampler Sigma](ports-13.md#node-130) | `FL_KsamplerSigma` | 11 / 3 | `MODEL` · `CONDITIONING` · `LATENT` … |
| [FL KSampler XYZ Plot](ports-14.md#node-131) | `FL_KSamplerXYZPlot` | 17 / 3 | `IMAGE` |
| [FL Sampler String XYZ](ports-14.md#node-132) | `FL_SamplerStrings` | 45 / 0 | `STRING` |
| [FL Scheduler String XYZ](ports-14.md#node-133) | `FL_SchedulerStrings` | 9 / 0 | `STRING` |

<a name="group-19"></a>

### 🏵️Fill Nodes/Loaders

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FL Node Loader](ports-14.md#node-134) | `FL_NodeLoader` | 1 / 0 | `TRIGGER` |
| [FL Node Pack Loader](ports-14.md#node-135) | `FL_NodePackLoader` | 1 / 0 | `TRIGGER` |
| [FL Upscale Model](ports-14.md#node-136) | `FL_UpscaleModel` | 6 / 0 | `IMAGE` |

<a name="group-20"></a>

### 🏵️Fill Nodes/Model

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FL Model Difference to LoRA](ports-14.md#node-137) | `FL_ModelDifferenceLoraSave` | 5 / 0 | `STRING` |

<a name="group-21"></a>

### 🏵️Fill Nodes/PDF

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FL Bulk PDF Loader](ports-14.md#node-138) | `FL_BulkPDFLoader` | 1 / 0 | `PDF` |
| [FL Images To PDF](ports-14.md#node-139) | `FL_ImagesToPDF` | 3 / 0 | `PDF` |
| [FL PDF Encryptor](ports-14.md#node-140) | `FL_PDFEncryptor` | 4 / 7 | `PDF` |
| [FL PDF Image Extractor](ports-15.md#node-141) | `FL_PDFImageExtractor` | 3 / 0 | `IMAGE` |
| [FL PDF Loader](ports-15.md#node-142) | `FL_PDFLoader` | 1 / 0 | `PDF` |
| [FL PDF Merger](ports-15.md#node-143) | `FL_PDFMerger` | 2 / 0 | `PDF` |
| [FL PDF Saver](ports-15.md#node-144) | `FL_PDFSaver` | 3 / 0 | `STRING` |
| [FL PDF Text Extractor](ports-15.md#node-145) | `FL_PDFTextExtractor` | 1 / 0 | `STRING` |
| [FL PDF To Images](ports-15.md#node-146) | `FL_PDFToImages` | 2 / 0 | `IMAGE` |
| [FL Text To PDF](ports-15.md#node-147) | `FL_TextToPDF` | 5 / 0 | `PDF` |

<a name="group-22"></a>

### 🏵️Fill Nodes/Prompting

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FL Generate Text](ports-15.md#node-148) | `FL_GenerateText` | 13 / 0 | `STRING` |
| [FL MadLib Generator](ports-15.md#node-149) | `FL_MadLibGenerator` | 11 / 1 | `STRING` |
| [FL Prompt Basic](ports-15.md#node-150) | `FL_PromptBasic` | 3 / 0 | `STRING` |
| [FL Prompt Multi](ports-16.md#node-151) | `FL_PromptMulti` | 2 / 1 | `STRING` |
| [FL Prompt Selector](ports-16.md#node-152) | `FL_PromptSelector` | 4 / 0 | `STRING` |
| [FL Prompt Selector Basic](ports-16.md#node-153) | `FL_PromptSelectorBasic` | 2 / 0 | `STRING` |

<a name="group-23"></a>

### 🏵️Fill Nodes/Utility

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FL Clip Scanner (Kytra)](ports-16.md#node-154) | `FL_ClipScanner` | 2 / 0 | `STRING` |
| [FL Directory Crawl](ports-16.md#node-155) | `FL_DirectoryCrawl` | 4 / 0 | `IMAGE` · `STRING` |
| [FL Float](ports-16.md#node-156) | `FL_Float` | 1 / 0 | `FLOAT` |
| [FL Float to Int](ports-16.md#node-157) | `FL_FloatToInt` | 2 / 0 | `INT` |
| [FL Inpaint Crop](ports-16.md#node-158) | `FL_InpaintCrop` | 10 / 1 | `STITCH` · `IMAGE` · `MASK` |
| [FL Inpaint Stitch](ports-16.md#node-159) | `FL_Inpaint_Stitch` | 2 / 0 | `IMAGE` |
| [FL Int to Float](ports-16.md#node-160) | `FL_IntToFloat` | 1 / 0 | `FLOAT` |
| [FL JavaScript](ports-17.md#node-161) | `FL_JS` | 2 / 0 | No outputs |
| [FL Math](ports-17.md#node-162) | `FL_Math` | 4 / 0 | `INT` · `FLOAT` |
| [FL Model Inspector](ports-17.md#node-163) | `FL_ModelInspector` | 4 / 0 | `STRING` · `MODEL` |
| [FL Padding](ports-17.md#node-164) | `FL_Padding` | 9 / 0 | `IMAGE` |
| [FL Paste By Mask](ports-17.md#node-165) | `FL_PasteByMask` | 6 / 1 | `IMAGE` |
| [FL Paste On Canvas](ports-17.md#node-166) | `FL_PasteOnCanvas` | 11 / 2 | `IMAGE` |
| [FL Path Type Checker](ports-17.md#node-167) | `FL_PathTypeChecker` | 1 / 0 | `PATH` |
| [FL Random Number](ports-17.md#node-168) | `FL_RandomNumber` | 0 / 3 | `INT` · `FLOAT` |
| [FL SDUltimate Slices](ports-17.md#node-169) | `FL_SDUltimate_Slices` | 3 / 0 | `IMAGE` · `INT` · `FLOAT` |
| [FL Separate Mask Components](ports-17.md#node-170) | `FL_SeparateMaskComponents` | 1 / 0 | `IMAGE` · `MASK_MAPPING` |
| [FL Show Text](ports-18.md#node-171) | `FL_ShowText` | 1 / 0 | `STRING` |
| [FL String To Lora Name](ports-18.md#node-172) | `FL_StringToLoraName` | 1 / 0 | `COMBO` |
| [FL Switch](ports-18.md#node-173) | `FL_Switch` | 3 / 0 | `*` |
| [FL Switch Big](ports-18.md#node-174) | `FL_Switch_Big` | 7 / 5 | `*` |
| [FL System Check](ports-18.md#node-175) | `FL_SystemCheck` | 0 / 0 | Output node |
| [FL Unload All Models](ports-18.md#node-176) | `FL_UnloadAllModels` | 1 / 0 | `*` |
| [FL Unload Model](ports-18.md#node-177) | `FL_UnloadModel` | 1 / 1 | `*` |
| [FL Video CropMask](ports-18.md#node-178) | `FL_VideoCropMask` | 6 / 0 | `IMAGE` · `CROP_DATA` |

<a name="group-24"></a>

### 🏵️Fill Nodes/VFX

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FL Ascii](ports-18.md#node-179) | `FL_Ascii` | 6 / 4 | `IMAGE` |
| [FL Depth Blur](ports-18.md#node-180) | `FL_DepthBlur` | 17 / 1 | `IMAGE` · `MASK` |
| [FL Dither](ports-19.md#node-181) | `FL_Dither` | 3 / 0 | `IMAGE` |
| [FL Glitch](ports-19.md#node-182) | `FL_Glitch` | 1 / 7 | `IMAGE` |
| [FL Halftone](ports-19.md#node-183) | `FL_HalftonePattern` | 1 / 2 | `IMAGE` |
| [FL Hexagonal Pattern](ports-19.md#node-184) | `FL_HexagonalPattern` | 1 / 6 | `IMAGE` |
| [FL Image Collage](ports-19.md#node-185) | `FL_ImageCollage` | 4 / 0 | `IMAGE` |
| [FL Image Pixelator](ports-19.md#node-186) | `FL_ImagePixelator` | 1 / 7 | `IMAGE` |
| [FL Infinite Zoom](ports-19.md#node-187) | `FL_InfiniteZoom` | 1 / 10 | `IMAGE` |
| [FL Interactive Scan FX](ports-19.md#node-188) | `FL_InteractiveScanFX` | 14 / 0 | `IMAGE` · `MASK` · `STRING` |
| [FL Paper Drawn](ports-19.md#node-189) | `FL_PaperDrawn` | 1 / 9 | `IMAGE` |
| [FL Pixel Art](ports-19.md#node-190) | `FL_PixelArtShader` | 1 / 9 | `IMAGE` |
| [FL PixelSort](ports-20.md#node-191) | `FL_PixelSort` | 1 / 4 | `IMAGE` |
| [FL Retro Effect](ports-20.md#node-192) | `FL_RetroEffect` | 1 / 4 | `IMAGE` |
| [FL Ripple](ports-20.md#node-193) | `FL_Ripple` | 1 / 10 | `IMAGE` |
| [FL Scan Analysis](ports-20.md#node-194) | `FL_ScanAnalysis` | 2 / 3 | `FL_SCAN_ANALYSIS` |
| [FL Scan Audio Edit](ports-20.md#node-195) | `FL_ScanAudioEdit` | 16 / 1 | `IMAGE` · `MASK` · `STRING` |
| [FL Scan Video Detections](ports-20.md#node-196) | `FL_ScanVideoDetections` | 3 / 2 | `MASK` · `FL_SCAN_TRACKS` |
| [FL Scan Video Section](ports-20.md#node-197) | `FL_ScanVideoSection` | 3 / 0 | `IMAGE` |
| [FL Shadertoy](ports-20.md#node-198) | `FL_Shadertoy` | 5 / 4 | `IMAGE` |
| [FL Street Scan Composite](ports-20.md#node-199) | `FL_StreetScanComposite` | 14 / 3 | `IMAGE` · `MASK` |
| [FL Text Overlay](ports-20.md#node-200) | `FL_TextOverlayNode` | 10 / 0 | `IMAGE` |
| [FL Voxel Normal Relief](ports-21.md#node-201) | `FL_VoxelNormalRelief` | 8 / 0 | `IMAGE` |
| [FL\_ScanAnalysisCollect](ports-21.md#node-202) | `FL_ScanAnalysisCollect` | 1 / 0 | `FL_SCAN_ANALYSIS` |
| [FL\_ScanVideoShots](ports-21.md#node-203) | `FL_ScanVideoShots` | 1 / 1 | `IMAGE` |

<a name="group-25"></a>

### 🏵️Fill Nodes/Video

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FL FILM Frame Interpolation](ports-21.md#node-204) | `FL_FILM` | 2 / 0 | `IMAGE` |
| [FL Load Video](ports-21.md#node-205) | `FL_LoadVideo` | 2 / 0 | `IMAGE` · `AUDIO` · `VIDEO` … |
| [FL ProRes Video](ports-21.md#node-206) | `FL_ProResVideo` | 4 / 0 | `STRING` |
| [FL RIFE Frame Interpolation](ports-21.md#node-207) | `FL_RIFE` | 4 / 0 | `IMAGE` |
| [FL Video Batch Splitter](ports-21.md#node-208) | `FL_VideoBatchSplitter` | 3 / 0 | `IMAGE` |
| [FL Video Cadence](ports-21.md#node-209) | `FL_VideoCadence` | 7 / 0 | `STRING` |
| [FL Video Cadence Compile](ports-21.md#node-210) | `FL_VideoCadenceCompile` | 3 / 0 | `IMAGE` |
| [FL Video Combine](ports-22.md#node-211) | `FL_VideoCombine` | 2 / 1 | `STRING` |
| [FL Video Crossfade](ports-22.md#node-212) | `FL_VideoCrossfade` | 6 / 0 | `IMAGE` |
| [FL Video Cut Detector](ports-22.md#node-213) | `FL_VideoCut` | 10 / 0 | `STRING` |
| [FL Video Picker](ports-22.md#node-214) | `FL_VideoPicker` | 5 / 0 | `IMAGE` · `STRING` |
| [FL Video Trim](ports-22.md#node-215) | `FL_VideoTrim` | 3 / 0 | `IMAGE` |

<a name="group-26"></a>

### 🏵️Fill Nodes/WIP

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FL Animated Shape Patterns](ports-22.md#node-216) | `FL_AnimatedShapePatterns` | 12 / 9 | `IMAGE` · `MASK` |
| [FL Fractal KSampler](ports-22.md#node-217) | `FL_FractalKSampler` | 13 / 1 | `LATENT` · `VAE` |
| [FL LTXV Masked IC-LoRA Guide](ports-22.md#node-218) | `FL_LTXVMaskedICLoRAGuide` | 18 / 1 | `CONDITIONING` · `LATENT` |
| [FL Qwen Image Edit with Strength](ports-22.md#node-219) | `FL_QwenImageEditStrength` | 3 / 7 | `CONDITIONING` |
| [FL Time Line](ports-22.md#node-220) | `FL_TimeLine` | 2 / 6 | `MODEL` |
| [FL Wan First Frame Last Frame](ports-23.md#node-221) | `FL_WanFirstLastFrameToVideo` | 11 / 8 | `CONDITIONING` · `LATENT` |
| [FL Wan Vace To Video Multi Reference](ports-23.md#node-222) | `FL_WanVaceToVideoMultiRef` | 9 / 3 | `CONDITIONING` · `LATENT` · `INT` |
| [FL Wan Video Blender](ports-23.md#node-223) | `FL_WanVideoBlender` | 3 / 0 | `IMAGE` |
| [FL Wan Video Blender 3-Way](ports-23.md#node-224) | `FL_WanVideoBlender3Way` | 4 / 0 | `IMAGE` |
| [FL Wan Video Continuation Blender](ports-23.md#node-225) | `FL_WanVideoContinuationBlender` | 4 / 0 | `IMAGE` |
| [FL Wan Video Continue](ports-23.md#node-226) | `FL_WanVideoContinue` | 4 / 5 | `IMAGE` · `MASK` |
| [FL Workflow Agent](ports-23.md#node-227) | `FL_WF_Agent` | 4 / 1 | Output node |
| [FL Z-Image ControlNet Patch Loader](ports-23.md#node-228) | `FL_ZImageControlNetPatch` | 2 / 3 | `MODEL_PATCH` |

<a name="group-27"></a>

### 🏵️Fill Nodes/experiments

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FL Batch Align](ports-23.md#node-229) | `FL_BatchAlign` | 4 / 0 | `MODEL` |
| [FL Color Picker](ports-23.md#node-230) | `FL_ColorPicker` | 1 / 0 | `STRING` |
| [FL Grad Generator](ports-24.md#node-231) | `FL_GradGenerator` | 5 / 0 | `IMAGE` |
| [FL NFT Generator](ports-24.md#node-232) | `FL_NFTGenerator` | 2 / 0 | `IMAGE` |
| [FL Video Recompose](ports-24.md#node-233) | `FL_VideoRecompose` | 3 / 0 | `IMAGE` |

<a name="group-28"></a>

### 🏵️Fill Nodes/games

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FL BulletHell Game](ports-24.md#node-234) | `FL_BulletHellGame` | 0 / 0 | No outputs |
| [FL Tetris Game](ports-24.md#node-235) | `FL_TetrisGame` | 0 / 0 | No outputs |

<a name="group-29"></a>

### 🏵️Fill Nodes/utility

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FL Random Shape Generator](ports-24.md#node-236) | `FL_RandomShapeGenerator` | 12 / 1 | `IMAGE` · `LATENT` |
