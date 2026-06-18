from pathlib import Path
import shutil
import zipfile

import clr

clr.AddReference("System.Drawing")
from System.Drawing import Bitmap, Rectangle  # noqa: E402
from System.Drawing.Imaging import ImageFormat  # noqa: E402


BASE = Path(__file__).resolve().parents[1]
REF = BASE / "outputs/kanzhong-complete-original-design-pngs/16-product-leaderboard.png"
ROOT = BASE / "outputs/kanzhong-standard-mobile-suite"
ASSETS = ROOT / "product-leaderboard-assets"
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

shutil.copy2(REF, ASSETS / "reference-16-product-leaderboard.png")

crop_png(REF, IMG_DIR / "team-avatar.png", (760, 28, 70, 70))
crop_png(REF, IMG_DIR / "product-shampoo.png", (53, 126, 206, 246))
crop_png(REF, IMG_DIR / "bonus-prize.png", (663, 244, 150, 101))
crop_png(REF, IMG_DIR / "avatar-top2.png", (164, 665, 108, 108))
crop_png(REF, IMG_DIR / "avatar-top1.png", (411, 643, 116, 116))
crop_png(REF, IMG_DIR / "avatar-top3.png", (656, 672, 108, 108))
crop_png(REF, IMG_DIR / "avatar-small-1.png", (135, 922, 54, 54))
crop_png(REF, IMG_DIR / "avatar-small-2.png", (135, 997, 54, 54))
crop_png(REF, IMG_DIR / "avatar-small-3.png", (135, 1072, 54, 54))
crop_png(REF, IMG_DIR / "avatar-small-4.png", (135, 1148, 54, 54))
crop_png(REF, IMG_DIR / "avatar-small-5.png", (135, 1225, 54, 54))
crop_png(REF, IMG_DIR / "avatar-small-6.png", (135, 1302, 54, 54))
crop_png(REF, IMG_DIR / "avatar-small-7.png", (135, 1377, 54, 54))
crop_png(REF, IMG_DIR / "avatar-me.png", (219, 1596, 70, 70))

icons = {
    "back.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40" fill="none" stroke="#2b100d" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><path d="M25 8 13 20l12 12"/></svg>',
    "chevron.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="m12 7 9 9-9 9"/></svg>',
    "users.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42" fill="none" stroke="#a87962" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="16" cy="15" r="5"/><path d="M7 33c1.5-7 5-10 9-10s7.5 3 9 10"/><circle cx="29" cy="17" r="4"/><path d="M27 25c4 .7 7 3 8 8"/></svg>',
    "info.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 36 36" fill="none" stroke="#8e8b88" stroke-width="2.3" stroke-linecap="round"><circle cx="18" cy="18" r="13"/><path d="M18 16v9M18 11h.1"/></svg>',
    "shield.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 38 38"><path d="M19 4 32 9v11c0 9-6 14-13 18C12 34 6 29 6 20V9l13-5Z" fill="#e6a13f"/><path d="m13 19 4 4 8-10" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "camera.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 38 38"><circle cx="19" cy="19" r="17" fill="#f69a43"/><rect x="10" y="15" width="18" height="14" rx="3" fill="#fff"/><path d="M14 15h10l-2-4h-6l-2 4Z" fill="#fff"/><circle cx="19" cy="22" r="4" fill="none" stroke="#f69a43" stroke-width="2"/></svg>',
    "medal.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 38 38"><path d="M19 3 33 8v12c0 9-7 14-14 17C12 34 5 29 5 20V8l14-5Z" fill="#ead1ff"/><path d="m14 20 4 4 8-10" fill="none" stroke="#8d63ef" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "bulb.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42" fill="none" stroke="#f0a23a" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M14 24c-3-3-4-6-4-10 0-6 5-10 11-10s11 4 11 10c0 4-2 7-5 10-2 2-2 4-2 6h-8c0-2 0-4-3-6Z"/><path d="M17 35h8M18 40h6"/></svg>',
}
for name, text in icons.items():
    (ICON_DIR / name).write_text(text, encoding="utf-8")

rows = [
    ("4", "avatar-small-1.png", "阳光", "56分", "真实体验官", "gold", "shield.svg"),
    ("5", "avatar-small-2.png", "暖暖", "52分", "真实体验官", "gold", "shield.svg"),
    ("6", "avatar-small-3.png", "玲玲", "48分", "认证真实体验官", "purple", "medal.svg"),
    ("7", "avatar-small-4.png", "小芳", "42分", "已上传实拍", "orange", "camera.svg"),
    ("8", "avatar-small-5.png", "婷婷", "38分", "已上传实拍", "orange", "camera.svg"),
    ("9", "avatar-small-6.png", "果果", "34分", "真实体验官", "gold", "shield.svg"),
    ("10", "avatar-small-7.png", "琪琪", "32分", "已上传实拍", "orange", "camera.svg"),
    ("…", "", "", "", "", "", ""),
    ("20", "avatar-small-4.png", "小贝贝", "18分", "已上传实拍", "orange", "camera.svg"),
]

row_html = "\n".join(
    '<div class="ellipsis">•••</div>'
    if rank == "…"
    else f"""      <div class="rank-row">
        <b class="rank-num">{rank}</b>
        <img class="row-avatar" src="product-leaderboard-assets/images/{avatar}" alt="">
        <span class="row-name">{name}</span>
        <strong>{score}</strong>
        <span class="badge {klass}"><img src="product-leaderboard-assets/icons/{icon}" alt="">{badge}</span>
      </div>"""
    for rank, avatar, name, score, badge, klass, icon in rows
)

html = f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>洗发水产品榜 - 看中小队</title>
  <style>
    :root {{
      --red:#ff4c49;
      --brown:#32130f;
      --muted:#857873;
      --line:#f0ddd2;
      --bg:#fffaf6;
    }}
    * {{ box-sizing:border-box; }}
    body {{
      margin:0;
      min-height:100vh;
      font-family:-apple-system,BlinkMacSystemFont,"PingFang SC","Microsoft YaHei",Arial,sans-serif;
      color:var(--brown);
      background:linear-gradient(180deg,#fffaf6 0%,#fffefd 52%,#fff8f3 100%);
      overflow-x:hidden;
    }}
    button {{ border:0; background:none; font:inherit; color:inherit; cursor:pointer; }}
    .phone {{
      width:100%;
      max-width:852px;
      margin:0 auto;
      padding:31px clamp(28px,4vw,32px) 36px;
      overflow:hidden;
    }}
    .topbar {{
      min-height:62px;
      display:grid;
      grid-template-columns:58px 1fr auto;
      align-items:center;
      gap:14px;
    }}
    .back {{ width:48px; height:48px; display:grid; place-items:center; }}
    .back img {{ width:38px; height:38px; }}
    .title {{ margin:0; text-align:center; font-size:34px; font-weight:900; letter-spacing:0; }}
    .team-pill {{
      height:58px;
      min-width:195px;
      padding:4px 4px 4px 22px;
      border-radius:999px;
      background:#fff0e5;
      color:#d84d35;
      display:flex;
      align-items:center;
      gap:8px;
      font-size:23px;
      font-weight:800;
      white-space:nowrap;
    }}
    .team-pill img.avatar {{ width:50px; height:50px; border-radius:50%; object-fit:cover; border:2px solid #ffd2bd; }}
    .team-pill img.chev {{ width:20px; height:20px; }}
    .product-card {{
      margin-top:28px;
      border:1px solid #f0ded4;
      border-radius:20px;
      background:linear-gradient(112deg,#fff 0%,#fffdfb 52%,#fff5ec 100%);
      box-shadow:0 12px 34px rgba(88,49,28,.06);
      overflow:hidden;
    }}
    .product-top {{
      min-height:286px;
      display:grid;
      grid-template-columns:206px minmax(0,1fr) 220px;
      gap:18px;
      padding:23px;
      align-items:center;
    }}
    .product-img {{ width:206px; height:246px; border-radius:10px; object-fit:cover; }}
    .product-info h2 {{ margin:24px 0 18px; font-size:25px; font-weight:900; line-height:1.28; white-space:nowrap; }}
    .status {{
      display:inline-flex;
      align-items:center;
      height:48px;
      padding:0 22px;
      border-radius:18px;
      background:#dff5df;
      border:1px solid #b8e2bb;
      color:#148a30;
      font-size:22px;
      font-weight:800;
    }}
    .sub {{ margin:0 0 46px; color:#6f625e; font-size:21px; white-space:nowrap; }}
    .participants {{ display:flex; align-items:center; gap:10px; color:#6a5044; font-size:21px; white-space:nowrap; }}
    .faces {{ display:flex; }}
    .faces span {{
      width:38px; height:38px; border-radius:50%; border:2px solid #fff;
      background:url("product-leaderboard-assets/images/team-avatar.png") center/cover;
      margin-left:-8px;
    }}
    .faces span:first-child {{ margin-left:0; }}
    .participants img {{ width:30px; height:30px; }}
    .bonus {{
      align-self:start;
      margin-top:15px;
      min-height:178px;
      border-radius:18px;
      border:1px solid #f4dcc0;
      background:linear-gradient(135deg,#fffdf7,#fff2df);
      padding:24px 20px 0;
      position:relative;
      overflow:hidden;
    }}
    .bonus p {{ position:relative; z-index:1; margin:0 0 10px; font-size:22px; color:#a45a1e; font-weight:700; }}
    .bonus strong {{ position:relative; z-index:1; font-size:50px; color:var(--red); line-height:1; }}
    .bonus img {{ position:absolute; right:8px; bottom:0; width:112px; height:auto; z-index:0; }}
    .my-stat {{
      border-top:1px solid #f0e0d6;
      display:grid;
      grid-template-columns:1fr 1fr;
      min-height:118px;
      background:rgba(255,255,255,.72);
    }}
    .my-stat div {{ display:flex; flex-direction:column; align-items:center; justify-content:center; gap:10px; font-size:22px; }}
    .my-stat div + div {{ border-left:1px solid #f1e5de; }}
    .my-stat b {{ font-size:34px; color:var(--red); }}
    .board {{
      margin-top:22px;
      border-radius:20px;
      background:#fff;
      border:1px solid #f3e7df;
      box-shadow:0 12px 34px rgba(77,49,32,.055);
      padding:24px 26px 0;
      overflow:hidden;
    }}
    .board-head {{ display:flex; align-items:center; justify-content:space-between; gap:12px; }}
    .board-head h2 {{ margin:0; font-size:28px; font-weight:900; }}
    .board-head span {{ color:#98908d; font-size:19px; display:flex; align-items:center; gap:4px; white-space:nowrap; }}
    .board-head img {{ width:24px; height:24px; }}
    .podium {{
      height:344px;
      display:grid;
      grid-template-columns:minmax(0,1fr) minmax(0,1.12fr) minmax(0,1fr);
      align-items:end;
      gap:18px;
      padding:26px 20px 0;
    }}
    .winner {{ position:relative; text-align:center; display:flex; flex-direction:column; align-items:center; }}
    .crown {{ font-size:48px; line-height:1; color:#f6b041; font-weight:900; margin-bottom:-8px; text-shadow:0 2px 0 #fff; }}
    .winner img {{ width:116px; height:116px; border-radius:50%; object-fit:cover; border:5px solid rgba(255,255,255,.95); box-shadow:0 6px 18px rgba(91,50,24,.13); z-index:1; }}
    .base {{
      width:100%;
      min-height:126px;
      margin-top:-25px;
      padding-top:44px;
      border-radius:62px 62px 16px 16px;
      background:linear-gradient(180deg,#fff6de,#ffd66c);
      box-shadow:inset 0 10px 20px rgba(255,255,255,.7);
    }}
    .winner.second .base {{ min-height:116px; background:linear-gradient(180deg,#fbfbfb,#dfe3e7); }}
    .winner.third .base {{ min-height:110px; background:linear-gradient(180deg,#fff0e9,#ffbda4); }}
    .base b {{ display:block; font-size:27px; }}
    .base span {{ display:block; margin-top:8px; font-size:24px; }}
    .rank-list {{ padding:0 12px 10px; }}
    .rank-row {{
      height:76px;
      display:grid;
      grid-template-columns:54px 60px minmax(0,1fr) 100px 168px;
      align-items:center;
      gap:14px;
      border-top:1px solid #f0ebe8;
      font-size:24px;
    }}
    .rank-num {{ text-align:center; font-size:26px; font-weight:700; }}
    .row-avatar {{ width:54px; height:54px; border-radius:50%; object-fit:cover; }}
    .row-name {{ font-weight:600; }}
    .rank-row strong {{ font-size:25px; }}
    .badge {{
      height:40px;
      border-radius:999px;
      display:inline-flex;
      align-items:center;
      justify-content:center;
      gap:6px;
      padding:0 12px;
      font-size:19px;
      font-weight:800;
      white-space:nowrap;
    }}
    .badge img {{ width:24px; height:24px; }}
    .badge.gold {{ color:#cf7d19; background:#fff5df; }}
    .badge.orange {{ color:#cb6e20; background:#fff1e8; }}
    .badge.purple {{ color:#7d56e8; background:#f2ebff; }}
    .ellipsis {{ height:78px; display:grid; place-items:center; color:#aaa; font-size:30px; letter-spacing:8px; border-top:1px solid #f1ebe8; }}
    .mine-row {{
      min-height:120px;
      margin:16px -26px 0;
      padding:18px 28px;
      background:linear-gradient(90deg,#fff1eb,#ffe4e0);
      display:grid;
      grid-template-columns:132px 74px minmax(0,1fr) 170px 146px;
      align-items:center;
      gap:18px;
      border-radius:20px;
    }}
    .mine-rank span,.mine-score span {{ display:block; font-size:22px; }}
    .mine-rank b {{ color:var(--red); font-size:34px; }}
    .mine-score b {{ font-size:32px; }}
    .mine-score em {{ color:var(--red); font-style:normal; }}
    .mine-row img {{ width:70px; height:70px; border-radius:50%; object-fit:cover; }}
    .mine-name {{ font-size:26px; font-weight:800; }}
    .improve {{
      height:66px;
      border-radius:999px;
      color:#fff;
      background:linear-gradient(135deg,#ff5f5c,#f53232);
      font-size:26px;
      font-weight:900;
      box-shadow:0 14px 24px rgba(255,73,70,.18);
    }}
    .tip {{
      margin-top:28px;
      min-height:86px;
      border-radius:18px;
      background:linear-gradient(90deg,#fffdf8,#fff8ed);
      display:flex;
      align-items:center;
      gap:14px;
      padding:18px 34px;
      color:#7e4b31;
      font-size:24px;
      box-shadow:0 10px 26px rgba(80,47,25,.04);
    }}
    .tip img {{ width:42px; height:42px; }}
    .tip button {{ margin-left:auto; color:#e07a1e; font-size:23px; font-weight:800; white-space:nowrap; display:flex; align-items:center; gap:4px; }}
    .toast {{
      position:fixed;
      left:50%;
      bottom:32px;
      transform:translateX(-50%) translateY(20px);
      opacity:0;
      pointer-events:none;
      transition:.25s ease;
      background:rgba(48,21,17,.9);
      color:#fff;
      padding:12px 22px;
      border-radius:999px;
      font-size:17px;
      z-index:20;
      white-space:nowrap;
    }}
    .toast.show {{ opacity:1; transform:translateX(-50%) translateY(0); }}
    @media (max-width:820px) {{
      .phone {{ padding-left:18px; padding-right:18px; }}
      .topbar {{ grid-template-columns:42px 1fr 80px; gap:4px; }}
      .title {{ font-size:27px; }}
      .team-pill {{ min-width:0; width:80px; height:42px; padding:0 6px; overflow:hidden; font-size:15px; }}
      .team-pill img.avatar {{ display:none; }}
      .product-top {{ grid-template-columns:112px 1fr; gap:12px; padding:16px; }}
      .product-img {{ width:112px; height:134px; }}
      .product-info h2 {{ margin:10px 0 8px; font-size:18px; }}
      .status {{ height:34px; padding:0 12px; font-size:16px; border-radius:12px; }}
      .sub {{ margin-bottom:16px; font-size:15px; }}
      .participants {{ font-size:14px; gap:6px; flex-wrap:wrap; }}
      .faces span {{ width:24px; height:24px; margin-left:-5px; }}
      .participants img {{ width:20px; height:20px; }}
      .bonus {{ grid-column:1 / -1; min-height:96px; margin-top:0; padding:14px 16px; }}
      .bonus p {{ font-size:16px; }}
      .bonus strong {{ font-size:36px; }}
      .bonus img {{ width:110px; }}
      .my-stat {{ min-height:88px; }}
      .my-stat div {{ font-size:16px; }}
      .my-stat b {{ font-size:26px; }}
      .board {{ padding:18px 14px 0; }}
      .board-head h2 {{ font-size:22px; }}
      .board-head span {{ font-size:13px; }}
      .podium {{ height:auto; grid-template-columns:repeat(3,minmax(0,1fr)); gap:0; padding:18px 0 0; }}
      .winner {{ min-width:0; overflow:hidden; }}
      .winner img {{ width:56px; height:56px; }}
      .crown {{ font-size:26px; }}
      .base {{ width:100%; min-width:0; min-height:70px; padding-top:24px; border-radius:32px 32px 10px 10px; }}
      .winner.second .base,.winner.third .base {{ min-height:66px; }}
      .base b {{ font-size:15px; }}
      .base span {{ font-size:14px; }}
      .rank-list {{ padding:0; }}
      .rank-row {{
        height:64px;
        grid-template-columns:30px 42px minmax(0,1fr) 52px;
        gap:8px;
        font-size:17px;
      }}
      .rank-row .badge {{ grid-column:2 / -1; justify-self:start; margin-top:-12px; height:28px; font-size:13px; padding:0 8px; }}
      .rank-num {{ font-size:18px; }}
      .row-avatar {{ width:42px; height:42px; }}
      .rank-row strong {{ font-size:18px; }}
      .badge img {{ width:18px; height:18px; }}
      .mine-row {{
        margin:12px -14px 0;
        grid-template-columns:78px 46px minmax(0,1fr);
        gap:10px;
        padding:14px;
      }}
      .mine-row img {{ width:46px; height:46px; }}
      .mine-rank span,.mine-score span {{ font-size:15px; }}
      .mine-rank b,.mine-score b {{ font-size:22px; }}
      .mine-name {{ font-size:18px; }}
      .mine-score {{ grid-column:1 / 3; }}
      .improve {{ grid-column:3 / 4; height:46px; font-size:17px; }}
      .tip {{ padding:14px 16px; font-size:16px; }}
      .tip button {{ font-size:16px; }}
    }}
    @media (max-width:480px) {{
      .phone {{ width:100vw; max-width:100vw; padding-left:16px; padding-right:16px; }}
      .product-card,.board,.tip {{ width:calc(100vw - 32px); max-width:calc(100vw - 32px); }}
      .topbar {{ grid-template-columns:40px 1fr 40px; }}
      .title {{ font-size:25px; }}
      .team-pill {{ width:40px; height:40px; padding:0; font-size:0; justify-content:center; }}
      .team-pill img.chev {{ width:18px; height:18px; }}
      .product-card,.board,.tip {{ margin-right:0; }}
      .product-top {{ grid-template-columns:100px 1fr; gap:10px; padding:14px; }}
      .product-img {{ width:100px; height:120px; }}
      .product-info h2 {{ font-size:16px; white-space:normal; }}
      .sub {{ font-size:13px; white-space:normal; }}
      .participants {{ font-size:13px; gap:5px; }}
      .bonus {{ min-height:86px; }}
      .bonus img {{ display:none; }}
      .bonus strong {{ font-size:38px; }}
      .board-head span {{ display:none; }}
      .podium {{ grid-template-columns:repeat(3,minmax(0,1fr)); gap:0; padding:16px 0 0; margin-left:-4px; margin-right:-4px; }}
      .winner {{ min-width:0; overflow:hidden; }}
      .base {{ width:100%; min-width:0; }}
      .winner img {{ width:46px; height:46px; border-width:3px; }}
      .crown {{ font-size:21px; }}
      .base {{ min-height:62px; padding-top:21px; border-radius:26px 26px 9px 9px; }}
      .winner.second .base,.winner.third .base {{ min-height:58px; }}
      .base b {{ font-size:13px; }}
      .base span {{ font-size:12px; }}
      .rank-row {{ grid-template-columns:28px 40px minmax(0,1fr) 48px; }}
      .row-name {{ overflow:hidden; text-overflow:ellipsis; white-space:nowrap; }}
    }}
  </style>
</head>
<body>
  <main class="phone">
    <header class="topbar">
      <button class="back" data-action="back"><img src="product-leaderboard-assets/icons/back.svg" alt="返回"></button>
      <h1 class="title">洗发水产品榜</h1>
      <button class="team-pill" data-action="switch">小凤小队 <img class="chev" src="product-leaderboard-assets/icons/chevron.svg" alt=""><img class="avatar" src="product-leaderboard-assets/images/team-avatar.png" alt=""></button>
    </header>

    <section class="product-card">
      <div class="product-top">
        <img class="product-img" src="product-leaderboard-assets/images/product-shampoo.png" alt="">
        <div class="product-info">
          <span class="status">征集中</span>
          <h2>氨基酸柔顺洗发水套装</h2>
          <p class="sub">温和清洁 · 柔顺蓬松不毛躁</p>
          <div class="participants"><span class="faces"><span></span><span></span><span></span><span></span><span></span></span><img src="product-leaderboard-assets/icons/users.svg" alt="">236人参与</div>
        </div>
        <div class="bonus">
          <p>本产品榜奖金池</p>
          <strong>¥1,000</strong>
          <img src="product-leaderboard-assets/images/bonus-prize.png" alt="">
        </div>
      </div>
      <div class="my-stat">
        <div><span>我的排名</span><b>第 12 名</b></div>
        <div><span>我的贡献</span><b>36 分</b></div>
      </div>
    </section>

    <section class="board">
      <div class="board-head"><h2>贡献排行榜 TOP3</h2><span>榜单每日 00:00 更新 <img src="product-leaderboard-assets/icons/info.svg" alt=""></span></div>
      <div class="podium">
        <div class="winner second"><div class="crown">♛<small>2</small></div><img src="product-leaderboard-assets/images/avatar-top2.png" alt=""><div class="base"><b>花花</b><span>96分</span></div></div>
        <div class="winner first"><div class="crown">♛<small>1</small></div><img src="product-leaderboard-assets/images/avatar-top1.png" alt=""><div class="base"><b>小雨滴</b><span>128分</span></div></div>
        <div class="winner third"><div class="crown">♛<small>3</small></div><img src="product-leaderboard-assets/images/avatar-top3.png" alt=""><div class="base"><b>小美</b><span>78分</span></div></div>
      </div>
      <div class="rank-list">
{row_html}
      </div>
      <div class="mine-row">
        <div class="mine-rank"><span>我的排名</span><b>第 12 名</b></div>
        <img src="product-leaderboard-assets/images/avatar-me.png" alt="">
        <div class="mine-name">小美</div>
        <div class="mine-score"><b>36 分</b><span>距离上一名还差 <em>8</em> 分</span></div>
        <button class="improve" data-action="improve">去提升</button>
      </div>
    </section>

    <section class="tip">
      <img src="product-leaderboard-assets/icons/bulb.svg" alt="">
      <span>本产品贡献也会汇总到小队总榜，继续加油哦～</span>
      <button data-action="team-rank">去看总榜 <img src="product-leaderboard-assets/icons/chevron.svg" alt=""></button>
    </section>
  </main>
  <div class="toast" id="toast">已更新</div>
  <script>
    const toast = document.getElementById('toast');
    function showToast(text) {{
      toast.textContent = text;
      toast.classList.add('show');
      clearTimeout(window.__toastTimer);
      window.__toastTimer = setTimeout(() => toast.classList.remove('show'), 1400);
    }}
    document.addEventListener('click', (event) => {{
      if (event.target.closest('[data-action="back"]')) {{ location.href = 'products-list.html'; return; }}
      if (event.target.closest('[data-action="switch"]')) {{ location.href = 'switch-team.html'; return; }}
      if (event.target.closest('[data-action="team-rank"]')) {{ location.href = 'leaderboard.html'; return; }}
      if (event.target.closest('[data-action="improve"]')) {{ location.href = 'feedback.html'; return; }}
      showToast('已查看榜单信息');
    }});
  </script>
</body>
</html>
"""

(ROOT / "product-leaderboard.html").write_text(html, encoding="utf-8")

for html_name in ("products-list.html", "product.html"):
    path = ROOT / html_name
    if path.exists():
        text = path.read_text(encoding="utf-8")
        text = text.replace("location.href = 'leaderboard.html'; return;", "location.href = 'product-leaderboard.html'; return;")
        text = text.replace("location.href='leaderboard.html'; return;", "location.href='product-leaderboard.html'; return;")
        path.write_text(text, encoding="utf-8")

zip_path = BASE / "outputs/kanzhong-standard-mobile-suite.zip"
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
    for path in ROOT.rglob("*"):
        if path.is_file():
            zf.write(path, path.relative_to(ROOT.parent))

print(ROOT / "product-leaderboard.html")
print(ASSETS)
