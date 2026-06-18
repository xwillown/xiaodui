from pathlib import Path
import shutil
import zipfile

import clr

clr.AddReference("System.Drawing")
from System.Drawing import Bitmap, Rectangle  # noqa: E402
from System.Drawing.Imaging import ImageFormat  # noqa: E402


BASE = Path(__file__).resolve().parents[1]
REF = BASE / "outputs/kanzhong-complete-original-design-pngs/02-team.png"
ROOT = BASE / "outputs/kanzhong-standard-mobile-suite"
ASSETS = ROOT / "team-assets"
IMG_DIR = ASSETS / "images"
ICON_DIR = ASSETS / "icons"
MINE = BASE / "outputs/kanzhong-redesigned-pages/04-mine-v2/design-source.html"

for folder in (IMG_DIR, ICON_DIR):
    folder.mkdir(parents=True, exist_ok=True)


def crop_png(src: Path, dst: Path, box):
    bmp = Bitmap(str(src))
    rect = Rectangle(*box)
    clone = bmp.Clone(rect, bmp.PixelFormat)
    dst.parent.mkdir(parents=True, exist_ok=True)
    clone.Save(str(dst), ImageFormat.Png)
    clone.Dispose()
    bmp.Dispose()


shutil.copy2(REF, ASSETS / "reference-02-team.png")

crop_png(REF, IMG_DIR / "leader-xiaofeng-large.png", (48, 300, 152, 152))
crop_png(REF, IMG_DIR / "avatar-xiaofeng.png", (65, 153, 72, 72))
crop_png(REF, IMG_DIR / "avatar-najie.png", (176, 153, 72, 72))
crop_png(REF, IMG_DIR / "avatar-hongjie.png", (286, 153, 72, 72))
crop_png(REF, IMG_DIR / "souvenir-cup.png", (486, 832, 333, 235))
crop_png(REF, IMG_DIR / "product-shampoo.png", (47, 1155, 166, 126))
crop_png(REF, IMG_DIR / "product-kettle.png", (47, 1304, 166, 126))
crop_png(REF, IMG_DIR / "product-cream.png", (47, 1453, 166, 126))
crop_png(REF, IMG_DIR / "cert-medal.png", (55, 1615, 105, 105))


icons = {
    "home.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M4 15 16 5l12 10"/><path d="M7 14v14h18V14"/><path d="M13 28v-8h6v8"/></svg>',
    "bell.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><path d="M16 28a3.2 3.2 0 0 0 3-2h-6a3.2 3.2 0 0 0 3 2Z"/><path d="M7.5 23h17c-2.1-2.4-2.8-4.2-2.8-8.5 0-4.4-2.2-7.4-5.7-7.4s-5.7 3-5.7 7.4c0 4.3-.7 6.1-2.8 8.5Z"/></svg>',
    "share.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M20 5h7v7"/><path d="m27 5-12 12"/><path d="M14 8H7a2 2 0 0 0-2 2v15a2 2 0 0 0 2 2h15a2 2 0 0 0 2-2v-7"/></svg>',
    "swap.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M7 10h18"/><path d="m20 5 5 5-5 5"/><path d="M25 22H7"/><path d="m12 17-5 5 5 5"/></svg>',
    "settings.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="16" cy="16" r="4"/><path d="M16 3v4M16 25v4M5 16H3M29 16h-2M7.8 7.8l2.8 2.8M21.4 21.4l2.8 2.8M24.2 7.8l-2.8 2.8M10.6 21.4l-2.8 2.8"/></svg>',
    "plus.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="15" fill="url(#g)"/><path d="M32 17v30M17 32h30" stroke="#fff" stroke-width="8" stroke-linecap="round"/><defs><linearGradient id="g" x1="9" y1="7" x2="56" y2="60"><stop stop-color="#ff6b65"/><stop offset="1" stop-color="#ef4f52"/></linearGradient></defs></svg>',
    "pencil.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="15" fill="url(#g)"/><path d="M19 44h25M22 38l4-13 14-14 9 9-14 14-13 4Z" fill="none" stroke="#fff" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/><defs><linearGradient id="g" x1="10" y1="6" x2="56" y2="58"><stop stop-color="#ffb21d"/><stop offset="1" stop-color="#e8891b"/></linearGradient></defs></svg>',
    "chart.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="15" fill="url(#g)"/><path d="M20 45V31M32 45V18M44 45V26" stroke="#fff" stroke-width="6" stroke-linecap="round"/><defs><linearGradient id="g" x1="9" y1="7" x2="56" y2="60"><stop stop-color="#8070ff"/><stop offset="1" stop-color="#595eea"/></linearGradient></defs></svg>',
    "trophy.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><circle cx="32" cy="32" r="28" fill="#fff6e6"/><path d="M23 17h18v9c0 8-4 14-9 17-5-3-9-9-9-17v-9Z" fill="#f0a33e"/><path d="M23 22h-7c0 8 4 12 9 12M41 22h7c0 8-4 12-9 12" fill="none" stroke="#e78f2f" stroke-width="4" stroke-linecap="round"/><path d="M28 49h8M25 55h14" stroke="#d98025" stroke-width="4" stroke-linecap="round"/></svg>',
    "stat-bonus.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><circle cx="32" cy="32" r="24" fill="#fff3d8"/><path d="M22 17h20v10c0 9-4 15-10 19-6-4-10-10-10-19V17Z" fill="#f3a83b"/><path d="M22 22h-7c0 8 4 12 9 12M42 22h7c0 8-4 12-9 12" fill="none" stroke="#e9902a" stroke-width="4" stroke-linecap="round"/><path d="M28 51h8M25 56h14" stroke="#d47e21" stroke-width="4" stroke-linecap="round"/></svg>',
    "stat-bag.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><circle cx="32" cy="32" r="24" fill="#eef9e7"/><path d="M20 27h24l-2 23H22l-2-23Z" fill="#8bc34a"/><path d="M26 27a6 6 0 0 1 12 0" fill="none" stroke="#8bc34a" stroke-width="5" stroke-linecap="round"/><path d="m28 39 4 4 8-10" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "stat-members.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><circle cx="32" cy="32" r="24" fill="#fff1ef"/><circle cx="32" cy="25" r="8" fill="#ff5b55"/><circle cx="19" cy="29" r="6" fill="#ff8b86"/><circle cx="45" cy="29" r="6" fill="#ff8b86"/><path d="M17 49c2-9 8-14 15-14s13 5 15 14" fill="#ff5b55"/><path d="M7 49c2-7 6-11 12-11M57 49c-2-7-6-11-12-11" fill="none" stroke="#ff8b86" stroke-width="7" stroke-linecap="round"/></svg>',
    "stat-crown.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><circle cx="32" cy="32" r="24" fill="#fff5db"/><path d="m16 43 3-20 10 10 7-14 7 14 10-10 3 20H16Z" fill="#f4b23f"/><path d="M19 48h34" stroke="#d98a24" stroke-width="5" stroke-linecap="round"/></svg>',
    "bag.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><path d="M8 11h16l-1 16H9L8 11Z"/><path d="M12 11a4 4 0 0 1 8 0"/></svg>',
    "mine.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><circle cx="16" cy="10" r="5"/><path d="M6 28c2-6 6-9 10-9s8 3 10 9"/></svg>',
}
for name, text in icons.items():
    (ICON_DIR / name).write_text(text, encoding="utf-8")


products = [
    ("product-shampoo.png", "氨基酸柔顺洗发水套装", "¥1,000", "236人参与", "征集中", "green"),
    ("product-kettle.png", "养生壶 1.5L", "¥800", "189人参与", "价格投票中", "orange"),
    ("product-cream.png", "保湿修护面霜", "¥600", "132人参与", "直播预告  6月28日 20:00", "red"),
]
product_html = "\n".join(
    f"""        <article class="product-row">
          <img class="product-img" src="team-assets/images/{img}" alt="">
          <div class="product-info">
            <div class="product-title">{title}</div>
            <div class="pool">产品榜奖金池 <b>{pool}</b></div>
            <div class="participants"><span class="tiny-face"></span><span class="tiny-face two"></span><span class="tiny-face three"></span>{people}</div>
          </div>
          <div class="product-actions"><span class="tag {kind}">{tag}</span><a class="join-link" href="product.html">参与</a><button class="ghost" data-action="rank">看榜</button></div>
        </article>"""
    for img, title, pool, people, tag, kind in products
)

html = f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>小凤小队</title>
  <style>
    * {{ box-sizing: border-box; }}
    body {{ margin:0; font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",Arial,sans-serif; color:#25130f; background:#fdf6f1; }}
    button {{ border:0; font:inherit; cursor:pointer; }}
    .phone {{ width:min(100%, 851px); margin:0 auto; min-height:100vh; padding:clamp(20px,3.4vw,31px) clamp(28px,3.6vw,42px) 96px; background:linear-gradient(115deg,#fffaf7 0%,#fff 48%,#fff2e9 100%); }}
    .topbar {{ display:flex; align-items:center; gap:clamp(16px,2.5vw,28px); }}
    .icon-btn {{ width:clamp(34px,6vw,46px); height:clamp(34px,6vw,46px); display:grid; place-items:center; color:#1e1512; background:transparent; position:relative; }}
    .icon-btn img {{ width:100%; height:100%; object-fit:contain; }}
    .team-select {{ height:60px; padding:0 24px; border:1.5px solid #ff8a84; border-radius:999px; color:#df332e; background:#fff8f7; font-size:clamp(21px,4vw,31px); font-weight:850; display:inline-flex; align-items:center; gap:14px; white-space:nowrap; flex:0 0 auto; box-shadow:0 8px 22px rgba(239,79,82,.08); }}
    .team-select::after {{ content:""; width:12px; height:12px; border-right:2.5px solid currentColor; border-bottom:2.5px solid currentColor; transform:rotate(45deg) translateY(-4px); }}
    .switch-label {{ display:flex; align-items:center; gap:12px; color:#3d302b; font-size:clamp(19px,3.4vw,25px); white-space:nowrap; margin-right:auto; background:transparent; }}
    .switch-label img {{ width:30px; height:30px; }}
    .notify {{ border-radius:50%; background:rgba(255,255,255,.65); box-shadow:inset 0 0 0 1px #efddd4; }}
    .notify img {{ width:28px; height:28px; }}
    .badge {{ position:absolute; right:-2px; top:-5px; min-width:24px; height:24px; padding:0 6px; border-radius:99px; background:#ff5a5f; color:#fff; font-weight:900; font-size:15px; display:grid; place-items:center; border:2px solid #fff8f4; }}
    .joined-panel {{ margin-top:16px; width:min(540px,70%); min-height:170px; border:1px solid #f0d9c9; border-radius:14px; background:rgba(255,255,255,.82); box-shadow:0 10px 28px rgba(116,55,25,.08); padding:22px 30px; position:relative; }}
    .joined-head {{ display:flex; justify-content:space-between; align-items:center; color:#655853; font-size:20px; }}
    .manage {{ color:#8d837f; display:inline-flex; align-items:center; gap:6px; }}
    .mini-list {{ display:flex; gap:28px; margin-top:24px; align-items:center; }}
    .mini {{ text-align:center; color:#4e423e; font-size:17px; position:relative; }}
    .mini img {{ width:66px; height:66px; object-fit:cover; border-radius:50%; display:block; margin-bottom:8px; }}
    .mini.active::after {{ content:""; position:absolute; right:2px; top:0; width:20px; height:20px; border-radius:50%; background:#ff5d5f; box-shadow:0 0 0 3px #fff; }}
    .switch-btn {{ position:absolute; right:26px; bottom:44px; width:132px; height:52px; border-radius:999px; color:#fff; font-size:23px; font-weight:900; background:linear-gradient(135deg,#ff7770,#ef4f52); box-shadow:0 12px 24px rgba(239,79,82,.17); }}
    .team-hero {{ margin-top:20px; border:1px solid #efd8c9; border-radius:18px; background:rgba(255,255,255,.9); box-shadow:0 12px 32px rgba(116,55,25,.08); padding:26px 22px 22px; position:relative; overflow:hidden; }}
    .hero-main {{ display:grid; grid-template-columns:170px minmax(0,1fr) auto; gap:28px; align-items:center; }}
    .leader {{ width:160px; height:160px; border-radius:50%; object-fit:cover; border:7px solid #fff; box-shadow:0 0 0 1px #f0d2c0; }}
    .hero-title h1 {{ margin:0; font-size:clamp(35px,6vw,48px); line-height:1.1; font-weight:950; }}
    .captain {{ margin-left:14px; display:inline-flex; align-items:center; gap:6px; color:#fff; background:linear-gradient(135deg,#e7a044,#d78723); border-radius:8px; padding:5px 10px; font-size:20px; vertical-align:middle; }}
    .hero-title p {{ margin:18px 0 0; color:#6b625f; font-size:clamp(18px,3.2vw,24px); }}
    .settings {{ align-self:start; height:42px; padding:0 16px; border:1px solid #eadace; border-radius:999px; background:#fffaf7; color:#4e423e; font-size:17px; display:flex; align-items:center; gap:8px; }}
    .settings img {{ width:22px; height:22px; }}
    .heart-line {{ color:#ff9b94; font-size:44px; margin-left:70%; transform:rotate(-14deg); opacity:.75; }}
    .stats {{ margin-top:22px; display:grid; grid-template-columns:repeat(4,1fr); border-top:1px solid #f0ddd2; }}
    .stat {{ min-height:126px; display:grid; place-items:center; text-align:center; border:0; border-right:1px solid #eadbd2; background:transparent; }}
    .stat:last-child {{ border-right:0; }}
    .stat .ico {{ width:48px; height:48px; margin-bottom:8px; display:block; object-fit:contain; }}
    .stat label {{ color:#5f5652; font-size:19px; }}
    .stat b {{ display:block; margin-top:8px; color:#211512; font-size:34px; line-height:1; }}
    .stat:first-child b {{ color:#ff4f4d; }}
    .hero-foot {{ display:flex; justify-content:space-between; margin-top:12px; color:#776f6b; font-size:18px; }}
    .hero-foot button {{ background:transparent; color:#776f6b; }}
    .actions {{ display:grid; grid-template-columns:repeat(3,1fr); gap:20px; margin-top:26px; }}
    .action-card {{ height:104px; border:1px solid #f0ded2; border-radius:14px; background:rgba(255,255,255,.9); display:grid; grid-template-columns:70px 1fr; align-items:center; gap:12px; padding:15px 18px; box-shadow:0 8px 20px rgba(116,55,25,.045); }}
    .action-card img {{ width:64px; height:64px; }}
    .action-card h3 {{ margin:0 0 6px; font-size:26px; line-height:1; }}
    .action-card p {{ margin:0; color:#877d78; font-size:16px; }}
    .promo {{ margin-top:20px; min-height:254px; border-radius:14px; overflow:hidden; border:1px solid #efd7c6; background:#fff0e3; position:relative; box-shadow:0 10px 24px rgba(116,55,25,.06); }}
    .promo img {{ position:absolute; right:0; top:0; width:47%; height:100%; object-fit:cover; }}
    .promo::before {{ content:""; position:absolute; inset:0; background:linear-gradient(90deg,#fff1e2 0%,#fff0e1 48%,rgba(255,240,225,.3) 72%); z-index:1; }}
    .promo-copy {{ position:relative; z-index:2; padding:28px 32px; width:64%; }}
    .promo-kicker {{ color:#9b4024; font-size:22px; font-weight:850; }}
    .promo h2 {{ margin:22px 0 14px; color:#7b2519; font-size:38px; line-height:1.12; }}
    .limit {{ font-size:18px; border:1px solid #bf8250; border-radius:7px; padding:3px 8px; white-space:nowrap; vertical-align:middle; }}
    .promo p {{ margin:0 0 22px; color:#833626; font-size:24px; }}
    .claim {{ height:42px; padding:0 22px; border:1px solid #c58a55; border-radius:999px; color:#9c5125; background:#fff8ef; font-size:18px; font-weight:800; }}
    .products {{ margin-top:20px; border:1px solid #eee0d8; border-radius:14px; background:rgba(255,255,255,.96); overflow:hidden; }}
    .section-title {{ height:64px; padding:0 20px; display:flex; align-items:center; justify-content:space-between; border-bottom:1px solid #ede0d7; }}
    .section-title h2 {{ margin:0; font-size:27px; }}
    .section-title span {{ color:#7c736e; font-size:17px; }}
    .product-row {{ min-height:148px; display:grid; grid-template-columns:166px minmax(0,1fr) 216px; gap:20px; align-items:center; padding:18px; border-bottom:1px solid #eee4dd; }}
    .product-row:last-child {{ border-bottom:0; }}
    .product-img {{ width:166px; height:126px; border-radius:8px; object-fit:cover; }}
    .product-title {{ font-size:25px; font-weight:850; line-height:1.2; margin-bottom:15px; }}
    .pool {{ color:#55433c; font-size:17px; }}
    .pool b {{ color:#ff4f4d; font-size:24px; margin-left:10px; }}
    .participants {{ margin-top:9px; color:#7d746f; font-size:16px; display:flex; align-items:center; gap:0; }}
    .tiny-face {{ width:24px; height:24px; border-radius:50%; background:url('team-assets/images/avatar-xiaofeng.png') center/cover; border:2px solid #fff; margin-right:-7px; }}
    .tiny-face.two {{ background-image:url('team-assets/images/avatar-najie.png'); }}
    .tiny-face.three {{ background-image:url('team-assets/images/avatar-hongjie.png'); margin-right:10px; }}
    .product-actions {{ display:grid; grid-template-columns:1fr 1fr; gap:12px; justify-items:end; align-items:center; }}
    .tag {{ grid-column:1/3; justify-self:end; padding:7px 14px; border-radius:9px; font-size:17px; }}
    .tag.green {{ background:#e6f8e9; color:#26a64a; }}
    .tag.orange {{ background:#fff0d9; color:#e8831b; }}
    .tag.red {{ background:#ffe8e8; color:#ef4f52; }}
    .product-actions button, .product-actions .join-link {{ width:100px; height:54px; border-radius:10px; background:#ef4f52; color:#fff; font-size:22px; font-weight:850; display:grid; place-items:center; text-decoration:none; }}
    .product-actions .ghost {{ background:#fff; color:#231714; border:1px solid #ddd4ce; }}
    .cert {{ margin-top:20px; min-height:116px; border:1px solid #efd9c9; border-radius:14px; background:linear-gradient(90deg,#fff8ef,#fff); display:grid; grid-template-columns:110px minmax(0,1fr) 180px 132px; align-items:center; padding:16px 22px; gap:16px; }}
    .cert img {{ width:86px; height:86px; object-fit:contain; }}
    .cert h3 {{ margin:0 0 8px; font-size:26px; }}
    .cert p {{ margin:0; color:#6c615d; font-size:17px; }}
    .progress b {{ font-size:36px; color:#7a2b1c; }}
    .bar {{ width:122px; height:8px; background:#ece8e5; border-radius:999px; overflow:hidden; }}
    .bar span {{ display:block; height:100%; width:33%; background:#ef4f52; }}
    .finish {{ height:54px; border-radius:999px; background:#ef4f52; color:#fff; font-size:22px; font-weight:900; }}
    .bottom {{ position:fixed; left:50%; bottom:0; transform:translateX(-50%); width:100%; max-width:851px; height:82px; border-top:1px solid #e8d9d0; background:rgba(255,255,255,.95); display:grid; grid-template-columns:repeat(4,1fr); z-index:20; }}
    .nav {{ display:grid; place-items:center; align-content:center; gap:4px; text-decoration:none; color:#544842; font-size:14px; }}
    .nav img {{ width:28px; height:28px; }}
    .nav.active {{ color:#ef4f52; font-weight:900; }}
    .toast {{ position:fixed; left:50%; bottom:96px; transform:translateX(-50%) translateY(10px); opacity:0; transition:.2s; background:rgba(45,25,18,.88); color:#fff; padding:10px 16px; border-radius:999px; z-index:30; }}
    .toast.show {{ opacity:1; transform:translateX(-50%) translateY(0); }}
    @media (max-width:640px) {{
      .phone {{ padding-left:16px; padding-right:16px; }}
      .topbar {{ gap:10px; }}
      .team-select {{ height:48px; padding:0 14px; font-size:20px; }}
      .switch-label {{ font-size:17px; }}
      .joined-panel {{ width:100%; padding:18px; }}
      .switch-btn {{ right:18px; bottom:36px; }}
      .hero-main {{ grid-template-columns:112px 1fr; gap:16px; }}
      .leader {{ width:108px; height:108px; }}
      .settings {{ grid-column:2; justify-self:end; margin-top:-42px; }}
      .stats {{ grid-template-columns:repeat(4,1fr); }}
      .stat {{ min-height:100px; }}
      .stat label {{ font-size:14px; }}
      .stat b {{ font-size:24px; }}
      .actions {{ gap:10px; }}
      .action-card {{ height:80px; grid-template-columns:48px 1fr; padding:10px; }}
      .action-card img {{ width:46px; height:46px; }}
      .action-card h3 {{ font-size:18px; }}
      .action-card p {{ font-size:12px; }}
      .promo {{ min-height:196px; }}
      .promo-copy {{ width:68%; padding:20px; }}
      .promo h2 {{ font-size:25px; }}
      .promo p {{ font-size:16px; }}
      .product-row {{ grid-template-columns:112px 1fr; gap:12px; padding:14px; }}
      .product-img {{ width:112px; height:88px; }}
      .product-actions {{ grid-column:2; grid-template-columns:88px 88px; justify-content:end; }}
      .product-actions button {{ width:88px; height:42px; font-size:17px; }}
      .tag {{ font-size:13px; }}
      .cert {{ grid-template-columns:70px 1fr 82px; gap:8px; }}
      .cert img {{ width:62px; height:62px; }}
      .finish {{ grid-column:3; height:42px; font-size:16px; }}
    }}
  </style>
</head>
<body>
  <main class="phone">
    <header class="topbar">
      <a class="icon-btn" href="index.html" aria-label="首页"><img src="team-assets/icons/home.svg" alt=""></a>
      <button class="team-select" data-action="switch">小凤小队</button>
      <button class="switch-label" data-action="switch"><img src="team-assets/icons/swap.svg" alt="">切换小队</button>
      <button class="icon-btn notify" data-action="notify"><img src="team-assets/icons/bell.svg" alt=""><span class="badge">3</span></button>
      <button class="icon-btn" data-action="share"><img src="team-assets/icons/share.svg" alt=""></button>
    </header>

    <section class="joined-panel">
      <div class="joined-head"><span>已加入 <b>3</b> 个小队</span><button class="manage" data-action="manage">管理我的小队 〉</button></div>
      <div class="mini-list"><div class="mini active"><img src="team-assets/images/avatar-xiaofeng.png" alt="">小凤</div><div class="mini"><img src="team-assets/images/avatar-najie.png" alt="">娜姐</div><div class="mini"><img src="team-assets/images/avatar-hongjie.png" alt="">红姐</div></div>
      <button class="switch-btn" data-action="switch">切换</button>
    </section>

    <section class="team-hero">
      <div class="hero-main">
        <img class="leader" src="team-assets/images/leader-xiaofeng-large.png" alt="">
        <div class="hero-title"><h1>小凤小队 <span class="captain">♛ 队长</span></h1><p>一起推荐好物，认真反馈拿认可</p></div>
        <button class="settings" data-action="settings"><img src="team-assets/icons/settings.svg" alt="">小队设置 〉</button>
      </div>
      <div class="heart-line">♡</div>
      <div class="stats">
        <button class="stat" data-action="bonus"><img class="ico" src="team-assets/icons/stat-bonus.svg" alt=""><label>本月总奖金</label><b>¥8,000</b></button>
        <button class="stat" data-action="products"><img class="ico" src="team-assets/icons/stat-bag.svg" alt=""><label>活动产品</label><b>8/10</b></button>
        <button class="stat" data-action="members"><img class="ico" src="team-assets/icons/stat-members.svg" alt=""><label>队员</label><b>128</b></button>
        <button class="stat" data-action="rank"><img class="ico" src="team-assets/icons/stat-crown.svg" alt=""><label>我的排名</label><b>12</b></button>
      </div>
      <div class="hero-foot"><span>10个产品榜 + 1个小队总榜 ⓘ</span><button data-action="rules">规则说明 〉</button></div>
    </section>

    <section class="actions">
      <button class="action-card" data-action="recommend"><img src="team-assets/icons/plus.svg" alt=""><div><h3>推荐产品</h3><p>分享正在用的好物</p></div></button>
      <button class="action-card" data-action="feedback"><img src="team-assets/icons/pencil.svg" alt=""><div><h3>写真反馈</h3><p>真实体验很重要</p></div></button>
      <button class="action-card" data-action="rank"><img src="team-assets/icons/chart.svg" alt=""><div><h3>看总榜</h3><p>看看大家的贡献</p></div></button>
    </section>

    <section class="promo">
      <img src="team-assets/images/souvenir-cup.png" alt="">
      <div class="promo-copy"><div class="promo-kicker">🎁 本月小队纪念品</div><h2>小凤暖心纪念杯 <span class="limit">限量30份</span></h2><p>真实反馈 + 产品实拍 可申请领取</p><button class="claim" data-action="claim">查看领取条件 〉</button></div>
    </section>

    <section class="products">
      <div class="section-title"><h2>本月活动产品 <span>(8/10)</span></h2><button data-action="all-products">全部产品 〉</button></div>
{product_html}
    </section>

    <section class="cert">
      <img src="team-assets/images/cert-medal.png" alt="">
      <div><h3>真实体验官证书 ⓘ</h3><p>再完成 <b style="color:#ef4f52">2</b> 条真实反馈即可申请证书</p></div>
      <div class="progress"><b>1/3</b><div class="bar"><span></span></div></div>
      <button class="finish" data-action="finish">去完成</button>
    </section>
  </main>
  <nav class="bottom">
    <a class="nav" href="index.html"><img src="team-assets/icons/home.svg" alt="">首页</a>
    <a class="nav active" href="team.html"><img src="team-assets/icons/swap.svg" alt="">小队</a>
    <a class="nav" href="product.html"><img src="team-assets/icons/bag.svg" alt="">产品</a>
    <a class="nav" href="{MINE.as_posix()}"><img src="team-assets/icons/mine.svg" alt="">我的</a>
  </nav>
  <div class="toast" id="toast"></div>
  <script>
    const toast = document.getElementById('toast');
    function showToast(text) {{ toast.textContent = text; toast.classList.add('show'); clearTimeout(window.__t); window.__t = setTimeout(() => toast.classList.remove('show'), 1500); }}
    document.addEventListener('click', (e) => {{
      const btn = e.target.closest('[data-action]');
      if (!btn) return;
      const map = {{
        switch:'已打开切换小队', notify:'你有 3 条新消息', share:'已复制分享链接', manage:'进入小队管理',
        settings:'打开小队设置', bonus:'查看奖金池', products:'查看活动产品', members:'查看队员列表', rank:'查看排行榜',
        rules:'查看规则说明', recommend:'去推荐产品', feedback:'去写真反馈', claim:'查看领取条件',
        'join-product':'已参与该产品', 'all-products':'查看全部产品', finish:'去完成证书任务', 'product-tab':'产品页待链接'
      }};
      showToast(map[btn.dataset.action] || '已点击');
    }});
  </script>
</body>
</html>
"""

(ROOT / "team.html").write_text(html, encoding="utf-8")
(ASSETS / "asset-manifest.txt").write_text(
    "\n".join(
        ["reference-02-team.png"]
        + [f"images/{p.name}" for p in sorted(IMG_DIR.glob("*"))]
        + [f"icons/{p.name}" for p in sorted(ICON_DIR.glob("*"))]
    ),
    encoding="utf-8",
)

zip_path = BASE / "outputs/kanzhong-standard-mobile-suite.zip"
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
    for path in ROOT.rglob("*"):
        if path.is_file():
            zf.write(path, path.relative_to(ROOT.parent))

print("team html:", ROOT / "team.html")
print("assets:", ASSETS)
print("zip:", zip_path, zip_path.stat().st_size)
