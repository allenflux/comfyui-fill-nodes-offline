
# [comfyui-offline] 运行前内存预检与离线安全辅助加载
def _load_offline_mem_helper():
    import importlib.util as _iu, os as _os, sys as _sys
    _k = '_comfy_offline_mem_2912c4a40b'
    _m = _sys.modules.get(_k)
    if _m is None:
        _p = _os.path.normpath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '../..', '_offline_memory.py'))
        _sp = _iu.spec_from_file_location(_k, _p)
        _m = _iu.module_from_spec(_sp)
        _sys.modules[_k] = _m
        _sp.loader.exec_module(_m)
    return _m
_om = _load_offline_mem_helper()
import torch


class FL_ImageToMask:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "image": ("IMAGE",),
                "channel": (["luminance", "red", "green", "blue", "alpha"], {
                    "default": "luminance",
                    "description": "Which channel to extract as the mask"
                }),
            }
        }

    RETURN_TYPES = ("MASK",)
    RETURN_NAMES = ("mask",)
    FUNCTION = "image_to_mask"
    CATEGORY = "🏵️Fill Nodes/Image"

    def image_to_mask(self, image, channel):
        # image shape: (B, H, W, C)
        if channel == "luminance":
            # Standard luminance weights
            mask = 0.2989 * image[:, :, :, 0] + 0.5870 * image[:, :, :, 1] + 0.1140 * image[:, :, :, 2]
        elif channel == "red":
            mask = image[:, :, :, 0]
        elif channel == "green":
            mask = image[:, :, :, 1]
        elif channel == "blue":
            mask = image[:, :, :, 2]
        elif channel == "alpha":
            if image.shape[3] > 3:
                mask = image[:, :, :, 3]
            else:
                mask = _om.guarded_ones(image.shape[0], image.shape[1], image.shape[2], device=image.device)

        return (mask,)
