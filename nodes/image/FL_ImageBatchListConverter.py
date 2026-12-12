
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
import comfy.utils

class FL_ImageListToImageBatch:
    @classmethod
    def INPUT_TYPES(cls):
        return {"required": {
                    "images": ("IMAGE",),
                }}

    INPUT_IS_LIST = True
    RETURN_TYPES = ("IMAGE",)
    FUNCTION = "doit"
    CATEGORY = "🏵️Fill Nodes/Image"

    def doit(self, images):
        if len(images) <= 1:
            return (images[0],)

        target_shape = images[0].shape[1:]  # (H, W, C)
        processed = []
        for img in images:
            if img.shape[1:] != target_shape:
                img = _om.guarded_common_upscale(
                    img.movedim(-1, 1),
                    target_shape[1],
                    target_shape[0],
                    "lanczos",
                    "center"
                ).movedim(1, -1)
            processed.append(img)

        return (_om.guarded_cat(processed, dim=0),)


class FL_ImageBatchToImageList:
    @classmethod
    def INPUT_TYPES(cls):
        return {"required": {"image": ("IMAGE",)}}

    RETURN_TYPES = ("IMAGE",)
    OUTPUT_IS_LIST = (True,)
    FUNCTION = "doit"
    CATEGORY = "🏵️Fill Nodes/Image"

    def doit(self, image):
        images = [image[i:i + 1, ...] for i in range(image.shape[0])]
        return (images,)