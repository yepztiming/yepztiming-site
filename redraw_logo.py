"""保留原 LOGO 的车+地球图形，仅将文字 YepzParts 改为 YepzTiming。"""
from PIL import Image, ImageDraw, ImageFont

SRC = "yepzparts-site/assets/yepzparts-logo.png"
DST = "yepzparts-site/assets/yepztiming-logo.png"

im = Image.open(SRC).convert("RGBA")
w, h = im.size

# 图形区 y=0..270，文字区 y=305..440；保留原图形不动
top = im.crop((0, 0, w, 270))
canvas = Image.new("RGBA", (w, h), (255, 255, 255, 255))
canvas.paste(top, (0, 0))
d = ImageDraw.Draw(canvas)

text = "YepzTiming"
font_path = "C:/Windows/Fonts/arialbd.ttf"
ink = (31, 49, 83, 255)  # 采样自原图文字

size = 115
while size > 40:
    font = ImageFont.truetype(font_path, size)
    bb = d.textbbox((0, 0), text, font=font)
    if bb[2] - bb[0] <= w - 34:
        break
    size -= 1

bb = d.textbbox((0, 0), text, font=font)
tw, th = bb[2] - bb[0], bb[3] - bb[1]
x = (w - tw) // 2 - bb[0]
# 文字带垂直居中于 305..440
y = 305 + (135 - th) // 2 - bb[1]
d.text((x, y), text, font=font, fill=ink)

# 延续原设计：Y 左上加浅蓝装饰块
y_left = x + bb[0]
deco_top = y + bb[1] + 22
deco = [
    (y_left - 2, deco_top + 10),
    (y_left + 20, deco_top - 2),
    (y_left + 34, deco_top - 2),
    (y_left + 12, deco_top + 10),
]
d.polygon(deco, fill=(143, 169, 201, 255))

canvas.save(DST)
print("saved", DST, "size", canvas.size, "font size", size, "text width", tw)
