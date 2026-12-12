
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
import comfy.model_management as model_management
import gc
import torch
import time

# Note: This doesn't work with reroute for some reason?
class AnyType(str):
    def __ne__(self, __value: object) -> bool:
        return False

any = AnyType("*")

class FL_UnloadModel:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {"value": (any, )}, # For passthrough
            "optional": {"model": (any, )},
        }
    
    RETURN_TYPES = (any, )
    FUNCTION = "route"
    CATEGORY = "🏵️Fill Nodes/Utility"
    
    def route(self, **kwargs):
        print("FL Unload Model:")
        loaded_models = model_management.loaded_models()
        if kwargs.get("model") in loaded_models:
            print(" - Model found in memory, unloading...")
            loaded_models.remove(kwargs.get("model"))
        else:
            # Just delete it, I need the VRAM!
            model = kwargs.get("model")
            if type(model) == dict:
                keys = [(key, type(value).__name__) for key, value in model.items()]
                for key, model_type in keys:
                    if key == 'model':
                        print(f"Unloading model of type {model_type}")
                        del model[key]
                        # Emptying the cache after this should free the memory.
        model_management.free_memory(1e30, model_management.get_torch_device(), loaded_models)
        model_management.soft_empty_cache(True)
        try:
            print(" - Clearing Cache...")
            gc.collect()
            _om.guarded_cuda_empty_cache()
            torch.cuda.ipc_collect()
        except:
            print("   - Unable to clear cache")
        
        return (list(kwargs.values()))

class FL_UnloadAllModels:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {"value": (any, )},
        }
    
    RETURN_TYPES = (any, )
    FUNCTION = "route"
    CATEGORY = "🏵️Fill Nodes/Utility"
    
    def route(self, **kwargs):
        print("FL Unload All Models:")
        print(" - Unloading all models...")
        model_management.unload_all_models()
        model_management.soft_empty_cache(True)
        try:
            print(" - Clearing Cache...")
            gc.collect()
            _om.guarded_cuda_empty_cache()
            torch.cuda.ipc_collect()
        except:
            print("   - Unable to clear cache")
        
        return (list(kwargs.values()))