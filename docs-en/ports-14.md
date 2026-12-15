# Fill Nodes · Node reference

[Node index](nodes.md) · [Previous](ports-13.md) · [Next](ports-15.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `FL_KSamplerXYZPlot` · Menu `🏵️Fill Nodes/Ksamplers`

![FL KSampler XYZ Plot · wiring diagram](../docs-cn/art/node-131.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `negative` | `CONDITIONING` | Conditioning |
| Required | `seed` | `INT` | Integer |
| Required | `input_type` | `COMBO` | Dropdown |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `denoise` | `FLOAT` | 0.0 to 1.0 |
| Required | `x_axis` | `COMBO` | Dropdown |
| Required | `x_values` | `STRING` | Text |
| Required | `y_axis` | `COMBO` | Dropdown |
| Required | `y_values` | `STRING` | Text |
| Required | `z_axis` | `COMBO` | Dropdown |
| Required | `z_values` | `STRING` | Text |
| Required | `z_stack_mode` | `COMBO` | Dropdown |
| Optional | `latent_image` | `LATENT` | Latent samples |
| Optional | `vae` | `VAE` | VAE |
| Optional | `image` | `IMAGE` | Image batch |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-132"></a>

### FL Sampler String XYZ

Workflow ID `FL_SamplerStrings` · Menu `🏵️Fill Nodes/Ksamplers`

![FL Sampler String XYZ · wiring diagram](../docs-cn/art/node-132.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `euler` | `BOOLEAN` | Boolean |
| Required | `euler_cfg_pp` | `BOOLEAN` | Boolean |
| Required | `euler_ancestral` | `BOOLEAN` | Boolean |
| Required | `euler_ancestral_cfg_pp` | `BOOLEAN` | Boolean |
| Required | `heun` | `BOOLEAN` | Boolean |
| Required | `heunpp2` | `BOOLEAN` | Boolean |
| Required | `exp_heun_2_x0` | `BOOLEAN` | Boolean |
| Required | `exp_heun_2_x0_sde` | `BOOLEAN` | Boolean |
| Required | `dpm_2` | `BOOLEAN` | Boolean |
| Required | `dpm_2_ancestral` | `BOOLEAN` | Boolean |
| Required | `lms` | `BOOLEAN` | Boolean |
| Required | `dpm_fast` | `BOOLEAN` | Boolean |
| Required | `dpm_adaptive` | `BOOLEAN` | Boolean |
| Required | `dpmpp_2s_ancestral` | `BOOLEAN` | Boolean |
| Required | `dpmpp_2s_ancestral_cfg_pp` | `BOOLEAN` | Boolean |
| Required | `dpmpp_sde` | `BOOLEAN` | Boolean |
| Required | `dpmpp_sde_gpu` | `BOOLEAN` | Boolean |
| Required | `dpmpp_2m` | `BOOLEAN` | Boolean |
| Required | `dpmpp_2m_cfg_pp` | `BOOLEAN` | Boolean |
| Required | `dpmpp_2m_sde` | `BOOLEAN` | Boolean |
| Required | `dpmpp_2m_sde_gpu` | `BOOLEAN` | Boolean |
| Required | `dpmpp_2m_sde_heun` | `BOOLEAN` | Boolean |
| Required | `dpmpp_2m_sde_heun_gpu` | `BOOLEAN` | Boolean |
| Required | `dpmpp_3m_sde` | `BOOLEAN` | Boolean |
| Required | `dpmpp_3m_sde_gpu` | `BOOLEAN` | Boolean |
| Required | `ddpm` | `BOOLEAN` | Boolean |
| Required | `lcm` | `BOOLEAN` | Boolean |
| Required | `ipndm` | `BOOLEAN` | Boolean |
| Required | `ipndm_v` | `BOOLEAN` | Boolean |
| Required | `deis` | `BOOLEAN` | Boolean |
| Required | `cfgpp_ud10_ab` | `BOOLEAN` | Boolean |
| Required | `res_multistep` | `BOOLEAN` | Boolean |
| Required | `res_multistep_cfg_pp` | `BOOLEAN` | Boolean |
| Required | `res_multistep_ancestral` | `BOOLEAN` | Boolean |
| Required | `res_multistep_ancestral_cfg_pp` | `BOOLEAN` | Boolean |
| Required | `gradient_estimation` | `BOOLEAN` | Boolean |
| Required | `gradient_estimation_cfg_pp` | `BOOLEAN` | Boolean |
| Required | `er_sde` | `BOOLEAN` | Boolean |
| Required | `seeds_2` | `BOOLEAN` | Boolean |
| Required | `seeds_3` | `BOOLEAN` | Boolean |
| Required | `sa_solver` | `BOOLEAN` | Boolean |
| Required | `sa_solver_pece` | `BOOLEAN` | Boolean |
| Required | `ddim` | `BOOLEAN` | Boolean |
| Required | `uni_pc` | `BOOLEAN` | Boolean |
| Required | `uni_pc_bh2` | `BOOLEAN` | Boolean |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-133"></a>

### FL Scheduler String XYZ

Workflow ID `FL_SchedulerStrings` · Menu `🏵️Fill Nodes/Ksamplers`

![FL Scheduler String XYZ · wiring diagram](../docs-cn/art/node-133.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `simple` | `BOOLEAN` | Boolean |
| Required | `sgm_uniform` | `BOOLEAN` | Boolean |
| Required | `karras` | `BOOLEAN` | Boolean |
| Required | `exponential` | `BOOLEAN` | Boolean |
| Required | `ddim_uniform` | `BOOLEAN` | Boolean |
| Required | `beta` | `BOOLEAN` | Boolean |
| Required | `normal` | `BOOLEAN` | Boolean |
| Required | `linear_quadratic` | `BOOLEAN` | Boolean |
| Required | `kl_optimal` | `BOOLEAN` | Boolean |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-134"></a>

### FL Node Loader

Workflow ID `FL_NodeLoader` · Menu `🏵️Fill Nodes/Loaders`

![FL Node Loader · wiring diagram](../docs-cn/art/node-134.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `trigger` | `TRIGGER` | — |
| Output 1 | `TRIGGER` | `TRIGGER` | — |

<a name="node-135"></a>

### FL Node Pack Loader

Workflow ID `FL_NodePackLoader` · Menu `🏵️Fill Nodes/Loaders`

![FL Node Pack Loader · wiring diagram](../docs-cn/art/node-135.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `trigger` | `TRIGGER` | — |
| Output 1 | `TRIGGER` | `TRIGGER` | — |

<a name="node-136"></a>

### FL Upscale Model

Workflow ID `FL_UpscaleModel` · Menu `🏵️Fill Nodes/Loaders`

![FL Upscale Model · wiring diagram](../docs-cn/art/node-136.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `upscale_model` | `UPSCALE_MODEL` | — |
| Required | `image` | `IMAGE` | Image batch |
| Required | `downscale_by` | `FLOAT` | 0.25 to 1.0 |
| Required | `rescale_method` | `COMBO` | Dropdown |
| Required | `precision` | `COMBO` | `auto` / `32` / `16` / `bfloat16` |
| Required | `batch_size` | `INT` | 1 to 100 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-137"></a>

### FL Model Difference to LoRA

Workflow ID `FL_ModelDifferenceLoraSave` · Menu `🏵️Fill Nodes/Model`

![FL Model Difference to LoRA · wiring diagram](../docs-cn/art/node-137.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `finetuned_model` | `MODEL` | Diffusion model |
| Required | `base_model` | `MODEL` | Diffusion model |
| Required | `filename_prefix` | `STRING` | Text |
| Required | `rank` | `INT` | 1 to 4096 |
| Required | `device` | `COMBO` | `auto` / `cpu` |
| Output 1 | `lora_path` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-138"></a>

### FL Bulk PDF Loader

Workflow ID `FL_BulkPDFLoader` · Menu `🏵️Fill Nodes/PDF`

![FL Bulk PDF Loader · wiring diagram](../docs-cn/art/node-138.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `directory_path` | `STRING` | Text |
| Output 1 | `pdfs` | `PDF` | — |

This node can serve as a workflow output.

<a name="node-139"></a>

### FL Images To PDF

Workflow ID `FL_ImagesToPDF` · Menu `🏵️Fill Nodes/PDF`

![FL Images To PDF · wiring diagram](../docs-cn/art/node-139.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `dpi` | `INT` | 72 to 600 |
| Required | `page_size` | `COMBO` | Dropdown |
| Output 1 | `PDF` | `PDF` | — |

<a name="node-140"></a>

### FL PDF Encryptor

Workflow ID `FL_PDFEncryptor` · Menu `🏵️Fill Nodes/PDF`

![FL PDF Encryptor · wiring diagram](../docs-cn/art/node-140.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pdf` | `PDF` | — |
| Required | `user_password` | `STRING` | Text |
| Required | `owner_password` | `STRING` | Text |
| Required | `encryption_level` | `COMBO` | Dropdown |
| Optional | `allow_printing` | `BOOLEAN` | Boolean |
| Optional | `allow_commenting` | `BOOLEAN` | Boolean |
| Optional | `allow_copying` | `BOOLEAN` | Boolean |
| Optional | `allow_content_extraction` | `BOOLEAN` | Boolean |
| Optional | `allow_form_filling` | `BOOLEAN` | Boolean |
| Optional | `allow_document_assembly` | `BOOLEAN` | Boolean |
| Optional | `allow_page_extraction` | `BOOLEAN` | Boolean |
| Output 1 | `PDF` | `PDF` | — |

[Node index](nodes.md) · [Previous](ports-13.md) · [Next](ports-15.md)
