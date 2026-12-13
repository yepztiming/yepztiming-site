# -*- coding: utf-8 -*-
"""后台上传图片自动加水印模块。

设计要点：
- 源文件（cms/assets/...）永远保持无水印原样，水印只写到发布目录（yepzparts-site/assets/...）。
  这样每次 Netlify 构建都是从干净原图重新加一次水印，不会叠加、不会越变越糊（幂等）。
- 水印居中、半透明、字号较小，带一圈淡白描边，保证深浅底色的图片上都清晰但不突兀。
- 文件名和扩展名保持不变，避免破坏产品 JSON 里的 image 路径引用。
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import os

TEXT = "www.yepztiming.com"

_FONT_CANDIDATES = [
    "C:/Windows/Fonts/arial.ttf",
    "C:/Windows/Fonts/arialbd.ttf",
    "C:/Windows/Fonts/segoeui.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
]
_FONT = next((p for p in _FONT_CANDIDATES if os.path.exists(p)), None)

EXTS = {".png", ".jpg", ".jpeg", ".webp", ".bmp"}


def _font_for(width):
    # 小水印：字号约为图宽的 2.4%，并给出上下限
    size = max(14, min(64, int(width * 0.024)))
    return ImageFont.truetype(_FONT, size) if _FONT else ImageFont.load_default()


def add_watermark(src: Path, dst: Path) -> bool:
    """给单张图片加居中水印并保存到 dst；失败返回 False。"""
    try:
        im = Image.open(src).convert("RGBA")
        w, h = im.size
        layer = Image.new("RGBA", im.size, (0, 0, 0, 0))
        draw = ImageDraw.Draw(layer)
        font = _font_for(w)

        bbox = draw.textbbox((0, 0), TEXT, font=font)
        tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
        # 居中：扣掉 bbox 左上偏移，保证文字中心落在图片正中
        x = (w - tw) // 2 - bbox[0]
        y = (h - th) // 2 - bbox[1]

        # 淡白描边 + 半透明深灰文字
        draw.text((x, y), TEXT, font=font, fill=(0, 0, 0, 120),
                  stroke_width=2, stroke_fill=(255, 255, 255, 150))

        out = Image.alpha_composite(im, layer).convert("RGB")
        dst.parent.mkdir(parents=True, exist_ok=True)
        ext = src.suffix.lower()
        if ext in (".jpg", ".jpeg"):
            out.save(dst, "JPEG", quality=88, optimize=True)
        elif ext == ".webp":
            out.save(dst, "WEBP", quality=88, method=6)
        elif ext == ".png":
            out.save(dst, "PNG", optimize=True)
        else:
            out.save(dst, "WEBP", quality=88)
        return True
    except Exception as ex:
        print("watermark failed", src.name, ex)
        return False


def process_dir(src_dir: Path, dst_dir: Path) -> int:
    """把源目录里所有图片加居中水印后写到目标目录，返回处理数量。"""
    if not src_dir.exists():
        return 0
    dst_dir.mkdir(parents=True, exist_ok=True)
    count = 0
    for f in sorted(src_dir.iterdir()):
        if not f.is_file() or f.suffix.lower() not in EXTS:
            continue
        if add_watermark(f, dst_dir / f.name):
            count += 1
    return count


if __name__ == "__main__":
    import sys
    src = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("cms/assets/uploads")
    dst = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("yepzparts-site/assets/uploads")
    print("watermarked", process_dir(src, dst), "images ->", dst)
