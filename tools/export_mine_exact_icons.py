from pathlib import Path
from PIL import Image
import zipfile


src = Image.open("outputs/kanzhong-complete-original-design-pngs/04-mine.png").convert("RGBA")
base = Path("outputs/kanzhong-redesigned-pages/04-mine")
exact = base / "icons" / "exact-png"
exact_crop = base / "icons" / "exact-crop-png"
exact.mkdir(parents=True, exist_ok=True)
exact_crop.mkdir(parents=True, exist_ok=True)

# Tight boxes from the original design image, not from browser comment overlays.
icons = {
    "heart": ((323, 70, 372, 115), "pink"),
    "bell": ((655, 24, 703, 72), "dark"),
    "settings": ((724, 22, 775, 74), "dark"),
    "profile-edit-pencil": ((433, 229, 462, 258), "dark"),
    "joined-teams": ((58, 328, 113, 371), "pink"),
    "month-contribution-star": ((246, 326, 304, 382), "gold"),
    "certificate-shield-star": ((374, 326, 430, 382), "green"),
    "pending-gift": ((486, 326, 544, 382), "pink"),
    "team-role-badge-xiaofeng": ((334, 503, 384, 532), "pink_text"),
    "team-role-badge-najie": ((334, 658, 384, 687), "pink_text"),
    "team-role-badge-hongjie": ((334, 814, 384, 843), "pink_text"),
    "green-check-1": ((344, 1080, 373, 1110), "green"),
    "green-check-2": ((344, 1121, 373, 1151), "green"),
    "ribbon-corner": ((713, 960, 811, 1058), "all_non_bg"),
    "task-feedback": ((56, 1545, 104, 1593), "green_circle"),
    "task-camera": ((56, 1608, 104, 1656), "orange_circle"),
    "task-receipt": ((56, 1671, 104, 1719), "blue_circle"),
    "info": ((43, 1732, 67, 1756), "muted_dark"),
    "nav-home": ((208, 1776, 244, 1822), "dark"),
    "nav-team": ((366, 1776, 405, 1822), "dark"),
    "nav-product": ((529, 1776, 566, 1822), "dark"),
    "nav-mine": ((690, 1770, 730, 1828), "pink"),
    "chevron": ((777, 1738, 807, 1768), "dark"),
}


def keep_pixel(r, g, b, a, mode):
    if a < 8:
        return False
    mx, mn = max(r, g, b), min(r, g, b)
    sat = mx - mn
    dark = mx < 170 and sat < 85
    pink = r > 175 and 55 < g < 185 and 70 < b < 190 and r - g > 25 and r - b > 20
    gold = r > 160 and 105 < g < 215 and 35 < b < 170 and r >= g - 8 and g > b + 20
    green = 45 < r < 175 and 120 < g < 225 and 70 < b < 190 and g > r + 25 and g > b + 15
    blue = 50 < r < 160 and 120 < g < 205 and b > 170 and b > r + 30
    orange = r > 180 and 105 < g < 185 and b < 120
    white = r > 220 and g > 220 and b > 220
    muted = mx < 190 and sat < 55

    if mode == "dark":
        return dark or (muted and mx < 150)
    if mode == "muted_dark":
        return muted and mx < 175
    if mode == "pink":
        return pink
    if mode == "pink_text":
        return pink or (r > 165 and g < 150 and b < 155)
    if mode == "gold":
        return gold
    if mode == "green":
        return green or white
    if mode == "green_circle":
        return green or white
    if mode == "orange_circle":
        return orange or white
    if mode == "blue_circle":
        return blue or white
    if mode == "all_non_bg":
        return pink or gold or orange or (r > 170 and g > 100 and b > 100 and sat > 30)
    return False


def center_canvas(im, size=128, max_inner=96):
    box = im.getbbox()
    if not box:
        return Image.new("RGBA", (size, size), (0, 0, 0, 0))
    im = im.crop(box)
    scale = min(max_inner / im.width, max_inner / im.height, 4)
    im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.Resampling.LANCZOS)
    canvas = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    canvas.alpha_composite(im, ((size - im.width) // 2, (size - im.height) // 2))
    return canvas


for name, (box, mode) in icons.items():
    crop = src.crop(box)
    crop.save(exact_crop / f"{name}-crop.png")
    transparent = crop.copy()
    pix = transparent.load()
    for y in range(transparent.height):
        for x in range(transparent.width):
            r, g, b, a = pix[x, y]
            if keep_pixel(r, g, b, a, mode):
                pix[x, y] = (r, g, b, a)
            else:
                pix[x, y] = (0, 0, 0, 0)
    center_canvas(transparent).save(exact / f"{name}.png")

items = "".join(
    f'<div class="card"><img src="icons/exact-png/{p.name}"><span>{p.name}</span></div>'
    for p in sorted(exact.glob("*.png"))
)
html = f"""<!doctype html><meta charset="utf-8"><title>04 Mine Exact Icons</title>
<style>body{{font-family:-apple-system,BlinkMacSystemFont,"Microsoft YaHei",sans-serif;background:#fff8f3;color:#35170f;margin:0;padding:28px}}.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(140px,1fr));gap:14px}}.card{{background:#fff;border:1px solid #f0ddd5;border-radius:16px;padding:14px;text-align:center;box-shadow:0 10px 26px #62301c14;font-size:12px;color:#7d665d;word-break:break-all}}img{{width:72px;height:72px;object-fit:contain}}</style>
<h1>04 我的页面 - 设计稿原样抠图图标</h1><p>这些 PNG 来自原始设计稿像素抠图，优先用于高还原。</p><div class="grid">{items}</div>"""
(base / "exact-icons-preview.html").write_text(html, encoding="utf-8")

readme = base / "README.md"
old = readme.read_text(encoding="utf-8") if readme.exists() else ""
addition = """

## 高还原图标

- `icons/exact-png/`: 从原始设计稿像素直接抠出的透明 PNG，优先用于高还原。
- `icons/exact-crop-png/`: 原图局部裁图，用于核对。
- `exact-icons-preview.html`: 高还原图标预览页。
"""
if "## 高还原图标" not in old:
    readme.write_text(old + addition, encoding="utf-8")

zip_path = Path("outputs/kanzhong-redesigned-pages/04-mine-assets.zip")
if zip_path.exists():
    zip_path.unlink()
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
    for f in base.rglob("*"):
        if f.is_file():
            z.write(f, f.relative_to(base))

print("exact icons:", len(list(exact.glob("*.png"))))
print("folder:", exact.resolve())
print("zip:", zip_path.resolve(), zip_path.stat().st_size)
