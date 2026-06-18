from pathlib import Path
import shutil
import zipfile

import clr

clr.AddReference("System.Drawing")
from System.Drawing import Bitmap, Rectangle  # noqa: E402
from System.Drawing.Imaging import ImageFormat  # noqa: E402


BASE = Path(__file__).resolve().parents[1]
REF = BASE / "outputs/kanzhong-complete-original-design-pngs/09-leaderboard.png"
ROOT = BASE / "outputs/kanzhong-standard-mobile-suite"
ASSETS = ROOT / "leaderboard-assets"
IMG_DIR = ASSETS / "images"
ICON_DIR = ASSETS / "icons"


def crop_png(src: Path, dst: Path, box):
    bmp = Bitmap(str(src))
    rect = Rectangle(*box)
    clone = bmp.Clone(rect, bmp.PixelFormat)
    dst.parent.mkdir(parents=True, exist_ok=True)
    clone.Save(str(dst), ImageFormat.Png)
    clone.Dispose()
    bmp.Dispose()


for folder in (IMG_DIR, ICON_DIR):
    folder.mkdir(parents=True, exist_ok=True)

shutil.copy2(REF, ASSETS / "reference-09-leaderboard.png")

crops = {
    "hero-trophy.png": (604, 105, 220, 178),
    "avatar-huahua.png": (150, 494, 104, 104),
    "avatar-xiaoyudi.png": (381, 452, 110, 110),
    "avatar-xiaomei.png": (622, 494, 104, 104),
    "avatar-yangguang.png": (121, 678, 56, 56),
    "avatar-nuannuan.png": (121, 742, 56, 56),
    "avatar-lingling.png": (121, 805, 56, 56),
    "avatar-xiaofang.png": (121, 866, 56, 56),
    "avatar-tingting.png": (121, 928, 56, 56),
    "avatar-guoguo.png": (121, 990, 56, 56),
    "avatar-qiqi.png": (121, 1053, 56, 56),
    "product-shampoo.png": (106, 1326, 92, 72),
    "product-kettle.png": (106, 1430, 92, 72),
    "product-cream.png": (106, 1536, 92, 72),
    "product-bag.png": (106, 1643, 92, 72),
    "product-mask.png": (106, 1747, 92, 72),
}
for name, box in crops.items():
    crop_png(REF, IMG_DIR / name, box)

icons = {
    "back.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 36 36" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 7 11 18l11 11"/></svg>',
    "down.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2.7" stroke-linecap="round" stroke-linejoin="round"><path d="m9 12 7 7 7-7"/></svg>',
    "crown.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><path d="M8 17l10 9 6-15 6 15 10-9-4 20H12L8 17Z" fill="#fff"/><circle cx="8" cy="17" r="3" fill="#fff"/><circle cx="24" cy="11" r="3" fill="#fff"/><circle cx="40" cy="17" r="3" fill="#fff"/></svg>',
    "info.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"><circle cx="21" cy="21" r="16"/><path d="M21 19v10M21 13h.1"/></svg>',
    "badge-gold.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><path d="M24 5 39 11v12c0 11-6 17-15 22C15 40 9 34 9 23V11l15-6Z" fill="#efa43a"/><path d="m17 24 5 5 10-13" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "badge-purple.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><path d="M24 5 39 11v12c0 11-6 17-15 22C15 40 9 34 9 23V11l15-6Z" fill="#9b79df"/><path d="m17 24 5 5 10-13" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
}
for name, text in icons.items():
    (ICON_DIR / name).write_text(text, encoding="utf-8")

rows = [
    (4, "avatar-xiaomei.png", "阳光", 980, "真实体验官", "gold"),
    (5, "avatar-huahua.png", "暖暖", 860, "真实体验官", "gold"),
    (6, "avatar-xiaoyudi.png", "玲玲", 720, "认证真实体验官", "purple"),
    (7, "avatar-xiaomei.png", "小芳", 680, "", ""),
    (8, "avatar-huahua.png", "婷婷", 560, "", ""),
    (9, "avatar-xiaoyudi.png", "果果", 480, "真实体验官", "gold"),
    (10, "avatar-xiaomei.png", "琪琪", 420, "", ""),
]
row_html = "\n".join(
    f'''<div class="rank-row"><span class="num">{num}</span><img src="leaderboard-assets/images/{avatar}" alt=""><b>{name}</b><span class="score">贡献值 <strong>{score}</strong> 分</span>{f'<em class="cert {kind}"><img src="leaderboard-assets/icons/badge-{kind}.svg" alt="">{cert}</em>' if cert else '<span></span>'}</div>'''
    for num, avatar, name, score, cert, kind in rows
)

products = [
    (1, "product-shampoo.png", "氨基酸柔顺洗发水套装", 1000, 5, "red"),
    (2, "product-kettle.png", "养生壶 1.5L", 800, 8, "blue"),
    (3, "product-cream.png", "保湿修护面霜", 600, 3, "orange"),
    (4, "product-bag.png", "通勤托特包 大容量", 700, 2, "gray"),
    (5, "product-mask.png", "真丝眼罩 遮光睡眠款", 500, 7, "gray"),
]
product_html = "\n".join(
    f'''<div class="product-row"><span class="pnum {color}">{num}</span><img src="leaderboard-assets/images/{img}" alt=""><div><h3>{title}</h3><p>榜奖金池 <b>¥{bonus:,}</b></p></div><div class="my-rank">我的产品排名<br><b>第 {rank} 名</b></div><button data-action="view">看榜</button></div>'''
    for num, img, title, bonus, rank, color in products
)

html = f'''<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>小凤小队榜单</title>
  <style>
    *{{box-sizing:border-box}}body{{margin:0;background:#fff6ef;color:#2b1510;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",Arial,sans-serif}}button{{font:inherit;border:0;background:transparent;cursor:pointer}}.phone{{width:min(100%,852px);margin:0 auto;min-height:100vh;padding:34px 32px 26px;background:linear-gradient(135deg,#fffaf7 0%,#fff 50%,#fff4eb 100%)}}.topbar{{display:grid;grid-template-columns:68px 1fr 174px;align-items:center}}.back{{width:48px;height:48px;color:#2b1510}}.back img{{width:48px;height:48px}}.topbar h1{{margin:0;text-align:center;font-size:34px;font-weight:950}}.team-select{{height:50px;border:1px solid #efcdb7;border-radius:999px;color:#d94a2b;background:#fff8f3;font-size:22px;font-weight:850;display:flex;align-items:center;justify-content:center;gap:6px}}.team-select img{{width:22px;height:22px}}
    .summary{{margin-top:24px;border:1px solid #f0d7c6;border-radius:16px;background:linear-gradient(100deg,#fff7ed 0%,#fffdfb 58%,#fff0e8 100%);min-height:200px;display:grid;grid-template-columns:1fr 270px;align-items:center;padding:26px 24px 16px;position:relative;overflow:hidden}}.summary-art{{position:absolute;right:18px;bottom:0;width:240px;height:175px;object-fit:cover}}.summary-grid{{position:relative;z-index:2;display:grid;grid-template-columns:270px 1px 130px 1px 130px;align-items:center;gap:24px}}.money label,.small-stat label{{display:block;color:#733626;font-size:22px;margin-bottom:8px}}.money b{{color:#ef4f52;font-size:62px;line-height:1;font-weight:950}}.divider{{height:70px;background:#ead1c0}}.small-stat b{{font-size:31px}}.summary-note{{position:relative;z-index:2;margin-top:14px;display:inline-flex;gap:7px;align-items:center;border:1px solid #e2aa71;border-radius:999px;color:#a86531;font-size:17px;padding:4px 10px}}.summary-note img{{width:18px;height:18px}}
    .tabs{{margin-top:24px;border-radius:18px 18px 0 0;background:#fff;display:grid;grid-template-columns:1fr 1fr;border:1px solid #eee0d7;border-bottom:0;overflow:hidden}}.tab{{height:58px;font-size:24px;font-weight:900;color:#777}}.tab.active{{background:linear-gradient(135deg,#ff5f59,#ef3034);color:#fff}}.tab img{{width:28px;height:28px;vertical-align:-6px;margin-right:8px}}.leader-card{{border:1px solid #eee0d7;border-radius:0 0 18px 18px;background:linear-gradient(#fff8ef,#fff);overflow:hidden;box-shadow:0 12px 28px rgba(116,55,25,.08)}}.podium{{height:286px;position:relative;display:grid;grid-template-columns:1fr 1fr 1fr;align-items:end;padding:24px 48px 10px;background:radial-gradient(circle at 50% 36%,#fff1dc 0,#fff8f0 38%,#fff 80%)}}.winner{{text-align:center;position:relative}}.winner.first{{transform:translateY(-34px)}}.winner img.avatar{{width:116px;height:116px;border-radius:50%;object-fit:cover;border:4px solid #f1bf57}}.winner:not(.first) img.avatar{{width:98px;height:98px;border-color:#ddd}}.crown-num{{position:absolute;left:50%;top:-28px;transform:translateX(-50%);font-size:18px;color:#9b6a24;background:#f4b546;clip-path:polygon(12% 100%,88% 100%,100% 18%,68% 45%,50% 0,32% 45%,0 18%);width:60px;height:45px;padding-top:12px;font-weight:900}}.winner.second .crown-num{{background:#cfd3d6}}.winner.third .crown-num{{background:#f0a26a}}.winner h3{{font-size:22px;margin:8px 0 4px}}.winner p{{margin:0;font-size:24px}}.winner.first p{{color:#ef4f52}}.rank-row{{display:grid;grid-template-columns:55px 54px 1fr 210px 180px;align-items:center;gap:14px;min-height:70px;padding:0 36px;border-top:1px solid #eee7e3;background:#fff}}.rank-row .num{{font-size:22px;color:#5e5652}}.rank-row img{{width:48px;height:48px;border-radius:50%;object-fit:cover}}.rank-row b{{font-size:22px}}.score{{color:#6f6661;font-size:19px}}.score strong{{color:#1d1512;margin:0 8px}}.cert{{justify-self:end;height:34px;border-radius:10px;display:inline-flex;align-items:center;gap:5px;padding:0 10px;font-style:normal;font-size:17px;font-weight:850}}.cert img{{width:21px;height:21px}}.cert.gold{{background:#fff2df;color:#c97820}}.cert.purple{{background:#f1e9ff;color:#7653c2}}.my-strip{{height:88px;margin:0;background:#fff0ee;display:grid;grid-template-columns:120px 70px 1fr 180px 132px;align-items:center;padding:0 32px;color:#2b1510}}.my-strip .label{{color:#ef4f52;font-size:18px}}.my-strip .label b{{font-size:32px}}.my-strip img{{width:58px;height:58px;border-radius:50%;object-fit:cover}}.my-strip strong{{font-size:22px}}.my-strip .my-score b{{color:#ef4f52;font-size:24px}}.boost{{height:54px;border-radius:999px;color:#fff;background:linear-gradient(135deg,#ff6761,#ef3034);font-weight:900;font-size:22px}}
    .product-card{{margin-top:22px;border:1px solid #eee0d7;border-radius:18px;background:#fff;box-shadow:0 12px 28px rgba(116,55,25,.07);padding:24px}}.product-head{{display:flex;justify-content:space-between;align-items:center;margin-bottom:12px}}.product-head h2{{margin:0;font-size:28px}}.product-head span{{font-size:19px;color:#6c625d;font-weight:400;margin-left:8px}}.product-head button{{color:#665d58;font-size:20px}}.product-row{{display:grid;grid-template-columns:46px 96px 1fr 160px 94px;align-items:center;gap:16px;min-height:106px;border-top:1px solid #eee7e3}}.product-row:first-of-type{{border-top:0}}.product-row img{{width:96px;height:76px;border-radius:8px;object-fit:cover}}.pnum{{width:34px;height:34px;border-radius:50%;display:grid;place-items:center;color:#fff;font-weight:900;font-size:18px}}.pnum.red{{background:#ff4f4c}}.pnum.blue{{background:#9eb5cc}}.pnum.orange{{background:#f07829}}.pnum.gray{{background:#eee;color:#555}}.product-row h3{{margin:0 0 7px;font-size:21px}}.product-row p{{margin:0;color:#6f6661;font-size:18px}}.product-row p b{{color:#ef4f52;margin-left:8px}}.my-rank{{border-left:1px solid #eee0d7;text-align:center;color:#8a817d;font-size:17px}}.my-rank b{{color:#1d1512;font-size:20px}}.product-row button{{height:46px;border:1px solid #ded7d3;border-radius:999px;background:#fff;font-size:21px}}.foot-note{{height:42px;display:flex;align-items:center;justify-content:center;gap:10px;color:#6f6661;font-size:18px;border-top:1px solid #eee7e3}}.foot-note img{{width:24px;height:24px;color:#777}}.toast{{position:fixed;left:50%;bottom:34px;transform:translateX(-50%) translateY(12px);opacity:0;background:rgba(45,25,18,.88);color:#fff;border-radius:999px;padding:10px 16px;transition:.2s;pointer-events:none}}.toast.show{{opacity:1;transform:translateX(-50%) translateY(0)}}
    @media(max-width:680px){{.phone{{padding:24px 16px}}.topbar{{grid-template-columns:42px 1fr 136px}}.topbar h1{{font-size:25px}}.team-select{{font-size:17px;height:42px}}.summary{{grid-template-columns:1fr;min-height:160px;padding:18px}}.summary-art{{width:160px;height:120px;opacity:.9}}.summary-grid{{grid-template-columns:1fr 1px 82px 1px 82px;gap:12px}}.money b{{font-size:44px}}.money label,.small-stat label{{font-size:16px}}.small-stat b{{font-size:22px}}.rank-row{{grid-template-columns:34px 44px 1fr 110px;gap:8px;padding:0 12px}}.rank-row .cert{{display:none}}.podium{{height:230px;padding:18px 8px 0}}.winner img.avatar{{width:82px!important;height:82px!important}}.winner h3{{font-size:17px}}.winner p{{font-size:18px}}.my-strip{{grid-template-columns:76px 48px 1fr 90px 84px;padding:0 12px}}.boost{{font-size:16px}}.product-row{{grid-template-columns:34px 72px 1fr 74px;gap:8px}}.product-row img{{width:72px;height:58px}}.my-rank{{display:none}}.product-row h3{{font-size:17px}}.product-row button{{font-size:16px;height:38px}}}}
  </style>
</head>
<body>
  <main class="phone">
    <header class="topbar"><button class="back" data-link="team.html"><img src="leaderboard-assets/icons/back.svg" alt=""></button><h1>小凤小队榜单</h1><button class="team-select" data-action="team">小凤小队 <img src="leaderboard-assets/icons/down.svg" alt=""></button></header>
    <section class="summary"><img class="summary-art" src="leaderboard-assets/images/hero-trophy.png" alt=""><div><div class="summary-grid"><div class="money"><label>本月总奖金</label><b>¥8,000</b></div><i class="divider"></i><div class="small-stat"><label>我的贡献</label><b>128 分</b></div><i class="divider"></i><div class="small-stat"><label>我的总排名</label><b>12 名</b></div></div><div class="summary-note">榜单结构：10个产品榜 + 1个小队总榜 <img src="leaderboard-assets/icons/info.svg" alt=""></div></div></section>
    <div class="tabs"><button class="tab active" data-tab="team"><img src="leaderboard-assets/icons/crown.svg" alt="">小队总榜</button><button class="tab" data-tab="product">产品榜</button></div>
    <section class="leader-card">
      <div class="podium"><div class="winner second"><span class="crown-num">2</span><img class="avatar" src="leaderboard-assets/images/avatar-huahua.png" alt=""><h3>花花</h3><p>1,560 分</p></div><div class="winner first"><span class="crown-num">1</span><img class="avatar" src="leaderboard-assets/images/avatar-xiaoyudi.png" alt=""><h3>小雨滴</h3><p>1,820 分</p></div><div class="winner third"><span class="crown-num">3</span><img class="avatar" src="leaderboard-assets/images/avatar-xiaomei.png" alt=""><h3>小美</h3><p>1,230 分</p></div></div>
      {row_html}
      <div class="my-strip"><div class="label">我的排名<br><b>第 12 名</b></div><img src="leaderboard-assets/images/avatar-xiaomei.png" alt=""><strong>小美</strong><div class="my-score">我的贡献 <b>128</b> 分</div><button class="boost" data-action="boost">去提升</button></div>
    </section>
    <section class="product-card"><div class="product-head"><h2>产品榜入口 <span>（本月活动产品共10个）</span></h2><button data-action="all">全部产品榜 〉</button></div>{product_html}<div class="foot-note"><img src="leaderboard-assets/icons/info.svg" alt="">产品榜贡献会汇总到小队总榜</div></section>
  </main>
  <div class="toast" id="toast"></div>
  <script>
    const toast=document.getElementById('toast');function showToast(t){{toast.textContent=t;toast.classList.add('show');clearTimeout(window.__t);window.__t=setTimeout(()=>toast.classList.remove('show'),1500)}}
    document.addEventListener('click',e=>{{const link=e.target.closest('[data-link]');if(link){{location.href=link.dataset.link;return}}const tab=e.target.closest('[data-tab]');if(tab){{document.querySelectorAll('.tab').forEach(t=>t.classList.remove('active'));tab.classList.add('active');showToast(tab.dataset.tab==='team'?'已切换小队总榜':'已切换产品榜');return}}const btn=e.target.closest('[data-action]');if(btn)showToast(btn.textContent.trim()||'已点击');}});
  </script>
</body>
</html>'''

(ROOT / "leaderboard.html").write_text(html, encoding="utf-8")
(ASSETS / "asset-manifest.txt").write_text(
    "\n".join(
        ["reference-09-leaderboard.png"]
        + [f"images/{p.name}" for p in sorted(IMG_DIR.glob("*"))]
        + [f"icons/{p.name}" for p in sorted(ICON_DIR.glob("*"))]
    ),
    encoding="utf-8",
)

team_html = ROOT / "team.html"
if team_html.exists():
    text = team_html.read_text(encoding="utf-8")
    marker = "document.addEventListener('click',"
    intercept = "if (e.target.closest('[data-action=\"rank\"]')) { location.href='leaderboard.html'; return; }"
    if marker in text and "leaderboard.html" not in text:
        text = text.replace(
            marker,
            f"document.addEventListener('click', e => {{ {intercept} }});\n    " + marker,
            1,
        )
        team_html.write_text(text, encoding="utf-8")

zip_path = BASE / "outputs/kanzhong-standard-mobile-suite.zip"
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
    for path in ROOT.rglob("*"):
        if path.is_file():
            zf.write(path, path.relative_to(ROOT.parent))

print("leaderboard html:", ROOT / "leaderboard.html")
print("assets:", ASSETS)
print("zip:", zip_path, zip_path.stat().st_size)
