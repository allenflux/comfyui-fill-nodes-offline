# Fill Nodes

[简体中文](README.md) · English

## About

Drive brightness, saturation, edge glow and prompt timing with audio envelopes and beat positions.

**Features**

- Drive brightness, saturation and edge glow with audio envelopes
- Mask the brightness effect and invert its response
- Schedule prompt changes by beat and preview envelope curves

<a name="catalog"></a>

[Browse all 236 nodes and wiring diagrams](docs-en/nodes.md)

## Examples

<details>
<summary>Drive frame brightness with music</summary>

1. Load the music and frames.
2. Extract the audio envelope.
3. Adjust the brightness response.
4. Preview the music-driven changes.

Nodes · [FL Audio Reactive Envelope](docs-en/ports-05.md#node-49) · [FL Audio Reactive Brightness](docs-en/ports-05.md#node-47)

![Drive frame brightness with music (Chinese diagram)](docs-cn/art/workflow.svg)

![FL Audio Reactive Envelope wiring diagram](docs-cn/art/node-049.svg)

</details>

<details>
<summary>Crop both sides evenly</summary>

The `Left and Right` mode removes `8` pixels from each side while preserving the image height.

Example node · [FL Image Crop](docs-en/ports-10.md#node-98)

![Crop both sides evenly](docs-cn/art/node-098.svg)

</details>

<details>
<summary>Configure video loading and scene detection</summary>

![Configure video loading and scene detection](images/nodes/video.png)

</details>

<details>
<summary>Explore controls for visual effects</summary>

![Explore controls for visual effects](images/nodes/VFX_nodes.png)

</details>

## ComfyUI workflow

[Crop both sides evenly · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/165-fill-side-crop.json)

The preview should measure `80 × 64` pixels.

<a name="install"></a>

## Installation

Install [ComfyUI](https://github.com/Comfy-Org/ComfyUI) and `comfy-cli`, then configure the CLI to use the registry that hosts this version.

```bash
comfy node install comfyui-fill-nodes-offline@2.32.5 --mode local --no-deps --exit-on-fail
```

`--no-deps` skips dependency installation. The package uses the libraries in the image and the bundle. Restart ComfyUI, double-click the canvas and search for `FL Audio Reactive Brightness`.

Reference environment · Linux x86_64 · Python 3.12 · ComfyUI 0.48.1

---

[Packaging](PACKAGING.md) · [License](LICENSE) · [Original documentation](README.md#original)
