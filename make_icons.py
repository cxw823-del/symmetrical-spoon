# 生成安心帮 APP 图标：绿底圆角 + 白色"安"字
from PIL import Image, ImageDraw, ImageFont
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))

FONT_CANDIDATES = [
    r"C:\Windows\Fonts\msyhbd.ttc",
    r"C:\Windows\Fonts\msyh.ttc",
    r"C:\Windows\Fonts\simhei.ttf",
]
font_path = next((p for p in FONT_CANDIDATES if os.path.exists(p)), None)
if font_path is None:
    raise SystemExit("未找到中文字体")

for size in (192, 512):
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    # 圆角绿色背景
    d.rounded_rectangle([0, 0, size - 1, size - 1], radius=int(size * 0.22), fill=(26, 107, 60, 255))
    # 白色"安"字
    font = ImageFont.truetype(font_path, int(size * 0.6))
    text = "安"
    bbox = d.textbbox((0, 0), text, font=font)
    w, h = bbox[2] - bbox[0], bbox[3] - bbox[1]
    d.text(((size - w) / 2 - bbox[0], (size - h) / 2 - bbox[1]), text, font=font, fill=(255, 255, 255, 255))
    img.save(f"icon-{size}.png")
    print(f"icon-{size}.png done")