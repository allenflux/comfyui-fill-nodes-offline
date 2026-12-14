<h1 align="center"><img width="100%" src="docs-cn/art/header.svg" alt="Fill Nodes · 让画面亮度随音乐节拍和振幅变化"></h1>

<p align="center"><a href="#catalog"><img src="docs-cn/art/catalog.svg" alt="节点索引" width="144"></a>　<a href="#install"><img src="docs-cn/art/setup.svg" alt="安装指南" width="144"></a>　<a href="https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/165-fill-side-crop.json"><img src="docs-cn/art/example.svg" alt="示例工作流" width="144"></a></p>

用音频节拍与振幅驱动画面的亮度、饱和度和边缘发光，也可按节拍编排提示词。制作音乐视频时，可先预览节拍或包络曲线，再调整视觉效果与音乐的同步关系。

## 使用示例

![载入音乐与画面 → 提取音频包络 → 调节亮度响应强度 → 预览随音乐变化的画面](docs-cn/art/workflow.svg)

<a name="install"></a>

## 安装与定位

接口参考版本 **2.32.5**　·　**236** 个节点　·　部署基线 **Linux x86_64 / Python 3.12 / ComfyUI 0.48.1**

配置好对应的 Registry 后，执行以下命令。`--no-deps` 会跳过依赖安装，运行时使用镜像和包内提供的依赖。

```bash
comfy node install comfyui-fill-nodes-offline@2.32.5 --mode local --no-deps --exit-on-fail
```

重启 ComfyUI 后，在画布上双击并搜索 **FL Krea Reference**。导入 API 工作流时，用下表中的 `class_type` 核对节点标识。

<a name="catalog"></a>

## 节点索引

点击节点名查看接线图。实线表示必填输入或输出，虚线表示可选输入。`COMBO` 表示下拉选择。端口较多时，图中每组展示前四项，完整顺序见图下方的表格。

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [FL Krea Reference](docs-cn/ports-01.md#node-1) | `FL_KreaReference` | 9 / 0 | `FL_KREA_REFERENCE` |
| [FL Krea Reference Guider](docs-cn/ports-01.md#node-2) | `FL_KreaReferenceGuider` | 4 / 3 | `GUIDER` · `MODEL` · `CONDITIONING` |
| [FL KSampler SEG Krea](docs-cn/ports-01.md#node-3) | `FL_KsamplerSEG_Krea` | 7 / 0 | `MODEL` · `SEG_REGIONS` · `CONDITIONING` |
| [FL Layered Parallax](docs-cn/ports-01.md#node-4) | `FL_LayeredParallax` | 9 / 11 | `IMAGE` |
| [FL Parallax Depth Sources](docs-cn/ports-01.md#node-5) | `FL_ParallaxDepthSources` | 2 / 0 | `IMAGE` |
| [FL Parallax Layer](docs-cn/ports-01.md#node-6) | `FL_ParallaxLayer` | 6 / 1 | `FL_PARALLAX_LAYER` · `IMAGE` |
| [FL Parallax Stack From RGBA Batch](docs-cn/ports-01.md#node-7) | `FL_ParallaxStackFromBatch` | 3 / 0 | `FL_PARALLAX_STACK` |
| [FL Image Layer Planner](docs-cn/ports-01.md#node-8) | `FL_PosterLayerPlanner` | 5 / 2 | `FL_POSTER_LAYER_PLAN` · `STRING` |
| [FL Poster Layers](docs-cn/ports-01.md#node-9) | `FL_PosterLayers` | 11 / 0 | `FL_PARALLAX_STACK` |
| [FL\_PosterLayerAsset](docs-cn/ports-01.md#node-10) | `FL_PosterLayerAsset` | 2 / 0 | `FL_POSTER_LAYER_ASSET` |
| [FL\_PosterLayerStack](docs-cn/ports-02.md#node-11) | `FL_PosterLayerStack` | 3 / 0 | `FL_PARALLAX_STACK` |
| [FL Path Animator](docs-cn/ports-02.md#node-12) | `FL_PathAnimator` | 7 / 8 | `IMAGE` · `MASK` · `STRING` |
| [FL Fal Gemini Image Edit](docs-cn/ports-02.md#node-13) | `FL_Fal_Gemini_ImageEdit` | 9 / 11 | `IMAGE` · `STRING` |
| [FL Fal GPT-Image-2 Edit](docs-cn/ports-02.md#node-14) | `FL_Fal_GPTImage2_Edit` | 11 / 3 | `IMAGE` · `STRING` |
| [FL Fal Kling AI Avatar](docs-cn/ports-02.md#node-15) | `FL_Fal_Kling_AIAvatar` | 5 / 1 | `IMAGE` · `AUDIO` · `STRING` |
| [FL Fal Kontext API](docs-cn/ports-02.md#node-16) | `FL_Fal_Kontext` | 10 / 3 | `IMAGE` · `STRING` |
| [FL Fal Pixverse API](docs-cn/ports-02.md#node-17) | `FL_Fal_Pixverse` | 8 / 4 | `IMAGE` · `STRING` |
| [FL Fal Pixverse LipSync](docs-cn/ports-02.md#node-18) | `FL_Fal_Pixverse_LipSync` | 5 / 3 | `IMAGE` · `AUDIO` · `STRING` |
| [FL Fal Pixverse Transition](docs-cn/ports-02.md#node-19) | `FL_Fal_Pixverse_Transition` | 8 / 4 | `IMAGE` · `STRING` |
| [FL Fal Seedance 2.0 Reference to Video](docs-cn/ports-02.md#node-20) | `FL_Fal_Seedance2_ReferenceToVideo` | 9 / 2 | `VIDEO` · `STRING` · `INT` |
| [FL Fal Seedance i2v](docs-cn/ports-03.md#node-21) | `FL_Fal_Seedance_i2v` | 11 / 0 | `IMAGE` · `STRING` |
| [FL Fal Seedream Edit](docs-cn/ports-03.md#node-22) | `FL_Fal_Seedream_Edit` | 7 / 15 | `IMAGE` · `STRING` |
| [FL Fal SeedVR Upscale](docs-cn/ports-03.md#node-23) | `FL_Fal_SeedVR_Upscale` | 4 / 0 | `IMAGE` · `STRING` · `INT` |
| [FL Fal Sora 2](docs-cn/ports-03.md#node-24) | `FL_Fal_Sora` | 8 / 1 | `IMAGE` · `AUDIO` · `STRING` |
| [FL Gemini Image Editor](docs-cn/ports-03.md#node-25) | `FL_GeminiImageEditor` | 9 / 5 | `IMAGE` · `STRING` |
| [FL Gemini Image Gen ADV](docs-cn/ports-03.md#node-26) | `FL_GeminiImageGenADV` | 9 / 3 | `IMAGE` · `STRING` |
| [FL Gemini Text API](docs-cn/ports-03.md#node-27) | `FL_GeminiTextAPI` | 6 / 8 | `STRING` |
| [FL Gemini Video Captioner](docs-cn/ports-03.md#node-28) | `FL_GeminiVideoCaptioner` | 12 / 3 | `STRING` · `IMAGE` |
| [FL Hedra API](docs-cn/ports-03.md#node-29) | `FL_Hedra_API` | 6 / 2 | `IMAGE` · `STRING` |
| [FL PixVerse API](docs-cn/ports-03.md#node-30) | `FL_PixVerseAPI` | 10 / 3 | `IMAGE` · `STRING` |
| [FL Runway Act2](docs-cn/ports-04.md#node-31) | `FL_RunwayAct2` | 4 / 11 | `IMAGE` · `STRING` |
| [FL Runway Image API](docs-cn/ports-04.md#node-32) | `FL_RunwayImageAPI` | 4 / 12 | `IMAGE` · `STRING` |
| [FL Vertex Gemini 2.5 Flash Image](docs-cn/ports-04.md#node-33) | `FL_VertexGemini25FlashImage` | 5 / 3 | `IMAGE` · `STRING` |
| [FL Vertex Veo3](docs-cn/ports-04.md#node-34) | `FL_Veo3VideoGen` | 8 / 4 | `IMAGE` · `STRING` |
| [FL API Base64 Image Loader](docs-cn/ports-04.md#node-35) | `FL_API_Base64_ImageLoader` | 4 / 4 | `IMAGE` · `INT` · `STRING` |
| [FL API Image Saver](docs-cn/ports-04.md#node-36) | `FL_API_ImageSaver` | 7 / 0 | `STRING` |
| [FL Audio Beat Prompt Envelope](docs-cn/ports-04.md#node-37) | `FL_Audio_Beat_Prompt_Envelope` | 11 / 0 | `FL_PROMPT_ENVELOPE` · `FL_AUDIO_ENVELOPE` · `STRING` |
| [FL Audio Beat Prompt Schedule](docs-cn/ports-04.md#node-38) | `FL_Audio_Beat_Prompt_Schedule` | 15 / 3 | `FL_PROMPT_SCHEDULE` · `INT` · `AUDIO` … |
| [FL Audio Beat Visualizer](docs-cn/ports-04.md#node-39) | `FL_Audio_Beat_Visualizer` | 1 / 5 | `IMAGE` |
| [FL Audio BPM Analyzer](docs-cn/ports-04.md#node-40) | `FL_Audio_BPM_Analyzer` | 1 / 2 | `AUDIO` · `FLOAT` · `STRING` … |
| [FL Audio Crop](docs-cn/ports-05.md#node-41) | `FL_Audio_Crop` | 3 / 0 | `AUDIO` |
| [FL Audio Drum Detector](docs-cn/ports-05.md#node-42) | `FL_Audio_Drum_Detector` | 1 / 4 | `STRING` |
| [FL Audio Envelope Prompt](docs-cn/ports-05.md#node-43) | `FL_Audio_Envelope_Prompt` | 7 / 0 | `FL_PROMPT_ENVELOPE` · `STRING` |
| [FL Audio Envelope Visualizer](docs-cn/ports-05.md#node-44) | `FL_Audio_Envelope_Visualizer` | 1 / 4 | `IMAGE` |
| [FL Audio Frame Calculator](docs-cn/ports-05.md#node-45) | `FL_AudioFrameCalculator` | 2 / 0 | `INT` |
| [FL Audio Music Video Sequencer](docs-cn/ports-05.md#node-46) | `FL_Audio_Music_Video_Sequencer` | 3 / 7 | `STRING` · `INT` |
| [FL Audio Reactive Brightness](docs-cn/ports-05.md#node-47) | `FL_Audio_Reactive_Brightness` | 2 / 5 | `IMAGE` |
| [FL Audio Reactive Edge Glow](docs-cn/ports-05.md#node-48) | `FL_Audio_Reactive_Edge_Glow` | 2 / 6 | `IMAGE` |
| [FL Audio Reactive Envelope](docs-cn/ports-05.md#node-49) | `FL_Audio_Reactive_Envelope` | 2 / 12 | `FL_AUDIO_ENVELOPE` |
| [FL Audio Reactive Saturation](docs-cn/ports-05.md#node-50) | `FL_Audio_Reactive_Saturation` | 2 / 4 | `IMAGE` |
| [FL Audio Reactive Scale](docs-cn/ports-06.md#node-51) | `FL_Audio_Reactive_Scale` | 2 / 5 | `IMAGE` |
| [FL Audio Reactive Speed](docs-cn/ports-06.md#node-52) | `FL_Audio_Reactive_Speed` | 2 / 5 | `IMAGE` |
| [FL Audio Segment Extractor](docs-cn/ports-06.md#node-53) | `FL_Audio_Segment_Extractor` | 4 / 2 | `AUDIO` · `INT` |
| [FL Audio Separation](docs-cn/ports-06.md#node-54) | `FL_Audio_Separation` | 1 / 3 | `AUDIO` |
| [FL Audio Shot Iterator](docs-cn/ports-06.md#node-55) | `FL_Audio_Shot_Iterator` | 2 / 0 | `INT` · `FLOAT` · `BOOLEAN` |
| [FL Prompt Reference Library](docs-cn/ports-06.md#node-56) | `FL_Prompt_Reference_Library` | 1 / 0 | `FL_PROMPT_REFERENCES` |
| [FL Caption Saver V2](docs-cn/ports-06.md#node-57) | `FL_CaptionSaver_V2` | 5 / 5 | `STRING` |
| [FL Caption To CSV](docs-cn/ports-06.md#node-58) | `FL_CaptionToCSV` | 1 / 0 | `CSV` |
| [FL CSV Extractor](docs-cn/ports-06.md#node-59) | `FL_CSVExtractor` | 3 / 1 | `STRING` · `INT` |
| [FL Image Caption Layout](docs-cn/ports-06.md#node-60) | `FL_ImageCaptionLayout` | 6 / 0 | `IMAGE` |
| [FL Image Caption Layout PDF](docs-cn/ports-07.md#node-61) | `FL_ImageCaptionLayoutPDF` | 9 / 0 | `STRING` · `IMAGE` · `PDF` |
| [FL Image Caption Saver](docs-cn/ports-07.md#node-62) | `FL_ImageCaptionSaver` | 4 / 0 | `STRING` |
| [FL Load CSV](docs-cn/ports-07.md#node-63) | `FL_LoadCSV` | 1 / 0 | `CSV` · `INT` |
| [FL Mirror And Append Captions](docs-cn/ports-07.md#node-64) | `FL_MirrorAndAppendCaptions` | 5 / 0 | `STRING` |
| [FL Ollama Captioner by Cosmic](docs-cn/ports-07.md#node-65) | `FL_OllamaCaptioner` | 6 / 0 | `STRING` |
| [FL Save CSV](docs-cn/ports-07.md#node-66) | `FL_SaveCSV` | 3 / 0 | 执行终点 |
| [FL Video Caption Saver](docs-cn/ports-07.md#node-67) | `FL_VideoCaptionSaver` | 8 / 0 | `STRING` |
| [FL Word Frequency Graph](docs-cn/ports-07.md#node-68) | `FL_WordFrequencyGraph` | 8 / 0 | `IMAGE` |
| [FL Kytra Discord Webhook](docs-cn/ports-07.md#node-69) | `FL_SendToDiscordWebhook` | 6 / 1 | `STRING` |
| [FL Zip Directory](docs-cn/ports-07.md#node-70) | `FL_ZipDirectory` | 2 / 0 | `ZIP` |
| [FL\_ZipSave](docs-cn/ports-08.md#node-71) | `FL_ZipSave` | 3 / 0 | `STRING` |
| [FL Dalle 3](docs-cn/ports-08.md#node-72) | `FL_Dalle3` | 7 / 2 | `IMAGE` · `INT` · `STRING` |
| [FL GPT Captions](docs-cn/ports-08.md#node-73) | `FL_GPT_Vision` | 9 / 3 | `STRING` |
| [FL GPT Image-1](docs-cn/ports-08.md#node-74) | `FL_GPT_Image1` | 7 / 5 | `IMAGE` · `STRING` |
| [FL GPT Image1 ADV](docs-cn/ports-08.md#node-75) | `FL_GPT_Image1_ADV` | 7 / 2 | `IMAGE` · `STRING` |
| [FL GPT Text](docs-cn/ports-08.md#node-76) | `FL_GPT_Text` | 9 / 4 | `STRING` |
| [FL Simple GPT Vision](docs-cn/ports-08.md#node-77) | `FL_SimpleGPTVision` | 7 / 1 | `STRING` |
| [FL Google Cloud Storage Uploader](docs-cn/ports-08.md#node-78) | `FL_GoogleCloudStorage` | 12 / 1 | `STRING` |
| [FL Google Drive Downloader](docs-cn/ports-08.md#node-79) | `FL_GoogleDriveDownloader` | 2 / 0 | `STRING` |
| [FL Google Drive Image Downloader](docs-cn/ports-08.md#node-80) | `FL_GoogleDriveImageDownloader` | 3 / 0 | `IMAGE` |
| [FL HF Character](docs-cn/ports-09.md#node-81) | `FL_HF_Character` | 8 / 5 | `STRING` |
| [FL HF Dataset Downloader](docs-cn/ports-09.md#node-82) | `FL_HFDatasetDownloader` | 5 / 0 | `STRING` |
| [FL HF Uploader Absolute](docs-cn/ports-09.md#node-83) | `FL_HF_UploaderAbsolute` | 5 / 5 | `STRING` |
| [FL HFHub Model Uploader](docs-cn/ports-09.md#node-84) | `FL_HFHubModelUploader` | 7 / 7 | `STRING` |
| [FL Anime Line Extractor](docs-cn/ports-09.md#node-85) | `FL_AnimeLineExtractor` | 6 / 0 | `IMAGE` |
| [FL Apply Mask](docs-cn/ports-09.md#node-86) | `FL_ApplyMask` | 3 / 0 | `IMAGE` |
| [FL Black Frame Reject](docs-cn/ports-09.md#node-87) | `FL_BlackFrameReject` | 3 / 3 | `IMAGE` · `INT` |
| [FL CoTracker](docs-cn/ports-09.md#node-88) | `FL_CoTracker` | 4 / 5 | `STRING` · `IMAGE` |
| [FL Create Shape Image On Path](docs-cn/ports-09.md#node-89) | `FL_CreateShapeImageOnPath` | 10 / 4 | `IMAGE` · `MASK` |
| [FL Image Add Noise](docs-cn/ports-09.md#node-90) | `FL_ImageAddNoise` | 3 / 0 | `IMAGE` |
| [FL Image Add To Batch](docs-cn/ports-10.md#node-91) | `FL_ImageAddToBatch` | 2 / 0 | `IMAGE` |
| [FL Image Adjuster](docs-cn/ports-10.md#node-92) | `FL_ImageAdjuster` | 6 / 0 | `IMAGE` |
| [FL Image Aspect Cropper](docs-cn/ports-10.md#node-93) | `FL_ImageAspectCropper` | 3 / 0 | `IMAGE` |
| [FL Image Batch](docs-cn/ports-10.md#node-94) | `FL_ImageBatch` | 3 / 0 | `IMAGE` |
| [FL Image Batch To Grid](docs-cn/ports-10.md#node-95) | `FL_ImageBatchToGrid` | 2 / 0 | `IMAGE` |
| [FL Image Batch To Image List](docs-cn/ports-10.md#node-96) | `FL_ImageBatchToImageList` | 1 / 0 | `IMAGE` |
| [FL Image Blank](docs-cn/ports-10.md#node-97) | `FL_ImageBlank` | 5 / 0 | `IMAGE` |
| [FL Image Crop](docs-cn/ports-10.md#node-98) | `FL_ImageCrop` | 3 / 0 | `IMAGE` |
| [FL Image List To Image Batch](docs-cn/ports-10.md#node-99) | `FL_ImageListToImageBatch` | 1 / 0 | `IMAGE` |
| [FL Image Notes](docs-cn/ports-10.md#node-100) | `FL_ImageNotes` | 7 / 0 | `IMAGE` |
| [FL Image Overlay](docs-cn/ports-11.md#node-101) | `FL_ImageOverlay` | 13 / 0 | `IMAGE` |
| [FL Image Picker](docs-cn/ports-11.md#node-102) | `FL_ImagePicker` | 2 / 0 | `IMAGE` · `STRING` |
| [FL Image Randomizer](docs-cn/ports-11.md#node-103) | `FL_ImageRandomizer` | 4 / 0 | `IMAGE` · `PATH` · `STRING` |
| [FL Image Replace](docs-cn/ports-11.md#node-104) | `FL_ImageReplace` | 4 / 2 | `IMAGE` · `MASK` |
| [FL Image Selector](docs-cn/ports-11.md#node-105) | `FL_ImageSelector` | 2 / 0 | `IMAGE` |
| [FL Image Size](docs-cn/ports-11.md#node-106) | `FL_ImageDimensionDisplay` | 1 / 0 | `STRING` |
| [FL Image Slicer](docs-cn/ports-11.md#node-107) | `FL_ImageSlicer` | 3 / 0 | `IMAGE` |
| [FL Image To Mask](docs-cn/ports-11.md#node-108) | `FL_ImageToMask` | 2 / 0 | `MASK` |
| [FL Load Image](docs-cn/ports-11.md#node-109) | `FL_LoadImage` | 1 / 5 | `IMAGE` · `STRING` |
| [FL Padding Remover](docs-cn/ports-11.md#node-110) | `FL_PaddingRemover` | 7 / 0 | `IMAGE` |
| [FL Region PNG Overlay](docs-cn/ports-12.md#node-111) | `FL_RegionPNGOverlay` | 13 / 0 | `IMAGE` |
| [FL Replace Color](docs-cn/ports-12.md#node-112) | `FL_ReplaceColor` | 6 / 0 | `IMAGE` |
| [FL Save And Display Image](docs-cn/ports-12.md#node-113) | `FL_SaveAndDisplayImage` | 2 / 0 | `IMAGE` |
| [FL Save Images](docs-cn/ports-12.md#node-114) | `FL_SaveImages` | 6 / 1 | `STRING` |
| [FL Save RGBA Animated WebP](docs-cn/ports-12.md#node-115) | `FL_SaveRGBAAnimatedWebP` | 7 / 0 | 执行终点 |
| [FL Save WebM](docs-cn/ports-12.md#node-116) | `FL_SaveWebM` | 7 / 1 | `STRING` |
| [FL Save WebP Image](docs-cn/ports-12.md#node-117) | `FL_SaveWebPImage(SaveImage)` | 3 / 0 | `IMAGE` · `STRING` |
| [FL Kartel Job Input](docs-cn/ports-12.md#node-118) | `FL_KartelJobInput` | 6 / 0 | `STRING` · `INT` · `FLOAT` … |
| [FL Kartel Job Output](docs-cn/ports-12.md#node-119) | `FL_KartelJobOutput` | 3 / 3 | 执行终点 |
| [FL Context Window KSampler](docs-cn/ports-12.md#node-120) | `FL_KsamplerContextWindow` | 22 / 2 | `MODEL` · `CONDITIONING` · `LATENT` … |
| [FL KSampler Basic](docs-cn/ports-13.md#node-121) | `FL_KsamplerBasic` | 9 / 3 | `MODEL` · `CONDITIONING` · `LATENT` … |
| [FL KSampler Plus](docs-cn/ports-13.md#node-122) | `FL_KsamplerPlus` | 15 / 3 | `MODEL` · `CONDITIONING` · `LATENT` … |
| [FL KSampler Plus V2](docs-cn/ports-13.md#node-123) | `FL_KsamplerPlusV2` | 17 / 3 | `MODEL` · `CONDITIONING` · `LATENT` … |
| [FL KSampler SEG](docs-cn/ports-13.md#node-124) | `FL_KsamplerSEG` | 12 / 0 | `LATENT` |
| [FL KSampler SEG Advanced](docs-cn/ports-13.md#node-125) | `FL_KsamplerSEGAdvanced` | 15 / 0 | `LATENT` |
| [FL KSampler SEG Captioner](docs-cn/ports-13.md#node-126) | `FL_KsamplerSEG_Captioner` | 12 / 1 | `SEG_REGIONS` · `IMAGE` |
| [FL KSampler SEG Encoder](docs-cn/ports-13.md#node-127) | `FL_KsamplerSEG_Encoder` | 4 / 0 | `SEG_REGIONS` |
| [FL KSampler SEG Regions](docs-cn/ports-13.md#node-128) | `FL_KsamplerSEG_Regions` | 10 / 7 | `SEG_REGIONS` · `IMAGE` · `INT` |
| [FL KSampler Settings](docs-cn/ports-13.md#node-129) | `FL_KsamplerSettings` | 2 / 9 | `INT` · `FLOAT` · `COMBO` |
| [FL KSampler Sigma](docs-cn/ports-13.md#node-130) | `FL_KsamplerSigma` | 11 / 3 | `MODEL` · `CONDITIONING` · `LATENT` … |
| [FL KSampler XYZ Plot](docs-cn/ports-14.md#node-131) | `FL_KSamplerXYZPlot` | 17 / 3 | `IMAGE` |
| [FL Sampler String XYZ](docs-cn/ports-14.md#node-132) | `FL_SamplerStrings` | 45 / 0 | `STRING` |
| [FL Scheduler String XYZ](docs-cn/ports-14.md#node-133) | `FL_SchedulerStrings` | 9 / 0 | `STRING` |
| [FL Node Loader](docs-cn/ports-14.md#node-134) | `FL_NodeLoader` | 1 / 0 | `TRIGGER` |
| [FL Node Pack Loader](docs-cn/ports-14.md#node-135) | `FL_NodePackLoader` | 1 / 0 | `TRIGGER` |
| [FL Upscale Model](docs-cn/ports-14.md#node-136) | `FL_UpscaleModel` | 6 / 0 | `IMAGE` |
| [FL Model Difference to LoRA](docs-cn/ports-14.md#node-137) | `FL_ModelDifferenceLoraSave` | 5 / 0 | `STRING` |
| [FL Bulk PDF Loader](docs-cn/ports-14.md#node-138) | `FL_BulkPDFLoader` | 1 / 0 | `PDF` |
| [FL Images To PDF](docs-cn/ports-14.md#node-139) | `FL_ImagesToPDF` | 3 / 0 | `PDF` |
| [FL PDF Encryptor](docs-cn/ports-14.md#node-140) | `FL_PDFEncryptor` | 4 / 7 | `PDF` |
| [FL PDF Image Extractor](docs-cn/ports-15.md#node-141) | `FL_PDFImageExtractor` | 3 / 0 | `IMAGE` |
| [FL PDF Loader](docs-cn/ports-15.md#node-142) | `FL_PDFLoader` | 1 / 0 | `PDF` |
| [FL PDF Merger](docs-cn/ports-15.md#node-143) | `FL_PDFMerger` | 2 / 0 | `PDF` |
| [FL PDF Saver](docs-cn/ports-15.md#node-144) | `FL_PDFSaver` | 3 / 0 | `STRING` |
| [FL PDF Text Extractor](docs-cn/ports-15.md#node-145) | `FL_PDFTextExtractor` | 1 / 0 | `STRING` |
| [FL PDF To Images](docs-cn/ports-15.md#node-146) | `FL_PDFToImages` | 2 / 0 | `IMAGE` |
| [FL Text To PDF](docs-cn/ports-15.md#node-147) | `FL_TextToPDF` | 5 / 0 | `PDF` |
| [FL Generate Text](docs-cn/ports-15.md#node-148) | `FL_GenerateText` | 13 / 0 | `STRING` |
| [FL MadLib Generator](docs-cn/ports-15.md#node-149) | `FL_MadLibGenerator` | 11 / 1 | `STRING` |
| [FL Prompt Basic](docs-cn/ports-15.md#node-150) | `FL_PromptBasic` | 3 / 0 | `STRING` |
| [FL Prompt Multi](docs-cn/ports-16.md#node-151) | `FL_PromptMulti` | 2 / 1 | `STRING` |
| [FL Prompt Selector](docs-cn/ports-16.md#node-152) | `FL_PromptSelector` | 4 / 0 | `STRING` |
| [FL Prompt Selector Basic](docs-cn/ports-16.md#node-153) | `FL_PromptSelectorBasic` | 2 / 0 | `STRING` |
| [FL Clip Scanner (Kytra)](docs-cn/ports-16.md#node-154) | `FL_ClipScanner` | 2 / 0 | `STRING` |
| [FL Directory Crawl](docs-cn/ports-16.md#node-155) | `FL_DirectoryCrawl` | 4 / 0 | `IMAGE` · `STRING` |
| [FL Float](docs-cn/ports-16.md#node-156) | `FL_Float` | 1 / 0 | `FLOAT` |
| [FL Float to Int](docs-cn/ports-16.md#node-157) | `FL_FloatToInt` | 2 / 0 | `INT` |
| [FL Inpaint Crop](docs-cn/ports-16.md#node-158) | `FL_InpaintCrop` | 10 / 1 | `STITCH` · `IMAGE` · `MASK` |
| [FL Inpaint Stitch](docs-cn/ports-16.md#node-159) | `FL_Inpaint_Stitch` | 2 / 0 | `IMAGE` |
| [FL Int to Float](docs-cn/ports-16.md#node-160) | `FL_IntToFloat` | 1 / 0 | `FLOAT` |
| [FL JavaScript](docs-cn/ports-17.md#node-161) | `FL_JS` | 2 / 0 | 无输出端口 |
| [FL Math](docs-cn/ports-17.md#node-162) | `FL_Math` | 4 / 0 | `INT` · `FLOAT` |
| [FL Model Inspector](docs-cn/ports-17.md#node-163) | `FL_ModelInspector` | 4 / 0 | `STRING` · `MODEL` |
| [FL Padding](docs-cn/ports-17.md#node-164) | `FL_Padding` | 9 / 0 | `IMAGE` |
| [FL Paste By Mask](docs-cn/ports-17.md#node-165) | `FL_PasteByMask` | 6 / 1 | `IMAGE` |
| [FL Paste On Canvas](docs-cn/ports-17.md#node-166) | `FL_PasteOnCanvas` | 11 / 2 | `IMAGE` |
| [FL Path Type Checker](docs-cn/ports-17.md#node-167) | `FL_PathTypeChecker` | 1 / 0 | `PATH` |
| [FL Random Number](docs-cn/ports-17.md#node-168) | `FL_RandomNumber` | 0 / 3 | `INT` · `FLOAT` |
| [FL SDUltimate Slices](docs-cn/ports-17.md#node-169) | `FL_SDUltimate_Slices` | 3 / 0 | `IMAGE` · `INT` · `FLOAT` |
| [FL Separate Mask Components](docs-cn/ports-17.md#node-170) | `FL_SeparateMaskComponents` | 1 / 0 | `IMAGE` · `MASK_MAPPING` |
| [FL Show Text](docs-cn/ports-18.md#node-171) | `FL_ShowText` | 1 / 0 | `STRING` |
| [FL String To Lora Name](docs-cn/ports-18.md#node-172) | `FL_StringToLoraName` | 1 / 0 | `COMBO` |
| [FL Switch](docs-cn/ports-18.md#node-173) | `FL_Switch` | 3 / 0 | `*` |
| [FL Switch Big](docs-cn/ports-18.md#node-174) | `FL_Switch_Big` | 7 / 5 | `*` |
| [FL System Check](docs-cn/ports-18.md#node-175) | `FL_SystemCheck` | 0 / 0 | 执行终点 |
| [FL Unload All Models](docs-cn/ports-18.md#node-176) | `FL_UnloadAllModels` | 1 / 0 | `*` |
| [FL Unload Model](docs-cn/ports-18.md#node-177) | `FL_UnloadModel` | 1 / 1 | `*` |
| [FL Video CropMask](docs-cn/ports-18.md#node-178) | `FL_VideoCropMask` | 6 / 0 | `IMAGE` · `CROP_DATA` |
| [FL Ascii](docs-cn/ports-18.md#node-179) | `FL_Ascii` | 6 / 4 | `IMAGE` |
| [FL Depth Blur](docs-cn/ports-18.md#node-180) | `FL_DepthBlur` | 17 / 1 | `IMAGE` · `MASK` |
| [FL Dither](docs-cn/ports-19.md#node-181) | `FL_Dither` | 3 / 0 | `IMAGE` |
| [FL Glitch](docs-cn/ports-19.md#node-182) | `FL_Glitch` | 1 / 7 | `IMAGE` |
| [FL Halftone](docs-cn/ports-19.md#node-183) | `FL_HalftonePattern` | 1 / 2 | `IMAGE` |
| [FL Hexagonal Pattern](docs-cn/ports-19.md#node-184) | `FL_HexagonalPattern` | 1 / 6 | `IMAGE` |
| [FL Image Collage](docs-cn/ports-19.md#node-185) | `FL_ImageCollage` | 4 / 0 | `IMAGE` |
| [FL Image Pixelator](docs-cn/ports-19.md#node-186) | `FL_ImagePixelator` | 1 / 7 | `IMAGE` |
| [FL Infinite Zoom](docs-cn/ports-19.md#node-187) | `FL_InfiniteZoom` | 1 / 10 | `IMAGE` |
| [FL Interactive Scan FX](docs-cn/ports-19.md#node-188) | `FL_InteractiveScanFX` | 14 / 0 | `IMAGE` · `MASK` · `STRING` |
| [FL Paper Drawn](docs-cn/ports-19.md#node-189) | `FL_PaperDrawn` | 1 / 9 | `IMAGE` |
| [FL Pixel Art](docs-cn/ports-19.md#node-190) | `FL_PixelArtShader` | 1 / 9 | `IMAGE` |
| [FL PixelSort](docs-cn/ports-20.md#node-191) | `FL_PixelSort` | 1 / 4 | `IMAGE` |
| [FL Retro Effect](docs-cn/ports-20.md#node-192) | `FL_RetroEffect` | 1 / 4 | `IMAGE` |
| [FL Ripple](docs-cn/ports-20.md#node-193) | `FL_Ripple` | 1 / 10 | `IMAGE` |
| [FL Scan Analysis](docs-cn/ports-20.md#node-194) | `FL_ScanAnalysis` | 2 / 3 | `FL_SCAN_ANALYSIS` |
| [FL Scan Audio Edit](docs-cn/ports-20.md#node-195) | `FL_ScanAudioEdit` | 16 / 1 | `IMAGE` · `MASK` · `STRING` |
| [FL Scan Video Detections](docs-cn/ports-20.md#node-196) | `FL_ScanVideoDetections` | 3 / 2 | `MASK` · `FL_SCAN_TRACKS` |
| [FL Scan Video Section](docs-cn/ports-20.md#node-197) | `FL_ScanVideoSection` | 3 / 0 | `IMAGE` |
| [FL Shadertoy](docs-cn/ports-20.md#node-198) | `FL_Shadertoy` | 5 / 4 | `IMAGE` |
| [FL Street Scan Composite](docs-cn/ports-20.md#node-199) | `FL_StreetScanComposite` | 14 / 3 | `IMAGE` · `MASK` |
| [FL Text Overlay](docs-cn/ports-20.md#node-200) | `FL_TextOverlayNode` | 10 / 0 | `IMAGE` |
| [FL Voxel Normal Relief](docs-cn/ports-21.md#node-201) | `FL_VoxelNormalRelief` | 8 / 0 | `IMAGE` |
| [FL\_ScanAnalysisCollect](docs-cn/ports-21.md#node-202) | `FL_ScanAnalysisCollect` | 1 / 0 | `FL_SCAN_ANALYSIS` |
| [FL\_ScanVideoShots](docs-cn/ports-21.md#node-203) | `FL_ScanVideoShots` | 1 / 1 | `IMAGE` |
| [FL FILM Frame Interpolation](docs-cn/ports-21.md#node-204) | `FL_FILM` | 2 / 0 | `IMAGE` |
| [FL Load Video](docs-cn/ports-21.md#node-205) | `FL_LoadVideo` | 2 / 0 | `IMAGE` · `AUDIO` · `VIDEO` … |
| [FL ProRes Video](docs-cn/ports-21.md#node-206) | `FL_ProResVideo` | 4 / 0 | `STRING` |
| [FL RIFE Frame Interpolation](docs-cn/ports-21.md#node-207) | `FL_RIFE` | 4 / 0 | `IMAGE` |
| [FL Video Batch Splitter](docs-cn/ports-21.md#node-208) | `FL_VideoBatchSplitter` | 3 / 0 | `IMAGE` |
| [FL Video Cadence](docs-cn/ports-21.md#node-209) | `FL_VideoCadence` | 7 / 0 | `STRING` |
| [FL Video Cadence Compile](docs-cn/ports-21.md#node-210) | `FL_VideoCadenceCompile` | 3 / 0 | `IMAGE` |
| [FL Video Combine](docs-cn/ports-22.md#node-211) | `FL_VideoCombine` | 2 / 1 | `STRING` |
| [FL Video Crossfade](docs-cn/ports-22.md#node-212) | `FL_VideoCrossfade` | 6 / 0 | `IMAGE` |
| [FL Video Cut Detector](docs-cn/ports-22.md#node-213) | `FL_VideoCut` | 10 / 0 | `STRING` |
| [FL Video Picker](docs-cn/ports-22.md#node-214) | `FL_VideoPicker` | 5 / 0 | `IMAGE` · `STRING` |
| [FL Video Trim](docs-cn/ports-22.md#node-215) | `FL_VideoTrim` | 3 / 0 | `IMAGE` |
| [FL Animated Shape Patterns](docs-cn/ports-22.md#node-216) | `FL_AnimatedShapePatterns` | 12 / 9 | `IMAGE` · `MASK` |
| [FL Fractal KSampler](docs-cn/ports-22.md#node-217) | `FL_FractalKSampler` | 13 / 1 | `LATENT` · `VAE` |
| [FL LTXV Masked IC-LoRA Guide](docs-cn/ports-22.md#node-218) | `FL_LTXVMaskedICLoRAGuide` | 18 / 1 | `CONDITIONING` · `LATENT` |
| [FL Qwen Image Edit with Strength](docs-cn/ports-22.md#node-219) | `FL_QwenImageEditStrength` | 3 / 7 | `CONDITIONING` |
| [FL Time Line](docs-cn/ports-22.md#node-220) | `FL_TimeLine` | 2 / 6 | `MODEL` |
| [FL Wan First Frame Last Frame](docs-cn/ports-23.md#node-221) | `FL_WanFirstLastFrameToVideo` | 11 / 8 | `CONDITIONING` · `LATENT` |
| [FL Wan Vace To Video Multi Reference](docs-cn/ports-23.md#node-222) | `FL_WanVaceToVideoMultiRef` | 9 / 3 | `CONDITIONING` · `LATENT` · `INT` |
| [FL Wan Video Blender](docs-cn/ports-23.md#node-223) | `FL_WanVideoBlender` | 3 / 0 | `IMAGE` |
| [FL Wan Video Blender 3-Way](docs-cn/ports-23.md#node-224) | `FL_WanVideoBlender3Way` | 4 / 0 | `IMAGE` |
| [FL Wan Video Continuation Blender](docs-cn/ports-23.md#node-225) | `FL_WanVideoContinuationBlender` | 4 / 0 | `IMAGE` |
| [FL Wan Video Continue](docs-cn/ports-23.md#node-226) | `FL_WanVideoContinue` | 4 / 5 | `IMAGE` · `MASK` |
| [FL Workflow Agent](docs-cn/ports-23.md#node-227) | `FL_WF_Agent` | 4 / 1 | 执行终点 |
| [FL Z-Image ControlNet Patch Loader](docs-cn/ports-23.md#node-228) | `FL_ZImageControlNetPatch` | 2 / 3 | `MODEL_PATCH` |
| [FL Batch Align](docs-cn/ports-23.md#node-229) | `FL_BatchAlign` | 4 / 0 | `MODEL` |
| [FL Color Picker](docs-cn/ports-23.md#node-230) | `FL_ColorPicker` | 1 / 0 | `STRING` |
| [FL Grad Generator](docs-cn/ports-24.md#node-231) | `FL_GradGenerator` | 5 / 0 | `IMAGE` |
| [FL NFT Generator](docs-cn/ports-24.md#node-232) | `FL_NFTGenerator` | 2 / 0 | `IMAGE` |
| [FL Video Recompose](docs-cn/ports-24.md#node-233) | `FL_VideoRecompose` | 3 / 0 | `IMAGE` |
| [FL BulletHell Game](docs-cn/ports-24.md#node-234) | `FL_BulletHellGame` | 0 / 0 | 无输出端口 |
| [FL Tetris Game](docs-cn/ports-24.md#node-235) | `FL_TetrisGame` | 0 / 0 | 无输出端口 |
| [FL Random Shape Generator](docs-cn/ports-24.md#node-236) | `FL_RandomShapeGenerator` | 12 / 1 | `IMAGE` · `LATENT` |

## 参考资料

[打包说明](PACKAGING.md)　 / 　[许可协议](LICENSE)　 / 　[原版说明](#original)

<a name="original"></a>

## 原版说明

<details>
<summary>展开查看原有文档、来源与版本说明</summary>

# comfyui-fill-nodes-offline

Offline-ready, memory-guarded repackaging of [ComfyUI_Fill-Nodes](https://github.com/filliptm/ComfyUI_Fill-Nodes.git) (`unknown`) for air-gapped ComfyUI deployments and memory-bounded containers.

## Offline & Stability Hardening

- **Preflight RAM/VRAM OOM protection (`_offline_memory.py`)**: Guards large (`>= 64 MiB`) tensor allocations, concatenations, upscales, and batch repeats inside ComfyUI node classes (`328` guarded call sites) via ComfyUI's `comfy.memory_management.check_cpu_allocation` (with cgroup v2/v1 fallback) and GPU free VRAM budget.
- **Zero startup/runtime pip installs**: Removed `install.py` / `requirements.txt` (`dependencies = []` in `pyproject.toml`) and neutralized `3` runtime pip call(s).
- **Offline-first model loading**: Enforced signature-safe `local_files_only=True` on `2` HuggingFace loader/download call(s) (overridable with `COMFYUI_OFFLINE_ALLOW_DOWNLOAD=1`).
- **CPU-only & headless safety**: Guarded `4` `torch.cuda.empty_cache()` call(s) and `0` top-level `PromptServer.instance` reference(s).
- **Local static assets**: all local / no remote runtime assets; stripped `0` remote `<img>` tag(s) from node descriptions.
- **Built-in offline fallbacks**: none required.


</details>
