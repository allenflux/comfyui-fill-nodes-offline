# ComfyUI\_Fill-Nodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-13.md)　·　[下一页](ports-15.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [FL KSampler XYZ Plot](#node-131) | `FL_KSamplerXYZPlot` | 17 / 3 | `IMAGE` |
| [FL Sampler String XYZ](#node-132) | `FL_SamplerStrings` | 45 / 0 | `STRING` |
| [FL Scheduler String XYZ](#node-133) | `FL_SchedulerStrings` | 9 / 0 | `STRING` |
| [FL Node Loader](#node-134) | `FL_NodeLoader` | 1 / 0 | `TRIGGER` |
| [FL Node Pack Loader](#node-135) | `FL_NodePackLoader` | 1 / 0 | `TRIGGER` |
| [FL Upscale Model](#node-136) | `FL_UpscaleModel` | 6 / 0 | `IMAGE` |
| [FL Model Difference to LoRA](#node-137) | `FL_ModelDifferenceLoraSave` | 5 / 0 | `STRING` |
| [FL Bulk PDF Loader](#node-138) | `FL_BulkPDFLoader` | 1 / 0 | `PDF` |
| [FL Images To PDF](#node-139) | `FL_ImagesToPDF` | 3 / 0 | `PDF` |
| [FL PDF Encryptor](#node-140) | `FL_PDFEncryptor` | 4 / 7 | `PDF` |

<a name="node-131"></a>

### FL KSampler XYZ Plot

工作流标识 `FL_KSamplerXYZPlot`　·　菜单 `🏵️Fill Nodes/Ksamplers`

```mermaid
flowchart LR
    N["FL KSampler XYZ Plot"]
    A["model · MODEL<br/>positive · CONDITIONING<br/>negative · CONDITIONING<br/>seed · INT<br/>另有 13 项"] -->|必填| N
    B["latent_image · LATENT<br/>vae · VAE<br/>image · IMAGE"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `negative` | `CONDITIONING` | 条件数据 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `input_type` | `COMBO` | 下拉选项 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `x_axis` | `COMBO` | 下拉选项 |
| 必填 | `x_values` | `STRING` | 文本 |
| 必填 | `y_axis` | `COMBO` | 下拉选项 |
| 必填 | `y_values` | `STRING` | 文本 |
| 必填 | `z_axis` | `COMBO` | 下拉选项 |
| 必填 | `z_values` | `STRING` | 文本 |
| 必填 | `z_stack_mode` | `COMBO` | 下拉选项 |
| 可选 | `latent_image` | `LATENT` | 潜空间样本 |
| 可选 | `vae` | `VAE` | 图像编解码器 |
| 可选 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-132"></a>

### FL Sampler String XYZ

工作流标识 `FL_SamplerStrings`　·　菜单 `🏵️Fill Nodes/Ksamplers`

```mermaid
flowchart LR
    N["FL Sampler String XYZ"]
    A["euler · BOOLEAN<br/>euler_cfg_pp · BOOLEAN<br/>euler_ancestral · BOOLEAN<br/>euler_ancestral_cfg_pp · BOOLEAN<br/>另有 41 项"] -->|必填| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `euler` | `BOOLEAN` | 布尔值 |
| 必填 | `euler_cfg_pp` | `BOOLEAN` | 布尔值 |
| 必填 | `euler_ancestral` | `BOOLEAN` | 布尔值 |
| 必填 | `euler_ancestral_cfg_pp` | `BOOLEAN` | 布尔值 |
| 必填 | `heun` | `BOOLEAN` | 布尔值 |
| 必填 | `heunpp2` | `BOOLEAN` | 布尔值 |
| 必填 | `exp_heun_2_x0` | `BOOLEAN` | 布尔值 |
| 必填 | `exp_heun_2_x0_sde` | `BOOLEAN` | 布尔值 |
| 必填 | `dpm_2` | `BOOLEAN` | 布尔值 |
| 必填 | `dpm_2_ancestral` | `BOOLEAN` | 布尔值 |
| 必填 | `lms` | `BOOLEAN` | 布尔值 |
| 必填 | `dpm_fast` | `BOOLEAN` | 布尔值 |
| 必填 | `dpm_adaptive` | `BOOLEAN` | 布尔值 |
| 必填 | `dpmpp_2s_ancestral` | `BOOLEAN` | 布尔值 |
| 必填 | `dpmpp_2s_ancestral_cfg_pp` | `BOOLEAN` | 布尔值 |
| 必填 | `dpmpp_sde` | `BOOLEAN` | 布尔值 |
| 必填 | `dpmpp_sde_gpu` | `BOOLEAN` | 布尔值 |
| 必填 | `dpmpp_2m` | `BOOLEAN` | 布尔值 |
| 必填 | `dpmpp_2m_cfg_pp` | `BOOLEAN` | 布尔值 |
| 必填 | `dpmpp_2m_sde` | `BOOLEAN` | 布尔值 |
| 必填 | `dpmpp_2m_sde_gpu` | `BOOLEAN` | 布尔值 |
| 必填 | `dpmpp_2m_sde_heun` | `BOOLEAN` | 布尔值 |
| 必填 | `dpmpp_2m_sde_heun_gpu` | `BOOLEAN` | 布尔值 |
| 必填 | `dpmpp_3m_sde` | `BOOLEAN` | 布尔值 |
| 必填 | `dpmpp_3m_sde_gpu` | `BOOLEAN` | 布尔值 |
| 必填 | `ddpm` | `BOOLEAN` | 布尔值 |
| 必填 | `lcm` | `BOOLEAN` | 布尔值 |
| 必填 | `ipndm` | `BOOLEAN` | 布尔值 |
| 必填 | `ipndm_v` | `BOOLEAN` | 布尔值 |
| 必填 | `deis` | `BOOLEAN` | 布尔值 |
| 必填 | `cfgpp_ud10_ab` | `BOOLEAN` | 布尔值 |
| 必填 | `res_multistep` | `BOOLEAN` | 布尔值 |
| 必填 | `res_multistep_cfg_pp` | `BOOLEAN` | 布尔值 |
| 必填 | `res_multistep_ancestral` | `BOOLEAN` | 布尔值 |
| 必填 | `res_multistep_ancestral_cfg_pp` | `BOOLEAN` | 布尔值 |
| 必填 | `gradient_estimation` | `BOOLEAN` | 布尔值 |
| 必填 | `gradient_estimation_cfg_pp` | `BOOLEAN` | 布尔值 |
| 必填 | `er_sde` | `BOOLEAN` | 布尔值 |
| 必填 | `seeds_2` | `BOOLEAN` | 布尔值 |
| 必填 | `seeds_3` | `BOOLEAN` | 布尔值 |
| 必填 | `sa_solver` | `BOOLEAN` | 布尔值 |
| 必填 | `sa_solver_pece` | `BOOLEAN` | 布尔值 |
| 必填 | `ddim` | `BOOLEAN` | 布尔值 |
| 必填 | `uni_pc` | `BOOLEAN` | 布尔值 |
| 必填 | `uni_pc_bh2` | `BOOLEAN` | 布尔值 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-133"></a>

### FL Scheduler String XYZ

工作流标识 `FL_SchedulerStrings`　·　菜单 `🏵️Fill Nodes/Ksamplers`

```mermaid
flowchart LR
    N["FL Scheduler String XYZ"]
    A["simple · BOOLEAN<br/>sgm_uniform · BOOLEAN<br/>karras · BOOLEAN<br/>exponential · BOOLEAN<br/>另有 5 项"] -->|必填| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `simple` | `BOOLEAN` | 布尔值 |
| 必填 | `sgm_uniform` | `BOOLEAN` | 布尔值 |
| 必填 | `karras` | `BOOLEAN` | 布尔值 |
| 必填 | `exponential` | `BOOLEAN` | 布尔值 |
| 必填 | `ddim_uniform` | `BOOLEAN` | 布尔值 |
| 必填 | `beta` | `BOOLEAN` | 布尔值 |
| 必填 | `normal` | `BOOLEAN` | 布尔值 |
| 必填 | `linear_quadratic` | `BOOLEAN` | 布尔值 |
| 必填 | `kl_optimal` | `BOOLEAN` | 布尔值 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-134"></a>

### FL Node Loader

工作流标识 `FL_NodeLoader`　·　菜单 `🏵️Fill Nodes/Loaders`

```mermaid
flowchart LR
    N["FL Node Loader"]
    A["trigger · TRIGGER"] -->|必填| N
    N -->|输出| Z["TRIGGER"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `trigger` | `TRIGGER` | — |
| 输出 1 | `TRIGGER` | `TRIGGER` | — |

<a name="node-135"></a>

### FL Node Pack Loader

工作流标识 `FL_NodePackLoader`　·　菜单 `🏵️Fill Nodes/Loaders`

```mermaid
flowchart LR
    N["FL Node Pack Loader"]
    A["trigger · TRIGGER"] -->|必填| N
    N -->|输出| Z["TRIGGER"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `trigger` | `TRIGGER` | — |
| 输出 1 | `TRIGGER` | `TRIGGER` | — |

<a name="node-136"></a>

### FL Upscale Model

工作流标识 `FL_UpscaleModel`　·　菜单 `🏵️Fill Nodes/Loaders`

```mermaid
flowchart LR
    N["FL Upscale Model"]
    A["upscale_model · UPSCALE_MODEL<br/>image · IMAGE<br/>downscale_by · FLOAT<br/>rescale_method · COMBO<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `upscale_model` | `UPSCALE_MODEL` | — |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `downscale_by` | `FLOAT` | 0.25 ～ 1.0 |
| 必填 | `rescale_method` | `COMBO` | 下拉选项 |
| 必填 | `precision` | `COMBO` | `auto` / `32` / `16` / `bfloat16` |
| 必填 | `batch_size` | `INT` | 1 ～ 100 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-137"></a>

### FL Model Difference to LoRA

工作流标识 `FL_ModelDifferenceLoraSave`　·　菜单 `🏵️Fill Nodes/Model`

```mermaid
flowchart LR
    N["FL Model Difference to LoRA"]
    A["finetuned_model · MODEL<br/>base_model · MODEL<br/>filename_prefix · STRING<br/>rank · INT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["lora_path · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `finetuned_model` | `MODEL` | 扩散模型 |
| 必填 | `base_model` | `MODEL` | 扩散模型 |
| 必填 | `filename_prefix` | `STRING` | 文本 |
| 必填 | `rank` | `INT` | 1 ～ 4096 |
| 必填 | `device` | `COMBO` | `auto` / `cpu` |
| 输出 1 | `lora_path` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-138"></a>

### FL Bulk PDF Loader

工作流标识 `FL_BulkPDFLoader`　·　菜单 `🏵️Fill Nodes/PDF`

```mermaid
flowchart LR
    N["FL Bulk PDF Loader"]
    A["directory_path · STRING"] -->|必填| N
    N -->|输出| Z["pdfs · PDF"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `directory_path` | `STRING` | 文本 |
| 输出 1 | `pdfs` | `PDF` | — |

可作为工作流执行终点。

<a name="node-139"></a>

### FL Images To PDF

工作流标识 `FL_ImagesToPDF`　·　菜单 `🏵️Fill Nodes/PDF`

```mermaid
flowchart LR
    N["FL Images To PDF"]
    A["images · IMAGE<br/>dpi · INT<br/>page_size · COMBO"] -->|必填| N
    N -->|输出| Z["PDF"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `dpi` | `INT` | 72 ～ 600 |
| 必填 | `page_size` | `COMBO` | 下拉选项 |
| 输出 1 | `PDF` | `PDF` | — |

<a name="node-140"></a>

### FL PDF Encryptor

工作流标识 `FL_PDFEncryptor`　·　菜单 `🏵️Fill Nodes/PDF`

```mermaid
flowchart LR
    N["FL PDF Encryptor"]
    A["pdf · PDF<br/>user_password · STRING<br/>owner_password · STRING<br/>encryption_level · COMBO"] -->|必填| N
    B["allow_printing · BOOLEAN<br/>allow_commenting · BOOLEAN<br/>allow_copying · BOOLEAN<br/>allow_content_extraction · BOOLEAN<br/>另有 3 项"] -->|可选| N
    N -->|输出| Z["PDF"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pdf` | `PDF` | — |
| 必填 | `user_password` | `STRING` | 文本 |
| 必填 | `owner_password` | `STRING` | 文本 |
| 必填 | `encryption_level` | `COMBO` | 下拉选项 |
| 可选 | `allow_printing` | `BOOLEAN` | 布尔值 |
| 可选 | `allow_commenting` | `BOOLEAN` | 布尔值 |
| 可选 | `allow_copying` | `BOOLEAN` | 布尔值 |
| 可选 | `allow_content_extraction` | `BOOLEAN` | 布尔值 |
| 可选 | `allow_form_filling` | `BOOLEAN` | 布尔值 |
| 可选 | `allow_document_assembly` | `BOOLEAN` | 布尔值 |
| 可选 | `allow_page_extraction` | `BOOLEAN` | 布尔值 |
| 输出 1 | `PDF` | `PDF` | — |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-13.md)　·　[下一页](ports-15.md)
