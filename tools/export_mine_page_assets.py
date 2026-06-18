from PIL import Image, ImageDraw
from pathlib import Path
import math
import zipfile
import json
import shutil


src_path = Path("outputs/kanzhong-complete-original-design-pngs/04-mine.png")
src = Image.open(src_path).convert("RGBA")
base = Path("outputs/kanzhong-redesigned-pages/04-mine")
icons = base / "icons"
images = base / "images"
svgdir = icons / "svg"
pngdir = icons / "png"
for d in [base, icons, images, svgdir, pngdir]:
    d.mkdir(parents=True, exist_ok=True)

shutil.copyfile(src_path, base / "design.png")
manifest = {"page": "04-mine 我的页面", "design": "design.png", "images": [], "icons": []}


def save_crop(name, box, folder=images):
    im = src.crop(box)
    im.save(folder / name)
    rel = f"{folder.name}/{name}" if folder == images else f"icons/{folder.name}/{name}"
    if folder == images:
        manifest["images"].append({"file": rel, "box": box})
    else:
        manifest["icons"].append({"file": rel, "box": box})


image_crops = {
    "profile-avatar.png": (64, 146, 185, 267),
    "team-avatar-xiaofeng.png": (70, 501, 151, 582),
    "team-avatar-najie.png": (70, 656, 151, 737),
    "team-avatar-hongjie.png": (70, 812, 151, 893),
    "souvenir-cup-photo.png": (48, 1026, 262, 1190),
    "certificate-real-experience.png": (52, 1290, 298, 1433),
    "certificate-certified-experience.png": (318, 1290, 565, 1433),
    "certificate-contribution-star-locked.png": (584, 1290, 829, 1433),
}
for name, box in image_crops.items():
    save_crop(name, box, images)

icon_crops = {
    "heart-original-crop.png": (318, 64, 390, 124),
    "bell-original-crop.png": (640, 16, 716, 92),
    "settings-original-crop.png": (710, 14, 842, 96),
    "profile-edit-pencil-original-crop.png": (430, 225, 488, 274),
    "joined-teams-original-crop.png": (45, 318, 130, 392),
    "month-contribution-star-original-crop.png": (235, 318, 330, 395),
    "certificate-shield-original-crop.png": (360, 318, 455, 395),
    "pending-gift-original-crop.png": (470, 318, 565, 395),
    "team-role-badge-original-crop.png": (334, 503, 385, 532),
    "green-check-small-original-crop.png": (345, 1081, 377, 1112),
    "ribbon-corner-original-crop.png": (720, 960, 815, 1048),
    "task-feedback-icon-original-crop.png": (55, 1544, 104, 1593),
    "task-camera-icon-original-crop.png": (55, 1607, 104, 1656),
    "task-receipt-icon-original-crop.png": (55, 1670, 104, 1719),
    "info-original-crop.png": (40, 1730, 70, 1760),
    "nav-home-original-crop.png": (205, 1776, 248, 1826),
    "nav-team-original-crop.png": (365, 1776, 408, 1826),
    "nav-product-original-crop.png": (527, 1776, 570, 1826),
    "nav-mine-original-crop.png": (688, 1770, 732, 1828),
    "chevron-original-crop.png": (775, 1740, 808, 1766),
}
for name, box in icon_crops.items():
    save_crop(name, box, pngdir)


def write_svg(name, svg):
    (svgdir / name).write_text(svg, encoding="utf-8")
    manifest["icons"].append({"file": f"icons/svg/{name}", "type": "svg"})


def save_png(name, im):
    im.save(pngdir / name)
    manifest["icons"].append({"file": f"icons/png/{name}", "type": "transparent-png"})


stroke = "#3F4953"
red = "#EF6B72"

write_svg(
    "heart-outline.svg",
    '<svg xmlns="http://www.w3.org/2000/svg" width="128" height="128" viewBox="0 0 128 128" fill="none"><path d="M61.5 103C51 88.5 31 79.5 26 59.5C22.3 44.8 31.5 31.5 45 34C55.8 36 60.5 47.5 62.8 58C66.8 44 78.4 23 96 28.5C111.2 33.2 108.9 51.9 98 62C88.5 70.8 75.6 75.4 66 84" stroke="#F3A19B" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></svg>',
)
write_svg(
    "bell-outline.svg",
    f'<svg xmlns="http://www.w3.org/2000/svg" width="128" height="128" viewBox="0 0 128 128" fill="none"><path d="M96 89H32C39.2 81.8 42 75.8 42 59.5C42 45.2 50.7 33.5 64 33.5C77.3 33.5 86 45.2 86 59.5C86 75.8 88.8 81.8 96 89Z" stroke="{stroke}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/><path d="M58 33.8C58.8 27.6 61 24 64 24C67 24 69.2 27.6 70 33.8" stroke="{stroke}" stroke-width="8" stroke-linecap="round"/><path d="M74 99C72 105 68.5 108 64 108C59.5 108 56 105 54 99" stroke="{stroke}" stroke-width="8" stroke-linecap="round"/></svg>',
)
write_svg(
    "settings-outline.svg",
    f'<svg xmlns="http://www.w3.org/2000/svg" width="128" height="128" viewBox="0 0 128 128" fill="none"><path d="M70.7 19.5L75.6 30.5C78.1 31.4 80.5 32.4 82.8 33.8L94.2 29.6L102.4 43.8L93.1 51.4C93.4 54 93.4 56.7 93.1 59.3L102.4 66.9L94.2 81.1L82.8 76.9C80.5 78.3 78.1 79.4 75.6 80.2L70.7 91.2H54.3L49.4 80.2C46.9 79.4 44.5 78.3 42.2 76.9L30.8 81.1L22.6 66.9L31.9 59.3C31.6 56.7 31.6 54 31.9 51.4L22.6 43.8L30.8 29.6L42.2 33.8C44.5 32.4 46.9 31.4 49.4 30.5L54.3 19.5H70.7Z" stroke="{stroke}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/><circle cx="62.5" cy="55.4" r="15.5" stroke="{stroke}" stroke-width="8"/></svg>',
)
write_svg(
    "joined-teams-filled.svg",
    f'<svg xmlns="http://www.w3.org/2000/svg" width="128" height="128" viewBox="0 0 128 128" fill="none"><circle cx="51" cy="43" r="19" fill="{red}"/><path d="M19 100C21.5 79 34.5 67 51 67C67.5 67 80.5 79 83 100C83.5 104.5 80.2 108 75.8 108H26.2C21.8 108 18.5 104.5 19 100Z" fill="{red}"/><circle cx="82" cy="49" r="15" fill="#F29AA0"/><path d="M70 108H101C105.2 108 108.4 104.4 107.4 100.3C103.8 84.2 94.2 75 82 75C75.2 75 69.3 77.8 64.8 83" fill="#F29AA0"/></svg>',
)


def star_points(cx, cy, outer, inner, n=5):
    pts = []
    for i in range(n * 2):
        ang = -math.pi / 2 + i * math.pi / n
        r = outer if i % 2 == 0 else inner
        pts.append((cx + math.cos(ang) * r, cy + math.sin(ang) * r))
    return pts


star = star_points(64, 64, 48, 23)
star_s = " ".join(f"{x:.1f},{y:.1f}" for x, y in star)
write_svg(
    "month-contribution-star.svg",
    f'<svg xmlns="http://www.w3.org/2000/svg" width="128" height="128" viewBox="0 0 128 128" fill="none"><defs><linearGradient id="g" x1="28" y1="18" x2="96" y2="112" gradientUnits="userSpaceOnUse"><stop stop-color="#FFE08A"/><stop offset="1" stop-color="#D99A38"/></linearGradient></defs><polygon points="{star_s}" fill="url(#g)"/></svg>',
)
small_star = " ".join(f"{x:.1f},{y:.1f}" for x, y in star_points(64, 61, 16, 7))
write_svg(
    "certificate-shield-star.svg",
    f'<svg xmlns="http://www.w3.org/2000/svg" width="128" height="128" viewBox="0 0 128 128" fill="none"><defs><linearGradient id="g" x1="30" y1="18" x2="96" y2="112" gradientUnits="userSpaceOnUse"><stop stop-color="#86CF91"/><stop offset="1" stop-color="#4E9C58"/></linearGradient></defs><path d="M64 18L100 31V58C100 83.5 85.5 101.8 64 112C42.5 101.8 28 83.5 28 58V31L64 18Z" fill="url(#g)"/><polygon points="{small_star}" fill="white" opacity="0.96"/></svg>',
)
write_svg(
    "pending-gift-filled.svg",
    '<svg xmlns="http://www.w3.org/2000/svg" width="128" height="128" viewBox="0 0 128 128" fill="none"><defs><linearGradient id="g" x1="28" y1="20" x2="100" y2="112" gradientUnits="userSpaceOnUse"><stop stop-color="#FF8A82"/><stop offset="1" stop-color="#E8525B"/></linearGradient></defs><path d="M28 55H100V104C100 108.4 96.4 112 92 112H36C31.6 112 28 108.4 28 104V55Z" fill="url(#g)"/><path d="M22 42C22 37.6 25.6 34 30 34H98C102.4 34 106 37.6 106 42V58H22V42Z" fill="url(#g)"/><path d="M61 34H50C39 34 35 27.5 37.7 22.4C40.3 17.5 48.2 18.2 55.3 25.1L64 34" fill="#FF9CA0"/><path d="M67 34H78C89 34 93 27.5 90.3 22.4C87.7 17.5 79.8 18.2 72.7 25.1L64 34" fill="#FF9CA0"/><rect x="58" y="34" width="12" height="78" rx="3" fill="white" opacity="0.72"/><rect x="22" y="55" width="84" height="10" fill="white" opacity="0.58"/></svg>',
)
write_svg(
    "edit-pencil-outline.svg",
    f'<svg xmlns="http://www.w3.org/2000/svg" width="128" height="128" viewBox="0 0 128 128" fill="none"><path d="M38 90L42 68L82 28C88 22 98 22 104 28C110 34 110 44 104 50L64 90L38 90Z" stroke="{stroke}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/><path d="M76 34L98 56" stroke="{stroke}" stroke-width="8" stroke-linecap="round"/><path d="M34 108H100" stroke="{stroke}" stroke-width="8" stroke-linecap="round"/></svg>',
)
write_svg(
    "task-feedback-filled.svg",
    '<svg xmlns="http://www.w3.org/2000/svg" width="128" height="128" viewBox="0 0 128 128" fill="none"><rect x="18" y="18" width="92" height="92" rx="28" fill="#78C96D"/><path d="M45 84L48 64L78 34C83 29 91 29 96 34C101 39 101 47 96 52L66 82L45 84Z" fill="white"/><path d="M74 38L92 56" stroke="#78C96D" stroke-width="6" stroke-linecap="round"/><path d="M40 96H88" stroke="white" stroke-width="8" stroke-linecap="round"/></svg>',
)
write_svg(
    "task-camera-filled.svg",
    '<svg xmlns="http://www.w3.org/2000/svg" width="128" height="128" viewBox="0 0 128 128" fill="none"><rect x="18" y="18" width="92" height="92" rx="28" fill="#F5A23E"/><path d="M45 45L52 36H76L83 45H92C97 45 101 49 101 54V87C101 92 97 96 92 96H36C31 96 27 92 27 87V54C27 49 31 45 36 45H45Z" fill="white"/><circle cx="64" cy="70" r="17" fill="#F5A23E"/><circle cx="64" cy="70" r="10" fill="white"/></svg>',
)
write_svg(
    "task-receipt-filled.svg",
    '<svg xmlns="http://www.w3.org/2000/svg" width="128" height="128" viewBox="0 0 128 128" fill="none"><rect x="18" y="18" width="92" height="92" rx="28" fill="#69A9F5"/><path d="M43 34H85C89 34 92 37 92 41V96L82 90L73 96L64 90L55 96L46 90L36 96V41C36 37 39 34 43 34Z" fill="white"/><path d="M49 53H79M49 67H79M49 81H68" stroke="#69A9F5" stroke-width="7" stroke-linecap="round"/></svg>',
)
write_svg(
    "nav-home-outline.svg",
    f'<svg xmlns="http://www.w3.org/2000/svg" width="128" height="128" viewBox="0 0 128 128" fill="none"><path d="M24 59L64 25L104 59" stroke="{stroke}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/><path d="M34 56V104H94V56" stroke="{stroke}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></svg>',
)
write_svg(
    "nav-team-outline.svg",
    f'<svg xmlns="http://www.w3.org/2000/svg" width="128" height="128" viewBox="0 0 128 128" fill="none"><circle cx="50" cy="43" r="18" stroke="{stroke}" stroke-width="8"/><path d="M20 104C23 82 34 70 50 70C66 70 77 82 80 104" stroke="{stroke}" stroke-width="8" stroke-linecap="round"/><circle cx="82" cy="49" r="14" stroke="{stroke}" stroke-width="8"/><path d="M74 74C90 75 101 86 104 104" stroke="{stroke}" stroke-width="8" stroke-linecap="round"/></svg>',
)
write_svg(
    "nav-product-outline.svg",
    f'<svg xmlns="http://www.w3.org/2000/svg" width="128" height="128" viewBox="0 0 128 128" fill="none"><path d="M34 45H94L100 108H28L34 45Z" stroke="{stroke}" stroke-width="8" stroke-linejoin="round"/><path d="M48 45V36C48 27 55 20 64 20C73 20 80 27 80 36V45" stroke="{stroke}" stroke-width="8" stroke-linecap="round"/></svg>',
)
write_svg(
    "nav-mine-filled.svg",
    f'<svg xmlns="http://www.w3.org/2000/svg" width="128" height="128" viewBox="0 0 128 128" fill="none"><circle cx="64" cy="38" r="20" fill="{red}"/><path d="M28 108C32 79 46 66 64 66C82 66 96 79 100 108H28Z" fill="{red}"/></svg>',
)
write_svg(
    "chevron-right.svg",
    f'<svg xmlns="http://www.w3.org/2000/svg" width="128" height="128" viewBox="0 0 128 128" fill="none"><path d="M50 30L84 64L50 98" stroke="{stroke}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></svg>',
)
write_svg(
    "info-outline.svg",
    '<svg xmlns="http://www.w3.org/2000/svg" width="128" height="128" viewBox="0 0 128 128" fill="none"><circle cx="64" cy="64" r="43" stroke="#A58D82" stroke-width="8"/><path d="M64 58V86" stroke="#A58D82" stroke-width="8" stroke-linecap="round"/><circle cx="64" cy="42" r="5" fill="#A58D82"/></svg>',
)


def draw_icon_png(name, kind):
    im = Image.new("RGBA", (128, 128), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if kind == "star":
        d.polygon(star, fill=(233, 188, 91, 255))
    elif kind == "shield":
        d.polygon(
            [(64, 18), (100, 31), (100, 58), (97, 75), (89, 91), (77, 103), (64, 112), (51, 103), (39, 91), (31, 75), (28, 58), (28, 31)],
            fill=(106, 177, 112, 255),
        )
        d.polygon(star_points(64, 61, 16, 7), fill=(255, 255, 255, 245))
    elif kind == "gift":
        d.rounded_rectangle((28, 55, 100, 112), radius=8, fill=(238, 98, 104, 255))
        d.rounded_rectangle((22, 34, 106, 65), radius=9, fill=(238, 98, 104, 255))
        d.pieslice((36, 15, 64, 45), 190, 40, fill=(255, 156, 160, 255))
        d.pieslice((64, 15, 92, 45), 140, 350, fill=(255, 156, 160, 255))
        d.rounded_rectangle((58, 34, 70, 112), radius=3, fill=(255, 255, 255, 180))
        d.rectangle((22, 55, 106, 65), fill=(255, 255, 255, 145))
    elif kind == "joined":
        d.ellipse((32, 24, 70, 62), fill=(239, 107, 114, 255))
        d.rounded_rectangle((19, 72, 83, 108), radius=22, fill=(239, 107, 114, 255))
        d.ellipse((67, 34, 97, 64), fill=(242, 154, 160, 255))
        d.polygon([(64, 83), (72, 76), (82, 75), (95, 80), (104, 93), (108, 103), (106, 108), (70, 108), (69, 101)], fill=(242, 154, 160, 255))
    save_png(name, im)


for name, kind in [
    ("month-contribution-star-transparent.png", "star"),
    ("certificate-shield-star-transparent.png", "shield"),
    ("pending-gift-filled-transparent.png", "gift"),
    ("joined-teams-filled-transparent.png", "joined"),
]:
    draw_icon_png(name, kind)

imgs_html = []
for p in sorted(images.glob("*.png")):
    imgs_html.append(f'<div class="card"><img class="img" src="images/{p.name}"><div>{p.name}</div></div>')
icons_html = []
for p in sorted(pngdir.glob("*.png")):
    icons_html.append(f'<div class="card"><img class="icon" src="icons/png/{p.name}"><div>{p.name}</div></div>')
for p in sorted(svgdir.glob("*.svg")):
    icons_html.append(f'<div class="card"><img class="icon" src="icons/svg/{p.name}"><div>{p.name}</div></div>')

preview = f"""<!doctype html><meta charset="utf-8"><title>04 Mine Assets</title><style>body{{font-family:-apple-system,BlinkMacSystemFont,'Microsoft YaHei',sans-serif;background:#fff8f3;color:#35170f;margin:0;padding:28px}}.hero{{width:280px;border-radius:22px;box-shadow:0 16px 40px #0002}}.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:14px;margin:18px 0 34px}}.card{{background:#fff;border:1px solid #f0ddd5;border-radius:16px;padding:14px;text-align:center;box-shadow:0 10px 26px rgba(98,48,28,.08);font-size:12px;color:#7d665d;word-break:break-all}}.img{{width:100%;height:116px;object-fit:cover;border-radius:12px}}.icon{{width:72px;height:72px;object-fit:contain}}</style><h1>04 我的页面 - 独立素材</h1><p>完整设计图 + 页面图片 + 图标 SVG/PNG。</p><img class="hero" src="design.png"><h2>页面图片</h2><div class="grid">{''.join(imgs_html)}</div><h2>图标</h2><div class="grid">{''.join(icons_html)}</div>"""
(base / "preview.html").write_text(preview, encoding="utf-8")

readme_lines = [
    "# 04 我的页面素材包",
    "",
    "- `design.png`: 完整页面设计图",
    "- `images/`: 页面内容图片，包括头像、纪念品、证书卡片",
    "- `icons/png/`: 从页面裁出的原始图标和重绘透明 PNG",
    "- `icons/svg/`: 可编辑 SVG 图标",
    "- `preview.html`: 素材预览页",
    "",
    "## 图片清单",
]
readme_lines += [f"- images/{p.name}" for p in sorted(images.glob("*.png"))]
readme_lines += ["", "## 图标 PNG"] + [f"- icons/png/{p.name}" for p in sorted(pngdir.glob("*.png"))]
readme_lines += ["", "## 图标 SVG"] + [f"- icons/svg/{p.name}" for p in sorted(svgdir.glob("*.svg"))]
(base / "README.md").write_text("\n".join(readme_lines), encoding="utf-8")
(base / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")

zip_path = Path("outputs/kanzhong-redesigned-pages/04-mine-assets.zip")
if zip_path.exists():
    zip_path.unlink()
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
    for f in base.rglob("*"):
        if f.is_file():
            z.write(f, f.relative_to(base))

print("page folder:", base.resolve())
print("zip:", zip_path.resolve(), zip_path.stat().st_size)
print("images", len(list(images.glob("*.png"))), "png icons", len(list(pngdir.glob("*.png"))), "svg icons", len(list(svgdir.glob("*.svg"))))
