from pathlib import Path
import shutil
import subprocess
import zipfile
import math
from PIL import Image, ImageDraw


ROOT = Path("outputs/kanzhong-redesigned-pages/04-mine-v2")
ICONS = ROOT / "icons"
SVG_DIR = ICONS / "svg"
PNG_DIR = ICONS / "png-512"
IMG_DIR = ROOT / "images"

for d in [ROOT, SVG_DIR, PNG_DIR, IMG_DIR]:
    d.mkdir(parents=True, exist_ok=True)

edge = Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")

ASSET_SRC = Path("outputs/assets/css")
for name in [
    "leader-najie.png",
    "leader-xiaofeng.png",
    "leader-hongjie.png",
    "souvenir-cup.png",
]:
    if (ASSET_SRC / name).exists():
        shutil.copyfile(ASSET_SRC / name, IMG_DIR / name)

icons = {
    "heart-soft": """<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 128 128" fill="none"><path d="M61.5 103C51 88.5 31 79.5 26 59.5C22.3 44.8 31.5 31.5 45 34C55.8 36 60.5 47.5 62.8 58C66.8 44 78.4 23 96 28.5C111.2 33.2 108.9 51.9 98 62C88.5 70.8 75.6 75.4 66 84" stroke="#F3A19B" stroke-width="7.5" stroke-linecap="round" stroke-linejoin="round"/></svg>""",
    "bell": """<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 128 128" fill="none"><path d="M95 88H33C39.8 81.2 42 74.5 42 59.5C42 45.2 50.7 33 64 33C77.3 33 86 45.2 86 59.5C86 74.5 88.2 81.2 95 88Z" stroke="#3F4953" stroke-width="7.5" stroke-linecap="round" stroke-linejoin="round"/><path d="M58 33.5C58.8 27.4 61 24 64 24C67 24 69.2 27.4 70 33.5" stroke="#3F4953" stroke-width="7.5" stroke-linecap="round"/><path d="M74 99C72 105 68.5 108 64 108C59.5 108 56 105 54 99" stroke="#3F4953" stroke-width="7.5" stroke-linecap="round"/></svg>""",
    "settings": """<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 128 128" fill="none"><path d="M70.7 19.5L75.6 30.5C78.1 31.4 80.5 32.4 82.8 33.8L94.2 29.6L102.4 43.8L93.1 51.4C93.4 54 93.4 56.7 93.1 59.3L102.4 66.9L94.2 81.1L82.8 76.9C80.5 78.3 78.1 79.4 75.6 80.2L70.7 91.2H54.3L49.4 80.2C46.9 79.4 44.5 78.3 42.2 76.9L30.8 81.1L22.6 66.9L31.9 59.3C31.6 56.7 31.6 54 31.9 51.4L22.6 43.8L30.8 29.6L42.2 33.8C44.5 32.4 46.9 31.4 49.4 30.5L54.3 19.5H70.7Z" stroke="#3F4953" stroke-width="7.5" stroke-linecap="round" stroke-linejoin="round"/><circle cx="62.5" cy="55.4" r="15.5" stroke="#3F4953" stroke-width="7.5"/></svg>""",
    "joined-teams": """<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 128 128" fill="none"><circle cx="50" cy="42" r="18" fill="#EF6B72"/><path d="M19 100C21.5 79.5 34 68 50 68C66 68 78.5 79.5 81 100C81.5 104.5 78.2 108 73.8 108H26.2C21.8 108 18.5 104.5 19 100Z" fill="#EF6B72"/><circle cx="82" cy="49" r="15" fill="#F29AA0"/><path d="M68 108H101C105.2 108 108.4 104.4 107.4 100.3C103.8 84.2 94.2 75 82 75C75 75 69.1 78.1 64.8 83.4C67.6 90 68.2 97.4 68 108Z" fill="#F29AA0"/></svg>""",
    "star": """<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 128 128" fill="none"><defs><linearGradient id="g" x1="27" y1="16" x2="98" y2="112"><stop stop-color="#FFE08A"/><stop offset="1" stop-color="#D99A38"/></linearGradient></defs><path d="M64 18L77.8 47.5L110 51.5L86.2 73.8L92.4 106L64 90.2L35.6 106L41.8 73.8L18 51.5L50.2 47.5L64 18Z" fill="url(#g)"/></svg>""",
    "shield-star": """<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 128 128" fill="none"><defs><linearGradient id="g" x1="30" y1="18" x2="96" y2="112"><stop stop-color="#86CF91"/><stop offset="1" stop-color="#4E9C58"/></linearGradient></defs><path d="M64 18L100 31V58C100 83.5 85.5 101.8 64 112C42.5 101.8 28 83.5 28 58V31L64 18Z" fill="url(#g)"/><path d="M64 42L69.4 54.1L82.5 55.5L72.6 64.3L75.3 77.4L64 70.7L52.7 77.4L55.4 64.3L45.5 55.5L58.6 54.1L64 42Z" fill="white"/></svg>""",
    "gift": """<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 128 128" fill="none"><defs><linearGradient id="g" x1="28" y1="20" x2="100" y2="112"><stop stop-color="#FF8A82"/><stop offset="1" stop-color="#E8525B"/></linearGradient></defs><path d="M28 55H100V104C100 108.4 96.4 112 92 112H36C31.6 112 28 108.4 28 104V55Z" fill="url(#g)"/><path d="M22 42C22 37.6 25.6 34 30 34H98C102.4 34 106 37.6 106 42V58H22V42Z" fill="url(#g)"/><path d="M61 34H50C39 34 35 27.5 37.7 22.4C40.3 17.5 48.2 18.2 55.3 25.1L64 34" fill="#FF9CA0"/><path d="M67 34H78C89 34 93 27.5 90.3 22.4C87.7 17.5 79.8 18.2 72.7 25.1L64 34" fill="#FF9CA0"/><rect x="58" y="34" width="12" height="78" rx="3" fill="white" opacity="0.72"/><rect x="22" y="55" width="84" height="10" fill="white" opacity="0.58"/></svg>""",
    "edit": """<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 128 128" fill="none"><path d="M38 90L42 68L82 28C88 22 98 22 104 28C110 34 110 44 104 50L64 90H38Z" stroke="#3F4953" stroke-width="7.5" stroke-linecap="round" stroke-linejoin="round"/><path d="M76 34L98 56" stroke="#3F4953" stroke-width="7.5" stroke-linecap="round"/><path d="M34 108H100" stroke="#3F4953" stroke-width="7.5" stroke-linecap="round"/></svg>""",
    "check-circle": """<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 128 128" fill="none"><circle cx="64" cy="64" r="36" fill="#69B775"/><path d="M47 64L59 76L82 52" stroke="white" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></svg>""",
    "verify-check": """<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 128 128" fill="none"><circle cx="64" cy="64" r="41" fill="#D9A647"/><path d="M44 63L58 77L86 49" stroke="white" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/></svg>""",
    "confetti-ribbon": """<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 128 128" fill="none"><defs><linearGradient id="r" x1="20" y1="14" x2="104" y2="111"><stop stop-color="#FFAAA2"/><stop offset="1" stop-color="#E34E58"/></linearGradient><linearGradient id="g" x1="36" y1="32" x2="94" y2="92"><stop stop-color="#FFE6A8"/><stop offset="1" stop-color="#D59B32"/></linearGradient></defs><path d="M86 10L118 42L100 46L96 64L64 32L86 10Z" fill="url(#r)" opacity=".96"/><path d="M44 84L20 108L26 82L2 76L34 66L44 84Z" fill="#F6B6A8" opacity=".65"/><circle cx="62" cy="62" r="30" fill="url(#g)"/><path d="M62 30V94M30 62H94M40.8 40.8L83.2 83.2M83.2 40.8L40.8 83.2" stroke="#FFF6D5" stroke-width="7" stroke-linecap="round"/><circle cx="62" cy="62" r="12" fill="#F36B66"/><path d="M18 36L26 28M26 42L38 40M92 94L106 108M101 82L116 78" stroke="#F36B66" stroke-width="6" stroke-linecap="round"/></svg>""",
    "cert-medal-gold": """<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 128 128" fill="none"><defs><linearGradient id="g" x1="28" y1="12" x2="98" y2="104"><stop stop-color="#FFE7A8"/><stop offset=".55" stop-color="#E9B449"/><stop offset="1" stop-color="#C9812F"/></linearGradient></defs><path d="M48 81L39 116L61 102L75 124L82 87" fill="#E45856"/><path d="M79 81L89 116L68 102L53 124L47 87" fill="#C8404F"/><circle cx="64" cy="54" r="42" fill="#FBE7B7"/><circle cx="64" cy="54" r="34" fill="url(#g)"/><circle cx="64" cy="54" r="25" fill="none" stroke="#FFF1C8" stroke-width="5"/><path d="M64 33L70.5 47L86 49L74.5 59.5L77.5 75L64 67.5L50.5 75L53.5 59.5L42 49L57.5 47L64 33Z" fill="#F8D26E" stroke="#B97624" stroke-width="3" stroke-linejoin="round"/></svg>""",
    "cert-medal-purple": """<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 128 128" fill="none"><defs><linearGradient id="p" x1="28" y1="12" x2="98" y2="104"><stop stop-color="#D8C8FF"/><stop offset=".55" stop-color="#9D7AD7"/><stop offset="1" stop-color="#6546B5"/></linearGradient></defs><path d="M48 81L39 116L61 102L75 124L82 87" fill="#7653C8"/><path d="M79 81L89 116L68 102L53 124L47 87" fill="#5C3BA7"/><circle cx="64" cy="54" r="42" fill="#EFE6FF"/><circle cx="64" cy="54" r="34" fill="url(#p)"/><circle cx="64" cy="54" r="25" fill="none" stroke="#F7F0FF" stroke-width="5"/><path d="M64 33L70.5 47L86 49L74.5 59.5L77.5 75L64 67.5L50.5 75L53.5 59.5L42 49L57.5 47L64 33Z" fill="#BDA5EF" stroke="#6847B1" stroke-width="3" stroke-linejoin="round"/></svg>""",
    "certificate-lock": """<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 128 128" fill="none"><rect x="35" y="54" width="58" height="48" rx="10" fill="#9EA3A8"/><path d="M47 54V43C47 32.5 54.2 24 64 24C73.8 24 81 32.5 81 43V54" stroke="#9EA3A8" stroke-width="10" stroke-linecap="round"/><path d="M64 73V84" stroke="white" stroke-width="8" stroke-linecap="round"/><circle cx="64" cy="70" r="5" fill="white"/></svg>""",
    "cert-top-corners-gold": """<svg xmlns="http://www.w3.org/2000/svg" width="600" height="80" viewBox="0 0 600 80" fill="none"><g stroke="#E9C28B" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round" opacity=".78"><path d="M0 8H82"/><path d="M8 0V62"/><path d="M8 20C22 27 29 39 26 53"/><path d="M18 26C30 24 39 17 44 7"/><path d="M18 43C33 43 45 35 53 23"/><path d="M26 60C39 55 49 55 59 61"/><path d="M600 8H518"/><path d="M592 0V62"/><path d="M592 20C578 27 571 39 574 53"/><path d="M582 26C570 24 561 17 556 7"/><path d="M582 43C567 43 555 35 547 23"/><path d="M574 60C561 55 551 55 541 61"/></g></svg>""",
    "cert-top-corners-purple": """<svg xmlns="http://www.w3.org/2000/svg" width="600" height="80" viewBox="0 0 600 80" fill="none"><g stroke="#C8B6EA" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round" opacity=".78"><path d="M0 8H82"/><path d="M8 0V62"/><path d="M8 20C22 27 29 39 26 53"/><path d="M18 26C30 24 39 17 44 7"/><path d="M18 43C33 43 45 35 53 23"/><path d="M26 60C39 55 49 55 59 61"/><path d="M600 8H518"/><path d="M592 0V62"/><path d="M592 20C578 27 571 39 574 53"/><path d="M582 26C570 24 561 17 556 7"/><path d="M582 43C567 43 555 35 547 23"/><path d="M574 60C561 55 551 55 541 61"/></g></svg>""",
    "cert-left-corners-gray": """<svg xmlns="http://www.w3.org/2000/svg" width="90" height="280" viewBox="0 0 90 280" fill="none"><g stroke="#C7CBCC" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round" opacity=".72"><path d="M0 8H70"/><path d="M8 0V82"/><path d="M8 20C22 29 28 45 24 65"/><path d="M18 28C31 26 40 18 45 7"/><path d="M17 51C31 51 43 43 52 30"/><path d="M22 73C36 66 49 65 61 72"/><path d="M0 272H70"/><path d="M8 280V198"/><path d="M8 260C22 251 28 235 24 215"/><path d="M18 252C31 254 40 262 45 273"/><path d="M17 229C31 229 43 237 52 250"/><path d="M22 207C36 214 49 215 61 208"/></g></svg>""",
    "task-feedback": """<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 128 128" fill="none"><rect x="18" y="18" width="92" height="92" rx="28" fill="#78C96D"/><path d="M45 84L48 64L78 34C83 29 91 29 96 34C101 39 101 47 96 52L66 82L45 84Z" fill="white"/><path d="M74 38L92 56" stroke="#78C96D" stroke-width="6" stroke-linecap="round"/><path d="M40 96H88" stroke="white" stroke-width="8" stroke-linecap="round"/></svg>""",
    "task-camera": """<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 128 128" fill="none"><rect x="18" y="18" width="92" height="92" rx="28" fill="#F5A23E"/><path d="M45 45L52 36H76L83 45H92C97 45 101 49 101 54V87C101 92 97 96 92 96H36C31 96 27 92 27 87V54C27 49 31 45 36 45H45Z" fill="white"/><circle cx="64" cy="70" r="17" fill="#F5A23E"/><circle cx="64" cy="70" r="10" fill="white"/></svg>""",
    "task-receipt": """<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 128 128" fill="none"><rect x="18" y="18" width="92" height="92" rx="28" fill="#69A9F5"/><path d="M43 34H85C89 34 92 37 92 41V96L82 90L73 96L64 90L55 96L46 90L36 96V41C36 37 39 34 43 34Z" fill="white"/><path d="M49 53H79M49 67H79M49 81H68" stroke="#69A9F5" stroke-width="7" stroke-linecap="round"/></svg>""",
    "home": """<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 128 128" fill="none"><path d="M24 59L64 25L104 59" stroke="#3F4953" stroke-width="7.5" stroke-linecap="round" stroke-linejoin="round"/><path d="M34 56V104H94V56" stroke="#3F4953" stroke-width="7.5" stroke-linecap="round" stroke-linejoin="round"/></svg>""",
    "team": """<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 128 128" fill="none"><circle cx="50" cy="43" r="18" stroke="#3F4953" stroke-width="7.5"/><path d="M20 104C23 82 34 70 50 70C66 70 77 82 80 104" stroke="#3F4953" stroke-width="7.5" stroke-linecap="round"/><circle cx="82" cy="49" r="14" stroke="#3F4953" stroke-width="7.5"/><path d="M74 74C90 75 101 86 104 104" stroke="#3F4953" stroke-width="7.5" stroke-linecap="round"/></svg>""",
    "bag": """<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 128 128" fill="none"><path d="M34 45H94L100 108H28L34 45Z" stroke="#3F4953" stroke-width="7.5" stroke-linejoin="round"/><path d="M48 45V36C48 27 55 20 64 20C73 20 80 27 80 36V45" stroke="#3F4953" stroke-width="7.5" stroke-linecap="round"/></svg>""",
    "mine-active": """<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 128 128" fill="none"><circle cx="64" cy="38" r="20" fill="#EF4F52"/><path d="M28 108C32 79 46 66 64 66C82 66 96 79 100 108H28Z" fill="#EF4F52"/></svg>""",
    "chevron": """<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 128 128" fill="none"><path d="M50 30L84 64L50 98" stroke="#7A6A64" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></svg>""",
    "info": """<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 128 128" fill="none"><circle cx="64" cy="64" r="43" stroke="#A58D82" stroke-width="7.5"/><path d="M64 58V86" stroke="#A58D82" stroke-width="7.5" stroke-linecap="round"/><circle cx="64" cy="42" r="5" fill="#A58D82"/></svg>""",
}

for name, svg in icons.items():
    (SVG_DIR / f"{name}.svg").write_text(svg, encoding="utf-8")


def path_url(p: Path) -> str:
    return "file:///" + str(p.resolve()).replace("\\", "/")


def scale_pts(pts, s):
    return [(int(x * s), int(y * s)) for x, y in pts]


def star_points(cx, cy, outer, inner, n=5):
    pts = []
    for i in range(n * 2):
        ang = -math.pi / 2 + i * math.pi / n
        r = outer if i % 2 == 0 else inner
        pts.append((cx + math.cos(ang) * r, cy + math.sin(ang) * r))
    return pts


def png_icon(name, draw_func):
    s = 4
    im = Image.new("RGBA", (128 * s, 128 * s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    draw_func(d, s)
    im = im.resize((512, 512), Image.Resampling.LANCZOS)
    im.save(PNG_DIR / f"{name}.png")


def line(d, pts, color, width, s):
    d.line(scale_pts(pts, s), fill=color, width=int(width * s), joint="curve")


def ellipse(d, box, fill, outline=None, width=1, s=1):
    box = tuple(int(v * s) for v in box)
    d.ellipse(box, fill=fill, outline=outline, width=int(width * s) if outline else 1)


def rounded(d, box, radius, fill, outline=None, width=1, s=1):
    box = tuple(int(v * s) for v in box)
    d.rounded_rectangle(box, radius=int(radius * s), fill=fill, outline=outline, width=int(width * s) if outline else 1)


def polygon(d, pts, fill, s):
    d.polygon(scale_pts(pts, s), fill=fill)


def draw_png_icons():
    dark = (63, 73, 83, 255)
    red = (239, 107, 114, 255)
    red2 = (242, 154, 160, 255)
    gold = (233, 188, 91, 255)
    green = (106, 177, 112, 255)
    gift_red = (255, 126, 122, 255)
    gift_dark = (232, 82, 91, 255)
    white = (255, 255, 255, 255)
    muted = (122, 106, 100, 255)

    png_icon("joined-teams", lambda d, s: (
        ellipse(d, (32, 24, 70, 62), red, s=s),
        rounded(d, (19, 72, 83, 108), 22, red, s=s),
        ellipse(d, (67, 34, 97, 64), red2, s=s),
        polygon(d, [(64, 83), (72, 76), (82, 75), (95, 80), (104, 93), (108, 103), (106, 108), (70, 108), (69, 101)], red2, s),
    ))
    png_icon("star", lambda d, s: polygon(d, [(64,18),(77.8,47.5),(110,51.5),(86.2,73.8),(92.4,106),(64,90.2),(35.6,106),(41.8,73.8),(18,51.5),(50.2,47.5)], gold, s))
    png_icon("shield-star", lambda d, s: (
        polygon(d, [(64,18),(100,31),(100,58),(97,75),(89,91),(77,103),(64,112),(51,103),(39,91),(31,75),(28,58),(28,31)], green, s),
        polygon(d, star_points(64,61,16,7), white, s),
    ))
    png_icon("gift", lambda d, s: (
        rounded(d, (28,55,100,112), 8, gift_dark, s=s),
        rounded(d, (22,34,106,65), 9, gift_red, s=s),
        d.pieslice(tuple(int(v*s) for v in (36,15,64,45)), 190, 40, fill=red2),
        d.pieslice(tuple(int(v*s) for v in (64,15,92,45)), 140, 350, fill=red2),
        rounded(d, (58,34,70,112), 3, (255,238,235,230), s=s),
        d.rectangle(tuple(int(v*s) for v in (22,55,106,65)), fill=(255,238,235,170)),
    ))
    png_icon("check-circle", lambda d, s: (
        ellipse(d, (28,28,100,100), (105,183,117,255), s=s),
        line(d, [(47,64),(59,76),(82,52)], white, 9, s),
    ))
    png_icon("mine-active", lambda d, s: (
        ellipse(d, (44,18,84,58), (239,79,82,255), s=s),
        polygon(d, [(28,108),(32,79),(46,66),(64,66),(82,66),(96,79),(100,108)], (239,79,82,255), s),
    ))
    png_icon("verify-check", lambda d, s: (
        ellipse(d, (23,23,105,105), (217,166,71,255), s=s),
        line(d, [(44,63),(58,77),(86,49)], white, 10, s),
    ))
    png_icon("confetti-ribbon", lambda d, s: (
        polygon(d, [(86,10),(118,42),(100,46),(96,64),(64,32)], (232,84,91,245), s),
        polygon(d, [(44,84),(20,108),(26,82),(2,76),(34,66)], (246,182,168,170), s),
        ellipse(d, (32,32,92,92), (221,159,50,255), s=s),
        line(d, [(62,30),(62,94),(30,62),(94,62),(40.8,40.8),(83.2,83.2),(83.2,40.8),(40.8,83.2)], (255,246,213,255), 7, s),
        ellipse(d, (50,50,74,74), (243,107,102,255), s=s),
        line(d, [(18,36),(26,28),(26,42),(38,40),(92,94),(106,108),(101,82),(116,78)], (243,107,102,255), 6, s),
    ))
    png_icon("cert-medal-gold", lambda d, s: (
        polygon(d, [(48,81),(39,116),(61,102),(75,124),(82,87)], (228,88,86,255), s),
        polygon(d, [(79,81),(89,116),(68,102),(53,124),(47,87)], (200,64,79,255), s),
        ellipse(d, (22,12,106,96), (251,231,183,255), s=s),
        ellipse(d, (30,20,98,88), (224,166,61,255), s=s),
        ellipse(d, (39,29,89,79), (0,0,0,0), outline=(255,241,200,255), width=5, s=s),
        polygon(d, [(64,33),(70,47),(86,49),(74,60),(78,75),(64,68),(50,75),(54,60),(42,49),(58,47)], (248,210,110,255), s),
    ))
    png_icon("cert-medal-purple", lambda d, s: (
        polygon(d, [(48,81),(39,116),(61,102),(75,124),(82,87)], (118,83,200,255), s),
        polygon(d, [(79,81),(89,116),(68,102),(53,124),(47,87)], (92,59,167,255), s),
        ellipse(d, (22,12,106,96), (239,230,255,255), s=s),
        ellipse(d, (30,20,98,88), (150,114,215,255), s=s),
        ellipse(d, (39,29,89,79), (0,0,0,0), outline=(247,240,255,255), width=5, s=s),
        polygon(d, [(64,33),(70,47),(86,49),(74,60),(78,75),(64,68),(50,75),(54,60),(42,49),(58,47)], (189,165,239,255), s),
    ))
    png_icon("certificate-lock", lambda d, s: (
        rounded(d, (35,54,93,102), 10, (158,163,168,255), s=s),
        line(d, [(47,54),(47,43),(50,32),(58,25),(64,24),(70,25),(78,32),(81,43),(81,54)], (158,163,168,255), 10, s),
        ellipse(d, (59,65,69,75), white, s=s),
        line(d, [(64,73),(64,84)], white, 8, s),
    ))
    def corner_pair(color):
        return lambda d, s: (
            line(d, [(14,38),(14,11),(41,11),(18,33),(23,36),(30,30),(34,18),(41,11)], color, 2.4, s),
            line(d, [(114,38),(114,11),(87,11),(110,33),(105,36),(98,30),(94,18),(87,11)], color, 2.4, s),
        )
    png_icon("cert-top-corners-gold", corner_pair((233,194,139,255)))
    png_icon("cert-top-corners-purple", corner_pair((200,182,234,255)))
    png_icon("cert-left-corners-gray", lambda d, s: (
        line(d, [(38,14),(11,14),(11,41),(33,18),(36,23),(30,30),(18,34),(11,41)], (199,203,204,255), 2.4, s),
        line(d, [(38,114),(11,114),(11,87),(33,110),(36,105),(30,98),(18,94),(11,87)], (199,203,204,255), 2.4, s),
    ))
    png_icon("heart-soft", lambda d, s: line(d, [(61,103),(50,88),(31,80),(26,60),(23,45),(32,32),(45,34),(56,36),(61,48),(63,58),(68,44),(79,23),(96,29),(111,33),(109,52),(98,62),(88,71),(76,76),(66,84)], (243,161,155,255), 7.5, s))
    png_icon("bell", lambda d, s: (
        line(d, [(33,88),(39,81),(42,74),(42,59),(43,46),(51,36),(64,33),(77,36),(85,46),(86,59),(86,74),(89,81),(95,88)], dark, 7.5, s),
        line(d, [(58,33),(60,26),(64,24),(68,26),(70,33)], dark, 7.5, s),
        line(d, [(54,99),(58,106),(64,108),(70,106),(74,99)], dark, 7.5, s),
    ))
    png_icon("settings", lambda d, s: (
        polygon(d, star_points(64,64,46,36,12), dark, s),
        ellipse(d, (38,38,90,90), (0,0,0,0), outline=(0,0,0,0), s=s),
        ellipse(d, (48,48,80,80), (0,0,0,0), outline=(0,0,0,0), s=s),
    ))
    # Replace the crude filled gear with a clean outline from strokes.
    im = Image.new("RGBA", (2048, 2048), (0, 0, 0, 0))
    gd = ImageDraw.Draw(im)
    pts = scale_pts(star_points(64,64,46,36,12), 16)
    gd.line(pts + [pts[0]], fill=dark, width=120, joint="curve")
    gd.ellipse(tuple(int(v*16) for v in (49,49,79,79)), outline=dark, width=120)
    im.resize((512,512), Image.Resampling.LANCZOS).save(PNG_DIR / "settings.png")

    for name, draw in {
        "home": lambda d, s: (line(d, [(24,59),(64,25),(104,59)], dark, 7.5, s), line(d, [(34,56),(34,104),(94,104),(94,56)], dark, 7.5, s)),
        "team": lambda d, s: (ellipse(d, (32,25,68,61), (0,0,0,0), outline=dark, width=7.5, s=s), line(d, [(20,104),(28,82),(50,70),(72,82),(80,104)], dark, 7.5, s), ellipse(d, (68,35,96,63), (0,0,0,0), outline=dark, width=7.5, s=s), line(d, [(74,74),(90,75),(104,104)], dark, 7.5, s)),
        "bag": lambda d, s: (line(d, [(34,45),(94,45),(100,108),(28,108),(34,45)], dark, 7.5, s), line(d, [(48,45),(48,36),(55,20),(64,20),(73,20),(80,36),(80,45)], dark, 7.5, s)),
        "chevron": lambda d, s: line(d, [(50,30),(84,64),(50,98)], muted, 8, s),
        "info": lambda d, s: (ellipse(d, (21,21,107,107), (0,0,0,0), outline=(165,141,130,255), width=7.5, s=s), line(d, [(64,58),(64,86)], (165,141,130,255), 7.5, s), ellipse(d, (59,37,69,47), (165,141,130,255), s=s)),
        "edit": lambda d, s: (line(d, [(38,90),(42,68),(82,28),(104,50),(64,90),(38,90)], dark, 7.5, s), line(d, [(76,34),(98,56)], dark, 7.5, s), line(d, [(34,108),(100,108)], dark, 7.5, s)),
        "task-feedback": lambda d, s: (rounded(d, (18,18,110,110), 28, (120,201,109,255), s=s), polygon(d, [(45,84),(48,64),(78,34),(96,52),(66,82)], white, s), line(d, [(40,96),(88,96)], white, 8, s)),
        "task-camera": lambda d, s: (rounded(d, (18,18,110,110), 28, (245,162,62,255), s=s), polygon(d, [(45,45),(52,36),(76,36),(83,45),(92,45),(101,54),(101,87),(92,96),(36,96),(27,87),(27,54),(36,45)], white, s), ellipse(d, (47,53,81,87), (245,162,62,255), s=s), ellipse(d, (54,60,74,80), white, s=s)),
        "task-receipt": lambda d, s: (rounded(d, (18,18,110,110), 28, (105,169,245,255), s=s), polygon(d, [(43,34),(85,34),(92,41),(92,96),(82,90),(73,96),(64,90),(55,96),(46,90),(36,96),(36,41)], white, s), line(d, [(49,53),(79,53),(49,67),(79,67),(49,81),(68,81)], (105,169,245,255), 7, s)),
    }.items():
        png_icon(name, draw)

draw_png_icons()

html = """<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>04 我的页面 v2</title>
<style>
*{box-sizing:border-box}html,body{width:100%;overflow-x:hidden}body{margin:0;background:#fff8f3;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif;color:#311a12}.phone{width:100%;max-width:640px;min-height:100svh;margin:0 auto;background:radial-gradient(circle at 20% 82px,#fff 0,#fff8f1 220px,transparent 260px),linear-gradient(180deg,#fff8f2,#fffdfb 50%,#fff7f1);padding:clamp(16px,4.6vw,24px) clamp(12px,4.2vw,24px) 92px;position:relative;overflow-x:hidden}.top{display:flex;justify-content:space-between;align-items:flex-start;gap:10px}.title{position:relative;min-width:0;flex:1;padding-right:clamp(38px,14vw,70px)}.title h1{font-size:clamp(27px,8vw,34px);line-height:1.05;margin:0;font-weight:950;letter-spacing:.5px;color:#3d1a0f}.subtitle{margin-top:10px;font-size:clamp(13px,3.7vw,15px);color:#6f625b;display:flex;align-items:center;gap:8px;white-space:nowrap}.slash{width:36px;height:3px;border-radius:6px;background:#f36f6b;flex:0 0 auto}.top-icons{display:flex;gap:clamp(12px,4vw,18px);padding-top:4px;flex:0 0 auto}.ico{width:24px;height:24px;object-fit:contain}.heart{position:absolute;left:clamp(210px,58vw,276px);top:41px;width:31px;height:31px;opacity:.78;transform:rotate(-12deg);filter:drop-shadow(0 5px 9px rgba(243,161,155,.16));pointer-events:none;animation:heartFloat 3.8s ease-in-out infinite;transform-origin:55% 55%}@keyframes heartFloat{0%,100%{transform:translate3d(0,0,0) rotate(-12deg) scale(1);opacity:.66}38%{transform:translate3d(5px,-9px,0) rotate(5deg) scale(1.08);opacity:.92}70%{transform:translate3d(-2px,-4px,0) rotate(-20deg) scale(.97);opacity:.76}}@media (prefers-reduced-motion:reduce){.heart{animation:none}}.card{background:rgba(255,255,255,.86);border:1px solid #f0ded6;border-radius:18px;box-shadow:0 14px 38px rgba(98,48,28,.08);overflow:hidden}.profile{margin-top:24px;padding:18px 14px 0}.profile-head{display:grid;grid-template-columns:clamp(72px,18vw,92px) minmax(0,1fr) auto;gap:clamp(10px,3.2vw,14px);align-items:center}.avatar{width:clamp(70px,18vw,84px);height:clamp(70px,18vw,84px);border-radius:50%;object-fit:cover}.name{font-size:clamp(22px,6.2vw,25px);font-weight:950}.verify{display:inline-flex;align-items:center;gap:3px;font-size:13px;color:#9b6a25;border:1px solid #e5c488;background:#fff5dc;border-radius:8px;padding:2px 7px 2px 5px;margin-left:8px;vertical-align:middle}.verify:before{content:"";width:13px;height:13px;display:inline-block;background:url("icons/svg/verify-check.svg") center/contain no-repeat}.bio{font-size:14px;color:#665851;margin-top:8px}.pill{height:34px;border-radius:999px;border:1px solid #eadbd2;background:#fffaf6;color:#44352f;padding:0 12px;display:flex;align-items:center;gap:5px;font-size:13px;font-weight:750;white-space:nowrap}.stats{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));border-top:1px solid #f0ded6;margin-top:17px}.stat{padding:15px 4px 16px;text-align:center;border-right:1px solid #f0ded6;min-width:0}.stat:last-child{border-right:0}.stat img{width:34px;height:34px}.stat-label{font-size:12px;color:#776860;margin-top:4px}.stat-num{font-size:25px;line-height:1;font-weight:950;margin-top:4px}.section{display:flex;justify-content:space-between;align-items:center;margin:18px 2px 10px;gap:10px}.section h2{font-size:21px;margin:0;font-weight:950}.small-link{font-size:13px;color:#8f6d5c;display:flex;align-items:center;white-space:nowrap}.team-card{padding:0 12px}.team-row{display:grid;grid-template-columns:62px minmax(0,1fr) auto 14px;gap:12px;align-items:center;padding:12px 0;border-bottom:1px solid #f1e4dd}.team-row:last-child{border-bottom:0}.team-row .avatar{width:58px;height:58px}.team-name{font-weight:950;font-size:17px}.captain{font-size:12px;color:#ff6a62;border:1px solid #ffbbb5;border-radius:7px;padding:1px 5px;margin-left:4px}.muted{color:#75675f;font-size:12px;margin-top:4px}.metric{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px;margin-top:6px}.metric span{font-size:12px;color:#8a7b73}.metric b{display:block;font-size:15px;color:#2f201a}.money{color:#ef4f52!important}.btn{height:36px;border:0;border-radius:999px;background:linear-gradient(135deg,#ff7770,#ef4f52);color:#fff;font-weight:900;padding:0 16px;white-space:nowrap}.souvenir{position:relative;margin-top:12px;display:grid;grid-template-columns:minmax(112px,145px) minmax(0,1fr) auto;gap:12px;padding:44px 12px 12px;background:linear-gradient(105deg,#fff8e9,#fff0e5)}.souvenir-kicker{position:absolute;left:14px;top:12px;font-size:18px;font-weight:950;color:#8b3a22}.confetti-deco{position:absolute;right:-3px;top:-8px;width:62px;height:62px;object-fit:contain;filter:drop-shadow(0 8px 12px rgba(218,93,65,.16))}.souvenir-photo{width:100%;height:96px;border-radius:12px;object-fit:cover}.souvenir h3{margin:3px 0 8px;font-size:20px;display:flex;align-items:center;gap:6px;flex-wrap:nowrap;min-width:0}.souvenir h3 .title-text{min-width:0;overflow-wrap:break-word}.tag{display:inline-flex;align-items:center;flex:0 0 auto;white-space:nowrap;font-size:11px;line-height:1;border:1px solid #dea467;border-radius:7px;color:#a26324;padding:3px 5px}.check-line{font-size:12px;color:#5e6b55;margin:6px 0;display:flex;gap:6px;align-items:center}.mini-check{width:16px;height:16px;flex:0 0 auto}.cert-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;padding:10px 10px 14px}.cert{height:90px;border-radius:10px;background:#fff7ec;border:1px solid #efd4b2;text-align:center;padding:18px 6px 0;font-weight:900;color:#9b512d}.cert:nth-child(2){background:#f5f1ff;border-color:#d9cdf7;color:#704a9b}.cert:nth-child(3){background:#f1f2f2;border-color:#d7d9dc;color:#71767b}.dots{text-align:center;margin-top:-7px}.dot{display:inline-block;width:6px;height:6px;border-radius:50%;background:#d6cfca;margin:0 5px}.dot.on{background:#ef5b55}.tasks{padding:0 12px}.task{display:grid;grid-template-columns:42px minmax(0,1fr) auto auto;gap:10px;align-items:center;padding:10px 0;border-bottom:1px solid #f0e2dc}.task:last-child{border-bottom:0}.task-icon{width:36px;height:36px}.task-title{font-weight:850}.score{font-size:13px;color:#f08318;margin-right:8px;white-space:nowrap}.task-btn{height:30px;border-radius:999px;background:#fff0ef;color:#ef4f52;border:0;padding:0 14px;font-weight:850;white-space:nowrap}.rule{min-height:34px;margin-top:10px;border-radius:999px;background:#fff2e8;color:#8a5d42;font-size:12px;display:flex;align-items:center;gap:6px;padding:7px 10px}.rule span{margin-left:auto;white-space:nowrap;flex:0 0 auto}.rule img:last-child{flex:0 0 auto}.bottom{position:fixed;left:50%;transform:translateX(-50%);width:100%;max-width:640px;bottom:0;height:72px;background:rgba(255,255,255,.95);border-top:1px solid #eadbd2;display:grid;grid-template-columns:repeat(4,1fr);z-index:10}.nav{display:grid;place-items:center;align-content:center;gap:4px;font-size:12px;color:#544842}.nav img{width:25px;height:25px}.nav.active{color:#ef4f52;font-weight:900}@media (max-width:380px){.profile-head{grid-template-columns:72px minmax(0,1fr)}.profile-head .pill{grid-column:2;justify-self:start;margin-top:4px}.team-row{grid-template-columns:54px minmax(0,1fr);gap:10px}.team-row>.btn{grid-column:2;justify-self:start;margin-top:8px}.team-row>img:last-child{display:none}.metric{gap:4px}.metric span{font-size:11px}.souvenir{grid-template-columns:112px minmax(0,1fr)}.souvenir>div:last-child{grid-column:1/3;grid-template-columns:1fr auto;display:grid;align-items:center}.souvenir-kicker{font-size:16px}.confetti-deco{width:54px;height:54px}.task{grid-template-columns:38px minmax(0,1fr) auto}.score{display:none}.cert{font-size:13px}.subtitle{white-space:normal}.heart{left:auto;right:16px;top:36px}.rule{border-radius:16px}.rule span{white-space:nowrap}}
.cert-card{padding:10px 10px 14px}.cert-card .cert-grid{padding:0;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}.cert-card .cert{position:relative;min-height:94px;height:auto;border-radius:7px;border:1px solid #efd4b2;background:linear-gradient(135deg,#fffaf3,#fff3df);text-align:center;padding:22px 8px 8px;overflow:hidden;box-shadow:inset 0 0 0 2px rgba(255,255,255,.6);color:#954b27}.cert-card .cert:before,.cert-card .cert:after{content:"";position:absolute;width:40px;height:40px;border:2px solid currentColor;opacity:.16}.cert-card .cert:before{left:7px;top:7px;border-right:0;border-bottom:0;border-radius:8px 0 0 0}.cert-card .cert:after{right:7px;top:7px;border-left:0;border-bottom:0;border-radius:0 8px 0 0}.cert-card .cert-title{position:relative;z-index:1;font-size:15px;font-weight:950;line-height:1.15;white-space:nowrap}.cert-card .cert-team{position:relative;z-index:1;margin-top:10px;font-size:12px;color:#5f4a40}.cert-card .cert-date{position:relative;z-index:1;margin-top:8px;font-size:11px;color:#8a6650;white-space:nowrap}.cert-card .cert-medal{position:absolute;right:7px;bottom:-2px;width:39px;height:39px;object-fit:contain}.cert-card .cert.purple{background:linear-gradient(135deg,#fbf8ff,#f1eaff);border-color:#dacdf4;color:#724196}.cert-card .cert.locked{background:linear-gradient(135deg,#f7f7f5,#ecefee);border-color:#d8dcda;color:#73787d}.cert-card .cert.locked .cert-team,.cert-card .cert.locked .cert-date{color:#777f82}.cert-card .cert-lock{position:absolute;right:9px;top:15px;width:20px;height:20px}.cert-card .dots{margin-top:10px;line-height:1}.card:has(>.cert-grid){padding:10px 10px 14px}.card:has(>.cert-grid) .cert-grid{padding:0;gap:8px}.card:has(>.cert-grid) .cert{position:relative;min-height:94px;height:auto;border-radius:7px;border:1px solid #efd4b2;background:linear-gradient(135deg,#fffaf3,#fff3df);padding:24px 6px 8px;overflow:hidden;box-shadow:inset 0 0 0 2px rgba(255,255,255,.64);font-size:15px;line-height:1.15;color:#954b27}.card:has(>.cert-grid) .cert:before{content:"";position:absolute;inset:7px;border:2px solid currentColor;border-right-color:transparent;border-bottom-color:transparent;border-radius:8px 0 0 0;opacity:.14;pointer-events:none}.card:has(>.cert-grid) .cert:after{content:"";position:absolute;right:7px;bottom:-2px;width:39px;height:39px;background:url("icons/svg/cert-medal-gold.svg") center/contain no-repeat}.card:has(>.cert-grid) .cert:nth-child(2){background:linear-gradient(135deg,#fbf8ff,#f1eaff);border-color:#dacdf4;color:#724196}.card:has(>.cert-grid) .cert:nth-child(2):after{background-image:url("icons/svg/cert-medal-purple.svg")}.card:has(>.cert-grid) .cert:nth-child(3){background:linear-gradient(135deg,#f7f7f5,#ecefee);border-color:#d8dcda;color:#73787d}.card:has(>.cert-grid) .cert:nth-child(3):after{top:16px;right:12px;bottom:auto;width:20px;height:20px;background-image:url("icons/svg/certificate-lock.svg")}.card:has(>.cert-grid) .cert .muted{display:block;margin-top:10px;color:#5f4a40}.card:has(>.cert-grid) .cert:first-child .muted:after{content:"2024.05.15 获得";display:block;margin-top:8px;font-size:11px;color:#8a6650;white-space:nowrap}.card:has(>.cert-grid) .cert:nth-child(2) .muted:after{content:"2024.05.20 获得";display:block;margin-top:8px;font-size:11px;color:#7a6591;white-space:nowrap}.card:has(>.cert-grid) .cert:nth-child(3) .muted{color:#777f82}.card:has(>.cert-grid) .dots{margin-top:10px;line-height:1}@media (max-width:380px){.cert-card .cert-title,.card:has(>.cert-grid) .cert{font-size:13px}.cert-card .cert,.card:has(>.cert-grid) .cert{padding-left:5px;padding-right:5px}.cert-card .cert-medal,.card:has(>.cert-grid) .cert:after{width:32px;height:32px}}
.card:has(>.cert-grid) .cert:first-child:after,.card:has(>.cert-grid) .cert:nth-child(2):after{right:3px!important;bottom:-6px!important;width:34px!important;height:34px!important}.card:has(>.cert-grid) .cert:first-child .muted:after,.card:has(>.cert-grid) .cert:nth-child(2) .muted:after{font-size:10px!important;font-weight:600!important;margin-top:8px!important}.card:has(>.cert-grid) .cert:nth-child(3):after{top:15px!important;right:10px!important;width:20px!important;height:20px!important}.card:has(>.cert-grid) .cert-grid{display:flex!important;overflow-x:auto;overflow-y:hidden;scroll-snap-type:x mandatory;scroll-behavior:smooth;-webkit-overflow-scrolling:touch;touch-action:pan-x;padding-bottom:4px;scrollbar-width:none;cursor:grab;user-select:none}.card:has(>.cert-grid) .cert-grid.dragging{cursor:grabbing;scroll-snap-type:none;scroll-behavior:auto}.card:has(>.cert-grid) .cert-grid::-webkit-scrollbar{display:none}.card:has(>.cert-grid) .cert{flex:0 0 calc((100% - 16px)/3);scroll-snap-align:start;padding-bottom:12px!important}.card:has(>.cert-grid) .cert:before{inset:7px!important;border:1.5px solid currentColor!important;border-radius:7px!important;opacity:.16!important}.card:has(>.cert-grid) .cert:nth-child(n+4){opacity:.96}.card:has(>.cert-grid) .cert:nth-child(3n+1){background:linear-gradient(135deg,#fffaf3,#fff3df);border-color:#efd4b2;color:#954b27}.card:has(>.cert-grid) .cert:nth-child(3n+1):after{right:3px!important;bottom:-6px!important;width:34px!important;height:34px!important;background-image:url("icons/svg/cert-medal-gold.svg")}.card:has(>.cert-grid) .cert:nth-child(3n+2){background:linear-gradient(135deg,#fbf8ff,#f1eaff);border-color:#dacdf4;color:#724196}.card:has(>.cert-grid) .cert:nth-child(3n+2):after{right:3px!important;bottom:-6px!important;width:34px!important;height:34px!important;background-image:url("icons/svg/cert-medal-purple.svg")}.card:has(>.cert-grid) .cert:nth-child(3n){background:linear-gradient(135deg,#f7f7f5,#ecefee);border-color:#d8dcda;color:#73787d}.card:has(>.cert-grid) .cert:nth-child(3n):after{top:15px!important;right:10px!important;width:20px!important;height:20px!important;background-image:url("icons/svg/certificate-lock.svg")}.card:has(>.cert-grid) .dot{cursor:pointer}
.card:has(>.cert-grid) .cert:nth-child(3n+1){background:linear-gradient(135deg,#fffaf3,#fff3df)!important;background-color:#fff7ec}.card:has(>.cert-grid) .cert:nth-child(3n+2){background:linear-gradient(135deg,#fbf8ff,#f1eaff)!important;background-color:#f5f1ff}.card:has(>.cert-grid) .cert:nth-child(3n){background:linear-gradient(135deg,#f7f7f5,#ecefee)!important;background-color:#f1f2f2}
.subtitle .heart{position:relative!important;left:auto!important;right:auto!important;top:auto!important;width:25px!important;height:25px!important;margin-left:0!important;flex:0 0 auto!important;align-self:center!important}
</style>
</head>
<body><main class="phone">
  <div class="top"><div class="title"><h1>我的小队身份</h1><div class="subtitle"><span class="slash"></span>一起选好物，一起被看见 <img class="heart" src="icons/svg/heart-soft.svg"></div></div><div class="top-icons"><img class="ico" src="icons/svg/bell.svg"><img class="ico" src="icons/svg/settings.svg"></div></div>
  <section class="card profile"><div class="profile-head"><img class="avatar" src="images/leader-najie.png"><div><div class="name">小美 <span class="verify">已认证</span></div><div class="bio">认真生活，热爱分享好物 <img class="ico" style="width:16px;height:16px;vertical-align:middle" src="icons/svg/edit.svg"></div></div><div class="pill">个人资料 <img style="width:12px" src="icons/svg/chevron.svg"></div></div><div class="stats"><div class="stat"><img src="icons/svg/joined-teams.svg"><div class="stat-label">已加入小队</div><div class="stat-num">3</div></div><div class="stat"><img src="icons/svg/star.svg"><div class="stat-label">本月总贡献</div><div class="stat-num">286</div></div><div class="stat"><img src="icons/svg/shield-star.svg"><div class="stat-label">获得证书</div><div class="stat-num">2</div></div><div class="stat"><img src="icons/svg/gift.svg"><div class="stat-label">待领纪念品</div><div class="stat-num">1</div></div></div></section>
  <div class="section"><h2>我加入的小队</h2><div class="small-link">全部小队 <img style="width:12px" src="icons/svg/chevron.svg"></div></div>
  <section class="card team-card">
    <div class="team-row"><img class="avatar" src="images/leader-xiaofeng.png"><div><div class="team-name">小凤小队 <span class="captain">队长</span></div><div class="muted">128位队员</div><div class="metric"><span>本月总奖金<b class="money">¥5,000</b></span><span>我的贡献<b>128</b></span><span>我的排名<b>12</b></span><span>活动产品<b>6/10</b></span></div></div><button class="btn">进入小队</button><img style="width:12px" src="icons/svg/chevron.svg"></div>
    <div class="team-row"><img class="avatar" src="images/leader-najie.png"><div><div class="team-name">娜姐小队 <span class="captain">队长</span></div><div class="muted">96位队员</div><div class="metric"><span>本月总奖金<b class="money">¥3,000</b></span><span>我的贡献<b>86</b></span><span>我的排名<b>18</b></span><span>活动产品<b>6/10</b></span></div></div><button class="btn">进入小队</button><img style="width:12px" src="icons/svg/chevron.svg"></div>
    <div class="team-row"><img class="avatar" src="images/leader-hongjie.png"><div><div class="team-name">红姐小队 <span class="captain">队长</span></div><div class="muted">72位队员</div><div class="metric"><span>本月总奖金<b class="money">¥2,500</b></span><span>我的贡献<b>72</b></span><span>我的排名<b>25</b></span><span>活动产品<b>5/10</b></span></div></div><button class="btn">进入小队</button><img style="width:12px" src="icons/svg/chevron.svg"></div>
  </section>
  <section class="card souvenir"><div class="souvenir-kicker">待领取的小队纪念品</div><img class="confetti-deco" src="icons/svg/confetti-ribbon.svg"><img class="souvenir-photo" src="images/souvenir-cup.png"><div><h3><span class="title-text">小凤暖心纪念杯</span><span class="tag">限量30份</span></h3><div class="check-line"><img class="mini-check" src="icons/svg/check-circle.svg">提交真实反馈（已完成）</div><div class="check-line"><img class="mini-check" src="icons/svg/check-circle.svg">上传产品实拍（已完成）</div><div class="muted">完成条件，可申请领取</div></div><div style="display:grid;align-content:center;gap:8px;text-align:center"><button class="btn" style="height:45px;font-size:18px">申请领取</button><span class="muted">剩余名额：12份</span></div></section>
  <div class="section"><h2>我的荣誉证书</h2><div class="small-link">全部证书 <img style="width:12px" src="icons/svg/chevron.svg"></div></div>
  <section class="card"><div class="cert-grid"><div class="cert">真实体验官<br><span class="muted">小凤小队</span></div><div class="cert">认证真实体验官<br><span class="muted">娜姐小队</span></div><div class="cert">小队贡献之星<br><span class="muted">达成条件后解锁</span></div></div><div class="dots"><span class="dot on"></span><span class="dot"></span><span class="dot"></span></div></section>
  <div class="section"><h2>本月待完成</h2><span class="muted">完成可获得贡献值和证书进度</span></div>
  <section class="card tasks"><div class="task"><img class="task-icon" src="icons/svg/task-feedback.svg"><div><div class="task-title">写1条真实反馈</div><div class="muted">分享你的使用感受和真实体验</div></div><span class="score">+20 贡献值</span><button class="task-btn">去完成</button></div><div class="task"><img class="task-icon" src="icons/svg/task-camera.svg"><div><div class="task-title">上传产品实拍</div><div class="muted">拍下你正在使用的产品照片</div></div><span class="score">+10 贡献值</span><button class="task-btn">去完成</button></div><div class="task"><img class="task-icon" src="icons/svg/task-receipt.svg"><div><div class="task-title">购物截图（选填）</div><div class="muted">上传购物截图，帮助队长确认真实使用</div></div><span class="score">+10 贡献值</span><button class="task-btn">去上传</button></div></section>
  <div class="rule"><img style="width:16px" src="icons/svg/info.svg">规则说明：同一产品只能由一个小队录入；每队每月最多选择10个活动产品。<span style="margin-left:auto">查看详情</span><img style="width:10px" src="icons/svg/chevron.svg"></div>
  <nav class="bottom"><div class="nav"><img src="icons/svg/home.svg">首页</div><div class="nav"><img src="icons/svg/team.svg">小队</div><div class="nav"><img src="icons/svg/bag.svg">产品</div><div class="nav active"><img src="icons/svg/mine-active.svg">我的</div></nav>
</main><script>
(() => {
  const grid = document.querySelector('.card > .cert-grid');
  if (!grid) return;
  const dots = grid.parentElement.querySelectorAll('.dot');
  const originals = Array.from(grid.children);
  for (let round = 1; round <= 2; round += 1) {
    originals.forEach((node, index) => {
      const clone = node.cloneNode(true);
      clone.dataset.clone = `${round}-${index + 1}`;
      grid.appendChild(clone);
    });
  }
  const updateDots = () => {
    const pageWidth = Math.max(1, grid.clientWidth);
    const page = Math.round(grid.scrollLeft / pageWidth);
    const active = Math.max(0, Math.min(dots.length - 1, page));
    dots.forEach((dot, index) => dot.classList.toggle('on', index === active));
  };
  grid.addEventListener('scroll', () => requestAnimationFrame(updateDots), { passive: true });
  dots.forEach((dot, index) => dot.addEventListener('click', () => {
    grid.scrollTo({ left: grid.clientWidth * index, behavior: 'smooth' });
  }));
  let pressed = false;
  let startX = 0;
  let startLeft = 0;
  const endDrag = () => {
    if (!pressed) return;
    pressed = false;
    grid.classList.remove('dragging');
    const page = Math.round(grid.scrollLeft / Math.max(1, grid.clientWidth));
    grid.scrollTo({ left: grid.clientWidth * page, behavior: 'smooth' });
  };
  grid.addEventListener('pointerdown', event => {
    pressed = true;
    startX = event.clientX;
    startLeft = grid.scrollLeft;
    grid.classList.add('dragging');
    grid.setPointerCapture?.(event.pointerId);
  });
  grid.addEventListener('pointermove', event => {
    if (!pressed) return;
    grid.scrollLeft = startLeft - (event.clientX - startX);
  });
  grid.addEventListener('pointerup', endDrag);
  grid.addEventListener('pointercancel', endDrag);
  grid.addEventListener('pointerleave', endDrag);
  updateDots();
})();
</script></body></html>"""

(ROOT / "design-source.html").write_text(html, encoding="utf-8")

if edge.exists():
    subprocess.run(
        [
            str(edge),
            "--headless",
            "--disable-gpu",
            "--hide-scrollbars",
            "--window-size=430,1500",
            f"--screenshot={(ROOT / 'design.png').resolve()}",
            path_url(ROOT / "design-source.html"),
        ],
        check=False,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )

readme = """# 04 我的页面 v2

这一版按源文件方式交付：

- `design-source.html`: 页面设计源文件，页面里直接引用 `icons/svg`。
- `design.png`: 由源文件导出的页面设计图。
- `icons/svg`: 图标源文件。
- `icons/png-512`: 由同一批 SVG 导出的高清透明 PNG。
- `images`: 页面图片素材。

重点：页面里的图标和单独导出的图标来自同一份 SVG 源，不再从页面 PNG 里反向抠图。
"""
(ROOT / "README.md").write_text(readme, encoding="utf-8")

zip_path = ROOT.parent / "04-mine-v2-assets.zip"
if zip_path.exists():
    zip_path.unlink()
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
    for f in ROOT.rglob("*"):
        if f.is_file():
            z.write(f, f.relative_to(ROOT))

print("folder:", ROOT.resolve())
print("zip:", zip_path.resolve(), zip_path.stat().st_size)
print("svg icons:", len(list(SVG_DIR.glob("*.svg"))), "png icons:", len(list(PNG_DIR.glob("*.png"))))
