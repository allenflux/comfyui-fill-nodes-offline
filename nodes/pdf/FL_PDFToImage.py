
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
import io
import torch
from PIL import Image
import numpy as np
from PyPDF2 import PdfReader
import fitz  # PyMuPDF


class FL_PDFToImages:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "pdf": ("PDF",),
                "dpi": ("INT", {"default": 200, "min": 72, "max": 600}),
            },
        }

    RETURN_TYPES = ("IMAGE",)
    FUNCTION = "convert_pdf_to_images"
    CATEGORY = "🏵️Fill Nodes/PDF"

    def convert_pdf_to_images(self, pdf, dpi):
        try:
            if isinstance(pdf, list):
                all_images = []
                for single_pdf in pdf:
                    images = self._process_single_pdf(single_pdf, dpi)
                    all_images.extend(images)
                return (_om.guarded_cat(all_images, dim=0),)
            else:
                images = self._process_single_pdf(pdf, dpi)
                return (_om.guarded_cat(images, dim=0),)

        except Exception as e:
            print(f"Error converting PDF: {str(e)}")
            # Return a blank image in case of error
            blank = _om.guarded_ones((1, 512, 512, 3), dtype=torch.float32)
            return (blank,)

    def _process_single_pdf(self, pdf, dpi):
        pdf_content = pdf['content']
        doc = fitz.open(stream=pdf_content, filetype="pdf")
        images = []

        for page in doc:
            # Calculate zoom factor based on DPI (72 DPI is the base)
            zoom = dpi / 72
            matrix = fitz.Matrix(zoom, zoom)

            # Convert page to pixmap
            pix = page.get_pixmap(matrix=matrix)

            # Convert pixmap to PIL Image
            img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)

            # Convert to numpy array and normalize
            img_np = np.array(img).astype(np.float32) / 255.0

            # Convert to tensor and add batch dimension
            img_tensor = torch.from_numpy(img_np).unsqueeze(0)
            images.append(img_tensor)

        doc.close()
        return images

    @classmethod
    def IS_CHANGED(cls, pdf, dpi):
        if isinstance(pdf, list):
            return hash(tuple((p.get('path', ''), dpi) for p in pdf))
        return hash((pdf.get('path', ''), dpi))