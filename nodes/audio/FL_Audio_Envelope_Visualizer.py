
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
# FL_Audio_Envelope_Visualizer: Visualize envelopes as fading white frames
import torch
from typing import Tuple

from .audio_envelope import load_audio_envelope


class FL_Audio_Envelope_Visualizer:
    """
    A ComfyUI node for visualizing audio envelopes as frames.
    Creates white frames that fade to black based on envelope values.
    """

    RETURN_TYPES = ("IMAGE",)
    RETURN_NAMES = ("frames",)
    FUNCTION = "visualize_envelope"
    CATEGORY = "🏵️Fill Nodes/Audio"

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "envelope": ("FL_AUDIO_ENVELOPE", {
                    "description": "Frame-aligned FL audio envelope"
                }),
            },
            "optional": {
                "width": ("INT", {
                    "default": 512,
                    "min": 64,
                    "max": 4096,
                    "step": 8,
                    "description": "Frame width"
                }),
                "height": ("INT", {
                    "default": 512,
                    "min": 64,
                    "max": 4096,
                    "step": 8,
                    "description": "Frame height"
                }),
                "intensity": ("FLOAT", {
                    "default": 1.0,
                    "min": 0.1,
                    "max": 5.0,
                    "step": 0.1,
                    "description": "Brightness multiplier"
                }),
                "invert": ("BOOLEAN", {
                    "default": False,
                    "description": "Invert colors (black flashes on white)"
                }),
            }
        }

    def visualize_envelope(
        self,
        envelope,
        width: int = 512,
        height: int = 512,
        intensity: float = 1.0,
        invert: bool = False
    ) -> Tuple[torch.Tensor]:
        """
        Visualize envelope as fading frames

        Args:
            envelope: Frame-aligned FL audio envelope
            width: Frame width in pixels
            height: Frame height in pixels
            intensity: Brightness multiplier
            invert: Invert colors (black on white instead of white on black)

        Returns:
            Tuple containing tensor of frames (batch, height, width, channels)
        """
        values = torch.tensor(
            load_audio_envelope(envelope)["values"],
            dtype=torch.float32,
        ).mul(intensity).clamp_(0.0, 1.0)
        if invert:
            values = 1.0 - values
        frames = _om.guarded_ones(
            (len(values), height, width, 3),
            dtype=torch.float32,
        ).mul_(values.view(-1, 1, 1, 1))
        return (frames,)
