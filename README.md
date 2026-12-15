# Fill Nodes

简体中文 · [English](README.en.md)

## 简介

用音频节拍与振幅驱动画面的亮度、饱和度和边缘发光，也可按节拍编排提示词。

**主要功能**

- 用音频包络驱动亮度、饱和度及边缘发光
- 可用蒙版限定亮度变化区域并反转响应
- 按节拍安排提示词变化并预览包络曲线

<a name="catalog"></a>

[查看全部 236 个节点及接线图](docs-cn/nodes.md)

## 示例

<details>
<summary>让画面亮度跟随音乐变化</summary>

先预览音乐的节拍和振幅包络，再将包络接到亮度、饱和度或边缘发光节点。用一小段画面调节响应强度，检查视觉变化是否跟得上节奏。

相关节点　[FL Audio Reactive Envelope](docs-cn/ports-05.md#node-49) · [FL Audio Reactive Brightness](docs-cn/ports-05.md#node-47)

![让画面亮度跟随音乐变化](docs-cn/art/workflow.svg)

![FL Audio Reactive Envelope 接线图](docs-cn/art/node-049.svg)

</details>

<details>
<summary>对称裁去左右边缘</summary>

在 `Left and Right` 模式下从左右两侧各裁去 `8` 像素，保留原图高度。

示例节点　[FL Image Crop](docs-cn/ports-10.md#node-98)

![对称裁去左右边缘](docs-cn/art/node-098.svg)

</details>

<details>
<summary>读取视频并设置场景检测参数</summary>

![读取视频并设置场景检测参数](images/nodes/video.png)

</details>

<details>
<summary>查看视觉特效节点的可调参数</summary>

![查看视觉特效节点的可调参数](images/nodes/VFX_nodes.png)

</details>

## ComfyUI 工作流

[对称裁去左右边缘 · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/165-fill-side-crop.json)

预览图尺寸应为 `80 × 64` 像素。

<a name="install"></a>

## 安装

先安装 [ComfyUI](https://github.com/Comfy-Org/ComfyUI) 和 `comfy-cli`，将 CLI 指向提供此版本的 Registry。

```bash
comfy node install comfyui-fill-nodes-offline@2.32.5 --mode local --no-deps --exit-on-fail
```

`--no-deps` 会跳过依赖安装，运行时使用镜像和包中已有的依赖。重启 ComfyUI 后，双击画布搜索 `FL Audio Reactive Brightness`。

参考环境为 Linux x86_64、Python 3.12 和 ComfyUI 0.48.1。

---

[打包说明](PACKAGING.md) · [许可协议](LICENSE)

<a name="original"></a>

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
