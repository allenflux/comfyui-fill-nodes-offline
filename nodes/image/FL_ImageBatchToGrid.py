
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
import math

class FL_ImageBatchToGrid:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "images": ("IMAGE",),
                "images_per_row": ("INT", {
                    "default": 5,
                    "min": 1,
                    "max": 20,
                    "step": 1
                }),
            }
        }

    RETURN_TYPES = ("IMAGE",)
    FUNCTION = "create_grid"
    CATEGORY = "🏵️Fill Nodes/Image"

    def create_grid(self, images, images_per_row):
        batch_size, height, width, channels = images.shape

        # Calculate the number of rows needed
        num_rows = math.ceil(batch_size / images_per_row)

        # Create a blank canvas for the grid (filled with black)
        grid = _om.guarded_zeros((num_rows * height, images_per_row * width, channels), dtype=images.dtype, device=images.device)

        for i in range(batch_size):
            row = i // images_per_row
            col = i % images_per_row

            y_start = row * height
            y_end = (row + 1) * height
            x_start = col * width
            x_end = (col + 1) * width

            grid[y_start:y_end, x_start:x_end, :] = images[i]

        # Add batch dimension
        return (grid.unsqueeze(0),)