"""Recorta o fundo de uma foto de retrato e gera um WebP com transparência.

Uso:
    pip install rembg onnxruntime pymatting pillow opencv-python
    python tools/recortar_foto.py caminho/da/foto.jpg assets/foto-capa.webp

O script usa o modelo u2net_human_seg (baixado automaticamente na 1ª vez),
refina a borda com alpha matting e corrige a cor das bordas
(evita halo branco em barba e cabelo).
"""
import sys, io
import numpy as np, cv2
from PIL import Image, ImageEnhance, ImageFilter
from rembg import remove, new_session
from pymatting import estimate_foreground_ml

src, dst = sys.argv[1], sys.argv[2]
largura = int(sys.argv[3]) if len(sys.argv) > 3 else 640

im = cv2.imread(src)
im = cv2.fastNlMeansDenoisingColored(im, None, 3, 3, 7, 21)
im = cv2.resize(im, None, fx=1.25, fy=1.25, interpolation=cv2.INTER_LANCZOS4)
pil = Image.fromarray(cv2.cvtColor(im, cv2.COLOR_BGR2RGB)).filter(ImageFilter.UnsharpMask(1.6, 70, 2))
pil = ImageEnhance.Color(ImageEnhance.Contrast(pil).enhance(1.06)).enhance(1.05)

cut = remove(pil, session=new_session('u2net_human_seg'), alpha_matting=True,
             alpha_matting_foreground_threshold=240, alpha_matting_background_threshold=20,
             alpha_matting_erode_size=8)
a = np.array(cut)[:, :, 3].astype(np.float64) / 255
fg = estimate_foreground_ml(np.array(pil).astype(np.float64) / 255, a)
a2 = cv2.GaussianBlur(np.clip((a - 0.15) / 0.85, 0, 1), (3, 3), 0)
out = Image.fromarray(np.dstack([(np.clip(fg, 0, 1) * 255).astype(np.uint8), (a2 * 255).astype(np.uint8)]), 'RGBA')
bb = out.split()[3].point(lambda v: 255 if v > 60 else 0).getbbox()
out = out.crop((0, bb[1], out.width, out.height))
out.thumbnail((largura, largura * 1.5))
out.save(dst, 'WEBP', quality=88, method=6)
print('ok', dst, out.size)
