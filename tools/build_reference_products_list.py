from pathlib import Path
import shutil
import zipfile

import clr

clr.AddReference("System.Drawing")
from System.Drawing import Bitmap, Rectangle  # noqa: E402
from System.Drawing.Imaging import ImageFormat  # noqa: E402


BASE = Path(__file__).resolve().parents[1]
REF = BASE / "outputs/kanzhong-complete-original-design-pngs/15-products-list.png"
ROOT = BASE / "outputs/kanzhong-standard-mobile-suite"
ASSETS = ROOT / "products-list-assets"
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

shutil.copy2(REF, ASSETS / "reference-15-products-list.png")

crop_png(REF, IMG_DIR / "team-avatar.png", (760, 29, 70, 70))
crop_png(REF, IMG_DIR / "summary-bag.png", (67, 145, 122, 126))
crop_png(REF, IMG_DIR / "product-shampoo.png", (47, 452, 224, 240))
crop_png(REF, IMG_DIR / "product-kettle.png", (47, 741, 224, 217))
crop_png(REF, IMG_DIR / "product-cream.png", (47, 1012, 224, 222))
crop_png(REF, IMG_DIR / "product-handcream.png", (47, 1278, 224, 218))
crop_png(REF, IMG_DIR / "product-storage.png", (47, 1553, 224, 216))

icons = {
    "back.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40" fill="none" stroke="#2b100d" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><path d="M25 8 13 20l12 12"/></svg>',
    "down.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 28 28" fill="none" stroke="#d94b37" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="m8 11 6 6 6-6"/></svg>',
    "gift.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 56 56"><rect x="12" y="23" width="32" height="25" rx="4" fill="#df9140"/><path d="M28 23v25M10 23h36v9H10z" fill="#edaa55"/><path d="M28 22c-9-2-12-7-10-10 3-4 8 0 10 10Zm0 0c9-2 12-7 10-10-3-4-8 0-10 10Z" fill="none" stroke="#df9140" stroke-width="4" stroke-linecap="round"/></svg>',
    "users.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42" fill="none" stroke="#333" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><circle cx="16" cy="15" r="5"/><path d="M7 33c1.5-7 5-10 9-10s7.5 3 9 10"/><circle cx="29" cy="17" r="4"/><path d="M27 25c4 .7 7 3 8 8"/></svg>',
    "heart.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42" fill="none" stroke="#333" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M21 34S8 27 8 17c0-5 3-8 8-8 3 0 5 2 5 4 1-2 3-4 6-4 5 0 8 3 8 8 0 10-14 17-14 17Z"/></svg>',
    "leaderboard.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 56 56"><path d="M14 16h28v27H14z" fill="#d89442"/><path d="M28 16v27M14 25h28" stroke="#fff" stroke-width="4"/><path d="M20 16c-5-8 3-11 8 0 5-11 13-8 8 0" fill="none" stroke="#d89442" stroke-width="4" stroke-linecap="round"/></svg>',
    "people-solid.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 56 56"><circle cx="21" cy="20" r="9" fill="#d89442"/><circle cx="38" cy="23" r="7" fill="#e5ad66"/><path d="M9 48c3-12 8-17 18-17s15 5 18 17" fill="#d89442"/></svg>',
    "person.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 56 56"><circle cx="28" cy="18" r="10" fill="#d89442"/><path d="M11 50c4-14 10-20 17-20s13 6 17 20" fill="#d89442"/></svg>',
    "bulb.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42" fill="none" stroke="#f0a23a" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M14 24c-3-3-4-6-4-10 0-6 5-10 11-10s11 4 11 10c0 4-2 7-5 10-2 2-2 4-2 6h-8c0-2 0-4-3-6Z"/><path d="M17 35h8M18 40h6"/></svg>',
}
for name, text in icons.items():
    (ICON_DIR / name).write_text(text, encoding="utf-8")

products = [
    {
        "img": "product-shampoo.png",
        "title": "氨基酸柔顺洗发水套装",
        "status": "征集中",
        "status_class": "green",
        "money": "¥1,000",
        "people": "236人参与",
        "likes": "128人想买",
        "filter": "collecting",
    },
    {
        "img": "product-kettle.png",
        "title": "养生壶 1.5L",
        "status": "价格投票中",
        "status_class": "orange",
        "money": "¥800",
        "people": "189人参与",
        "likes": "96人想买",
        "filter": "price",
    },
    {
        "img": "product-cream.png",
        "title": "保湿修护面霜",
        "status": "直播预告<br>6月28日 20:00",
        "status_class": "red",
        "money": "¥600",
        "people": "132人参与",
        "likes": "82人想买",
        "filter": "live",
    },
    {
        "img": "product-handcream.png",
        "title": "护手霜礼盒（4支装）",
        "status": "征集中",
        "status_class": "green",
        "money": "¥500",
        "people": "98人参与",
        "likes": "64人想买",
        "filter": "collecting",
    },
    {
        "img": "product-storage.png",
        "title": "收纳袋套装（3件套）",
        "status": "价格投票中",
        "status_class": "orange",
        "money": "¥400",
        "people": "76人参与",
        "likes": "45人想买",
        "filter": "price",
    },
]

product_html = "\n".join(
    f"""      <article class="product-card" data-filter="{item['filter']}">
        <img class="product-img" src="products-list-assets/images/{item['img']}" alt="{item['title']}">
        <div class="product-main">
          <h2>{item['title']}</h2>
          <p>产品榜奖金池</p>
          <strong>{item['money']}</strong>
          <div class="meta">
            <span><img src="products-list-assets/icons/users.svg" alt="">{item['people']}</span>
            <span><img src="products-list-assets/icons/heart.svg" alt="">{item['likes']}</span>
          </div>
        </div>
        <div class="product-side">
          <span class="status {item['status_class']}">{item['status']}</span>
          <button class="join" data-action="join">参与</button>
          <button class="rank" data-action="rank">看榜</button>
        </div>
      </article>"""
    for item in products
)

html = f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>活动产品 - 看中小队</title>
  <style>
    :root {{
      --red:#ff4e4a;
      --red2:#f62f30;
      --brown:#32130f;
      --muted:#8e827e;
      --line:#efdcd2;
      --bg:#fffaf6;
      --card:#fff;
    }}
    * {{ box-sizing:border-box; }}
    body {{
      margin:0;
      min-height:100vh;
      font-family:-apple-system,BlinkMacSystemFont,"PingFang SC","Microsoft YaHei",Arial,sans-serif;
      color:var(--brown);
      background:linear-gradient(180deg,#fff9f4 0%,#fffdfb 46%,#fff8f4 100%);
    }}
    button {{ font:inherit; color:inherit; border:0; background:none; cursor:pointer; }}
    .phone {{
      width:100%;
      max-width:852px;
      margin:0 auto;
      padding:32px clamp(18px,4vw,34px) calc(34px + env(safe-area-inset-bottom));
      overflow:hidden;
    }}
    .topbar {{
      min-height:72px;
      display:grid;
      grid-template-columns:80px 1fr auto;
      align-items:center;
      gap:12px;
    }}
    .back {{
      width:48px;
      height:48px;
      display:grid;
      place-items:center;
    }}
    .back img {{ width:38px; height:38px; }}
    .title {{
      margin:0;
      text-align:center;
      font-size:36px;
      font-weight:900;
      letter-spacing:0;
    }}
    .team-pill {{
      min-width:190px;
      height:62px;
      padding:4px 4px 4px 22px;
      border:1px solid #f1c9b6;
      border-radius:999px;
      background:#fff5ed;
      display:flex;
      align-items:center;
      justify-content:flex-end;
      gap:8px;
      color:#cf442d;
      font-size:24px;
      font-weight:800;
      white-space:nowrap;
    }}
    .team-pill img.icon {{ width:22px; height:22px; flex:none; }}
    .team-pill img.avatar {{ width:54px; height:54px; border-radius:50%; object-fit:cover; border:2px solid #ffd6c3; flex:none; }}
    .summary {{
      margin-top:26px;
      min-height:198px;
      border:1px solid #efcdbd;
      border-radius:20px;
      background:linear-gradient(95deg,#fff6ee 0%,#fffefd 58%,#fff5ed 100%);
      display:grid;
      grid-template-columns:160px 190px repeat(3,1fr);
      align-items:center;
      padding:24px 22px;
      box-shadow:0 16px 34px rgba(99,52,33,.05);
    }}
    .summary-bag {{ width:134px; height:134px; object-fit:contain; justify-self:center; }}
    .summary-main h2 {{ margin:0 0 12px; font-size:26px; font-weight:800; }}
    .summary-main strong {{ display:block; font-size:30px; font-weight:900; color:#1e0c09; line-height:1; }}
    .summary-main strong b {{ font-size:62px; color:var(--red); font-weight:900; }}
    .stat {{
      min-height:118px;
      border-left:1px solid #ead6cb;
      display:flex;
      flex-direction:column;
      align-items:center;
      justify-content:center;
      gap:8px;
      text-align:center;
    }}
    .stat img {{ width:42px; height:42px; object-fit:contain; }}
    .stat span {{ font-size:23px; }}
    .stat b {{ font-size:32px; line-height:1; }}
    .tabs {{
      display:grid;
      grid-template-columns:repeat(4,1fr);
      gap:18px;
      margin:32px 0 28px;
    }}
    .tab {{
      height:58px;
      border-radius:999px;
      background:#f4f2f1;
      color:#2d1a16;
      font-size:25px;
      box-shadow:inset 0 1px 0 rgba(255,255,255,.9);
      white-space:nowrap;
    }}
    .tab.active {{
      color:#fff;
      font-weight:800;
      background:linear-gradient(135deg,#ff5d5b,#f63031);
      box-shadow:0 12px 20px rgba(255,75,72,.2);
    }}
    .list {{
      display:flex;
      flex-direction:column;
      gap:18px;
    }}
    .product-card {{
      min-height:270px;
      border-radius:20px;
      background:rgba(255,255,255,.96);
      box-shadow:0 12px 28px rgba(73,46,31,.06);
      display:grid;
      grid-template-columns:224px minmax(0,1fr) 162px;
      gap:28px;
      padding:18px;
      align-items:center;
      border:1px solid #f6ebe5;
    }}
    .product-img {{
      width:224px;
      height:224px;
      border-radius:12px;
      object-fit:cover;
      display:block;
    }}
    .product-main {{
      min-width:0;
      align-self:center;
    }}
    .product-main h2 {{
      margin:0 0 28px;
      font-size:27px;
      line-height:1.25;
      font-weight:900;
      color:#16100e;
    }}
    .product-main p {{
      margin:0 0 10px;
      font-size:20px;
      color:#5e514c;
    }}
    .product-main strong {{
      display:block;
      margin-bottom:28px;
      font-size:30px;
      color:var(--red);
      font-weight:500;
    }}
    .meta {{
      display:flex;
      align-items:center;
      gap:26px;
      color:#5b5552;
      font-size:20px;
      white-space:nowrap;
    }}
    .meta span {{
      display:inline-flex;
      align-items:center;
      gap:8px;
    }}
    .meta img {{ width:24px; height:24px; object-fit:contain; }}
    .product-side {{
      height:100%;
      display:flex;
      flex-direction:column;
      align-items:stretch;
      justify-content:center;
      gap:18px;
    }}
    .status {{
      align-self:flex-end;
      min-height:44px;
      display:inline-flex;
      align-items:center;
      justify-content:center;
      padding:6px 16px;
      border-radius:13px;
      font-size:22px;
      font-weight:800;
      line-height:1.2;
      white-space:nowrap;
      text-align:center;
    }}
    .status.green {{ color:#10902f; background:#eaffed; border:1px solid #bce7c2; }}
    .status.orange {{ color:#e68118; background:#fff5e7; border:1px solid #ffd6a8; }}
    .status.red {{ color:#ff3f3d; background:#fff0ef; border:1px solid #ffd3d2; white-space:normal; }}
    .join,.rank {{
      width:160px;
      height:64px;
      border-radius:14px;
      font-size:26px;
      font-weight:900;
    }}
    .join {{
      color:#fff;
      background:linear-gradient(135deg,#ff6260,#f42e2f);
      box-shadow:0 12px 22px rgba(255,64,62,.18);
    }}
    .join.joined {{
      background:linear-gradient(135deg,#f8b6b1,#ef7b77);
    }}
    .rank {{
      background:#fff;
      border:2px solid #e1ddda;
      color:#1f1714;
    }}
    .note {{
      min-height:62px;
      margin-top:22px;
      border-radius:13px;
      border:1px solid #f1d2bd;
      background:#fff9f1;
      display:flex;
      align-items:center;
      gap:12px;
      padding:14px 24px;
      color:#856a5c;
      font-size:22px;
      line-height:1.35;
    }}
    .note img {{ width:32px; height:32px; flex:none; }}
    .toast {{
      position:fixed;
      left:50%;
      bottom:calc(28px + env(safe-area-inset-bottom));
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
      .phone {{ padding-left:22px; padding-right:22px; }}
      .topbar {{ grid-template-columns:42px 1fr 72px; gap:4px; }}
      .title {{ font-size:28px; }}
      .team-pill {{ min-width:0; width:72px; height:42px; padding:0; justify-content:center; font-size:14px; gap:2px; overflow:hidden; white-space:nowrap; }}
      .team-pill img.icon {{ width:14px; height:14px; }}
      .team-pill img.avatar {{ display:none; }}
      .summary {{
        grid-template-columns:74px minmax(0,1fr);
        grid-template-areas:
          "bag main"
          "s1 s2"
          "s3 s3";
        row-gap:12px;
        min-height:150px;
        padding:16px 10px;
        margin-right:16px;
      }}
      .summary-bag {{ width:78px; height:78px; }}
      .summary-main h2 {{ font-size:18px; }}
      .summary-main strong {{ font-size:20px; }}
      .summary-main strong b {{ font-size:42px; }}
      .summary-bag {{ grid-area:bag; }}
      .summary-main {{ grid-area:main; }}
      .summary .stat:nth-of-type(1) {{ grid-area:s1; }}
      .summary .stat:nth-of-type(2) {{ grid-area:s2; }}
      .summary .stat:nth-of-type(3) {{ grid-area:s3; }}
      .stat {{ min-height:64px; border-left:0; border-top:1px solid #ead6cb; }}
      .stat img {{ width:28px; height:28px; }}
      .stat span {{ font-size:16px; }}
      .stat b {{ font-size:24px; }}
      .tabs {{ grid-template-columns:repeat(2,minmax(0,1fr)); gap:10px; margin:26px 16px 22px 0; }}
      .tab {{ height:50px; font-size:18px; }}
      .product-card {{
        min-height:196px;
        grid-template-columns:112px minmax(0,1fr);
        gap:10px;
        padding:14px;
        margin-right:16px;
      }}
      .product-img {{ width:112px; height:112px; }}
      .product-main h2 {{ font-size:19px; margin-bottom:18px; }}
      .product-main p {{ font-size:15px; }}
      .product-main strong {{ font-size:22px; margin-bottom:18px; }}
      .meta {{ font-size:14px; gap:12px; flex-wrap:wrap; }}
      .meta img {{ width:18px; height:18px; }}
      .status {{ min-height:32px; padding:4px 10px; font-size:15px; border-radius:10px; }}
      .product-side {{
        grid-column:1 / -1;
        height:auto;
        display:grid;
        grid-template-columns:1fr;
        gap:10px;
        align-items:center;
      }}
      .status {{ justify-self:start; align-self:center; }}
      .join,.rank {{ width:100%; height:42px; font-size:16px; border-radius:12px; }}
      .rank {{ grid-column:1 / -1; width:100%; }}
      .note {{ font-size:16px; padding:12px 16px; }}
    }}
    @media (max-width:480px) {{
      .phone {{ padding-left:16px; padding-right:16px; }}
      .topbar {{ grid-template-columns:42px 1fr 70px; gap:4px; }}
      .back {{ width:42px; height:42px; }}
      .title {{ font-size:26px; }}
      .team-pill {{ min-width:0; width:70px; height:42px; padding:0; justify-content:center; font-size:14px; gap:2px; overflow:hidden; white-space:nowrap; }}
      .team-pill img.icon {{ width:14px; height:14px; }}
      .team-pill img.avatar {{ display:none; }}
      .summary {{
        grid-template-columns:74px minmax(0,1fr);
        grid-template-areas:
          "bag main"
          "s1 s2"
          "s3 s3";
        row-gap:12px;
      }}
      .summary-bag {{ width:66px; height:66px; }}
      .summary-main h2 {{ font-size:15px; }}
      .summary-main strong b {{ font-size:34px; }}
      .summary .stat:nth-of-type(1) {{ grid-area:s1; }}
      .summary .stat:nth-of-type(2) {{ grid-area:s2; }}
      .summary .stat:nth-of-type(3) {{ grid-area:s3; }}
      .summary-bag {{ grid-area:bag; }}
      .summary-main {{ grid-area:main; }}
      .stat {{ border-left:0; border-top:1px solid #ead6cb; min-height:64px; }}
      .stat span {{ font-size:13px; }}
      .stat b {{ font-size:20px; }}
      .tabs {{ grid-template-columns:repeat(2,1fr); gap:10px; }}
      .tab {{ font-size:15px; }}
      .product-card {{ grid-template-columns:112px minmax(0,1fr); gap:10px; }}
      .product-img {{ width:112px; height:112px; }}
      .product-main h2 {{ font-size:16px; }}
      .product-side {{
        grid-column:1 / -1;
        height:auto;
        display:grid;
        grid-template-columns:1fr;
        gap:10px;
        align-items:center;
      }}
      .status {{ justify-self:start; align-self:center; }}
      .join,.rank {{ width:100%; height:42px; font-size:16px; }}
      .rank {{ grid-column:1 / -1; width:100%; }}
      .meta {{ gap:8px; font-size:12px; }}
    }}
  </style>
</head>
<body>
  <main class="phone">
    <header class="topbar">
      <button class="back" data-action="back"><img src="products-list-assets/icons/back.svg" alt="返回"></button>
      <h1 class="title">活动产品</h1>
      <button class="team-pill" data-action="switch">小凤小队 <img class="icon" src="products-list-assets/icons/down.svg" alt=""><img class="avatar" src="products-list-assets/images/team-avatar.png" alt=""></button>
    </header>

    <section class="summary">
      <img class="summary-bag" src="products-list-assets/images/summary-bag.png" alt="">
      <div class="summary-main">
        <h2>本月活动产品</h2>
        <strong><b>8</b>/10</strong>
      </div>
      <div class="stat"><img src="products-list-assets/icons/leaderboard.svg" alt=""><span>产品榜</span><b>8个</b></div>
      <div class="stat"><img src="products-list-assets/icons/people-solid.svg" alt=""><span>总参与</span><b>557人</b></div>
      <div class="stat"><img src="products-list-assets/icons/person.svg" alt=""><span>我的贡献</span><b>128分</b></div>
    </section>

    <nav class="tabs" aria-label="产品筛选">
      <button class="tab active" data-filter="all">全部</button>
      <button class="tab" data-filter="collecting">征集中</button>
      <button class="tab" data-filter="price">价格投票中</button>
      <button class="tab" data-filter="live">直播预告</button>
    </nav>

    <section class="list">
{product_html}
    </section>

    <div class="note"><img src="products-list-assets/icons/bulb.svg" alt="">队长每月最多选择10个活动产品，最终以队长确认的产品为准。</div>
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
      const back = event.target.closest('[data-action="back"]');
      if (back) {{ location.href = 'team.html'; return; }}
      const switchTeam = event.target.closest('[data-action="switch"]');
      if (switchTeam) {{ location.href = 'switch-team.html'; return; }}
      const rank = event.target.closest('[data-action="rank"]');
      if (rank) {{ location.href = 'leaderboard.html'; return; }}
      const join = event.target.closest('[data-action="join"]');
      if (join) {{
        join.classList.toggle('joined');
        join.textContent = join.classList.contains('joined') ? '已参与' : '参与';
        showToast(join.classList.contains('joined') ? '已参与该产品' : '已取消参与');
        return;
      }}
      const tab = event.target.closest('.tab');
      if (tab) {{
        document.querySelectorAll('.tab').forEach(item => item.classList.remove('active'));
        tab.classList.add('active');
        const filter = tab.dataset.filter;
        document.querySelectorAll('.product-card').forEach(card => {{
          card.style.display = filter === 'all' || card.dataset.filter === filter ? 'grid' : 'none';
        }});
      }}
    }});
  </script>
</body>
</html>
"""

(ROOT / "products-list.html").write_text(html, encoding="utf-8")

team_html_path = ROOT / "team.html"
team_html = team_html_path.read_text(encoding="utf-8")
products_hook = "document.addEventListener('click', e => { if (e.target.closest('[data-action=\"products\"]') || e.target.closest('[data-action=\"all-products\"]')) { location.href='products-list.html'; return; } });"
if products_hook not in team_html:
    marker = "    document.addEventListener('click', e => { if (e.target.closest('[data-action=\"rules\"]')"
    team_html = team_html.replace(marker, f"    {products_hook}\n{marker}", 1)
team_html_path.write_text(team_html, encoding="utf-8")

zip_path = BASE / "outputs/kanzhong-standard-mobile-suite.zip"
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
    for path in ROOT.rglob("*"):
        if path.is_file():
            zf.write(path, path.relative_to(ROOT.parent))

print(ROOT / "products-list.html")
print(ASSETS)
