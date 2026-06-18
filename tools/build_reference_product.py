from pathlib import Path
import shutil
import zipfile

import clr

clr.AddReference("System.Drawing")
from System.Drawing import Bitmap, Rectangle  # noqa: E402
from System.Drawing.Imaging import ImageFormat  # noqa: E402


BASE = Path(__file__).resolve().parents[1]
REF = BASE / "outputs/kanzhong-complete-original-design-pngs/03-product.png"
ROOT = BASE / "outputs/kanzhong-standard-mobile-suite"
ASSETS = ROOT / "product-assets"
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


shutil.copy2(REF, ASSETS / "reference-03-product.png")

crop_png(REF, IMG_DIR / "product-main.png", (30, 104, 307, 400))
crop_png(REF, IMG_DIR / "team-avatar.png", (780, 24, 48, 48))
crop_png(REF, IMG_DIR / "user-1.png", (376, 277, 34, 34))
crop_png(REF, IMG_DIR / "user-2.png", (410, 277, 34, 34))
crop_png(REF, IMG_DIR / "user-3.png", (444, 277, 34, 34))
crop_png(REF, IMG_DIR / "user-4.png", (478, 277, 34, 34))
crop_png(REF, IMG_DIR / "user-5.png", (512, 277, 34, 34))
crop_png(REF, IMG_DIR / "rank-1.png", (87, 1004, 76, 76))
crop_png(REF, IMG_DIR / "rank-2.png", (238, 1004, 76, 76))
crop_png(REF, IMG_DIR / "rank-3.png", (388, 1004, 76, 76))
crop_png(REF, IMG_DIR / "rank-4.png", (538, 1004, 76, 76))
crop_png(REF, IMG_DIR / "rank-5.png", (688, 1004, 76, 76))
crop_png(REF, IMG_DIR / "certificate-banner.png", (30, 1605, 790, 140))
crop_png(REF, IMG_DIR / "cert-medal.png", (50, 1620, 118, 112))


icons = {
    "back.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 10 16l10 10"/></svg>',
    "heart.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none"><circle cx="32" cy="32" r="30" fill="#fff"/><path d="M32 48S14 38 14 26c0-6 4-10 9-10 4 0 7 2 9 6 2-4 5-6 9-6 5 0 9 4 9 10 0 12-18 22-18 22Z" fill="#ff5b55"/></svg>',
    "pen.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none"><circle cx="32" cy="32" r="30" fill="#fff"/><circle cx="32" cy="32" r="24" stroke="#26a64a" stroke-width="3"/><path d="M22 43h20M25 37l4-14 13-13 8 8-13 13-12 6Z" stroke="#26a64a" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "camera.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none"><circle cx="32" cy="32" r="30" fill="#fff"/><circle cx="32" cy="32" r="24" stroke="#f2a12d" stroke-width="3"/><path d="M20 25h8l3-4h8l3 4h4v18H20V25Z" stroke="#f2a12d" stroke-width="4" stroke-linejoin="round"/><circle cx="33" cy="34" r="6" stroke="#f2a12d" stroke-width="4"/></svg>',
    "chat.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M7 8h18v13H12l-5 5V8Z"/><path d="M13 14h.1M18 14h.1M23 14h.1"/></svg>',
    "home.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><path d="M4 15 16 5l12 10"/><path d="M7 14v14h18V14"/><path d="M13 28v-8h6v8"/></svg>',
    "team.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="11" r="4"/><circle cx="22" cy="12" r="3"/><path d="M4 27c1.5-6 4.5-9 8-9s6.5 3 8 9"/><path d="M18 20c3.5.3 6 2.8 7 7"/></svg>',
    "bag.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><path d="M8 11h16l-1 16H9L8 11Z"/><path d="M12 11a4 4 0 0 1 8 0"/></svg>',
    "mine.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><circle cx="16" cy="10" r="5"/><path d="M6 28c2-6 6-9 10-9s8 3 10 9"/></svg>',
    "calendar.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48" fill="none"><circle cx="24" cy="24" r="20" fill="#fff0df"/><rect x="15" y="16" width="18" height="18" rx="3" stroke="#e88c32" stroke-width="3"/><path d="M15 22h18M19 13v6M29 13v6" stroke="#e88c32" stroke-width="3" stroke-linecap="round"/></svg>',
    "good.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48" fill="none"><circle cx="24" cy="24" r="20" fill="#e8f8e9"/><path d="M24 34S12 27 12 19c0-4 3-7 7-7 2.5 0 4.3 1.3 5 3.2C24.7 13.3 26.5 12 29 12c4 0 7 3 7 7 0 8-12 15-12 15Z" stroke="#39b965" stroke-width="3" fill="none"/></svg>',
    "neutral.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48" fill="none"><circle cx="24" cy="24" r="20" fill="#eaf3ff"/><circle cx="24" cy="24" r="10" stroke="#5f9de8" stroke-width="3"/><path d="M19 22h.1M29 22h.1M20 29h8" stroke="#5f9de8" stroke-width="3" stroke-linecap="round"/></svg>',
    "image.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48" fill="none"><circle cx="24" cy="24" r="20" fill="#ffece9"/><rect x="14" y="16" width="20" height="17" rx="3" stroke="#ff6c62" stroke-width="3"/><path d="m16 31 6-6 5 4 3-3 4 5" stroke="#ff6c62" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>',
}
for name, text in icons.items():
    (ICON_DIR / name).write_text(text, encoding="utf-8")


rankers = [
    ("rank-1.png", "小雨滴", "128分", "2"),
    ("rank-2.png", "花花", "96分", "2"),
    ("rank-3.png", "小美", "78分", "3"),
    ("rank-4.png", "阳光", "56分", "4"),
    ("rank-5.png", "暖暖", "48分", "5"),
]
rank_html = "\n".join(
    f"""        <div class="ranker"><div class="avatar-wrap"><img src="product-assets/images/{img}" alt=""><span>{num}</span></div><b>{name}</b><em>{score}</em></div>"""
    for img, name, score, num in rankers
)

html = f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>氨基酸柔顺洗发水套装</title>
  <style>
    * {{ box-sizing:border-box; }}
    body {{ margin:0; font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",Arial,sans-serif; color:#211512; background:#fdf7f2; }}
    button {{ border:0; font:inherit; cursor:pointer; }}
    .phone {{ width:min(100%,851px); margin:0 auto; min-height:100vh; padding:24px 30px 102px; background:linear-gradient(115deg,#fffaf7 0%,#fff 48%,#fff5ef 100%); }}
    .topbar {{ display:grid; grid-template-columns:44px 1fr auto; align-items:center; gap:16px; }}
    .back {{ width:44px; height:44px; display:grid; place-items:center; color:#1a1110; background:transparent; }}
    .back img {{ width:34px; height:34px; }}
    .topbar h1 {{ margin:0; text-align:center; font-size:32px; line-height:1.2; font-weight:950; white-space:nowrap; overflow:hidden; text-overflow:ellipsis; }}
    .team-pill {{ height:48px; padding:0 9px 0 18px; border-radius:999px; background:#ffe7d8; color:#c85a23; display:flex; align-items:center; gap:10px; font-size:20px; font-weight:850; text-decoration:none; }}
    .team-pill img {{ width:42px; height:42px; border-radius:50%; object-fit:cover; border:2px solid #fff; }}
    .hero {{ margin-top:28px; display:grid; grid-template-columns:307px minmax(0,1fr); gap:36px; align-items:start; }}
    .main-img {{ width:307px; height:400px; border-radius:14px; object-fit:cover; }}
    .status {{ display:inline-flex; height:43px; padding:0 26px; border-radius:999px; align-items:center; background:#d8f4dc; color:#1d8f40; font-size:24px; font-weight:850; border:1px solid #bce6c3; }}
    .detail h2 {{ margin:22px 0 12px; font-size:34px; line-height:1.18; }}
    .sub {{ color:#6a5c56; font-size:21px; margin-bottom:20px; }}
    .joined {{ display:flex; align-items:center; gap:8px; color:#5e5551; font-size:18px; margin-bottom:18px; }}
    .joined img {{ width:30px; height:30px; border-radius:50%; border:2px solid #fff; margin-right:-12px; object-fit:cover; }}
    .signals {{ display:flex; gap:40px; font-size:20px; margin:20px 0; }}
    .signals span {{ display:flex; align-items:center; gap:10px; }}
    .signals .heart {{ color:#ff5b55; font-size:28px; }}
    .bonus {{ min-height:112px; border:1px solid #f2d5b2; border-radius:14px; background:linear-gradient(90deg,#fff5df,#fff9ec); padding:18px 24px; position:relative; overflow:hidden; }}
    .bonus label {{ color:#b46b1f; font-size:20px; font-weight:850; }}
    .bonus b {{ display:block; color:#ff4f4d; font-size:56px; line-height:1.05; margin-top:6px; }}
    .bonus::after {{ content:"🎁"; position:absolute; right:42px; bottom:18px; font-size:56px; }}
    .quick {{ margin-top:22px; min-height:116px; border-radius:14px; background:rgba(255,255,255,.95); box-shadow:0 8px 25px rgba(116,55,25,.08); display:grid; grid-template-columns:repeat(3,1fr); align-items:center; }}
    .quick button {{ background:transparent; display:grid; grid-template-columns:70px 1fr; align-items:center; gap:14px; text-align:left; padding:0 30px; border-right:1px solid #eadbd2; }}
    .quick button:last-child {{ border-right:0; }}
    .quick img {{ width:64px; height:64px; }}
    .quick b {{ display:block; font-size:25px; }}
    .quick span {{ color:#726965; font-size:17px; }}
    .card {{ margin-top:22px; border:1px solid #eee0d8; border-radius:14px; background:rgba(255,255,255,.96); box-shadow:0 8px 24px rgba(116,55,25,.045); }}
    .price {{ padding:22px; }}
    .card-title {{ font-size:24px; color:#804021; font-weight:850; margin-bottom:18px; }}
    .options {{ display:grid; grid-template-columns:repeat(4,1fr); gap:16px; }}
    .option {{ height:92px; border:1px solid #eadbd2; border-radius:14px; display:grid; place-items:center; background:#fff; color:#25130f; }}
    .option.active {{ border-color:#ff5b55; color:#ef4f52; background:#fffdfb; }}
    .option b {{ font-size:25px; }}
    .option span {{ color:#8a7f7b; font-size:16px; }}
    .tip {{ margin-top:20px; display:flex; justify-content:space-between; color:#8a5635; font-size:18px; }}
    .rank {{ padding:24px 22px 20px; }}
    .head {{ display:flex; justify-content:space-between; align-items:center; margin-bottom:18px; }}
    .head h2 {{ margin:0; font-size:25px; }}
    .head button {{ background:transparent; color:#6e6561; font-size:17px; }}
    .rank-list {{ display:grid; grid-template-columns:repeat(5,1fr); gap:8px; text-align:center; }}
    .ranker img {{ width:72px; height:72px; border-radius:50%; object-fit:cover; }}
    .avatar-wrap {{ position:relative; display:inline-block; }}
    .avatar-wrap::before {{ content:"♛"; position:absolute; left:-8px; top:-18px; color:#e8a13f; font-size:28px; transform:rotate(-12deg); }}
    .avatar-wrap span {{ position:absolute; right:-8px; bottom:3px; width:24px; height:24px; border-radius:50%; background:#f3e6d8; display:grid; place-items:center; font-size:13px; }}
    .ranker b {{ display:block; margin-top:10px; font-size:18px; }}
    .ranker em {{ display:block; margin-top:6px; font-style:normal; font-size:17px; }}
    .my-rank {{ margin-top:20px; height:50px; border-radius:10px; background:#fff1ef; display:flex; justify-content:space-between; align-items:center; padding:0 24px; font-size:20px; }}
    .my-rank b {{ color:#ef4f52; }}
    .feedback {{ padding:22px; }}
    .feedback .head h2 span {{ color:#6e6561; font-size:18px; font-weight:400; }}
    .cert-link {{ color:#e89131; font-size:19px; font-weight:850; }}
    .field {{ height:66px; display:grid; grid-template-columns:48px 1fr auto; align-items:center; border-top:1px solid #eee3dd; gap:14px; }}
    .field img {{ width:42px; height:42px; }}
    .field b {{ font-size:21px; }}
    .field b i {{ color:#ef4f52; font-style:normal; }}
    .field span {{ color:#8f8580; font-size:18px; }}
    .upload {{ height:42px; min-width:96px; border-radius:999px; color:#ef4f52; background:#ffeceb; font-weight:850; }}
    .cert-banner {{ margin-top:20px; min-height:140px; border-radius:14px; overflow:hidden; border:1px solid #efd8bf; background:#fff3dc; position:relative; }}
    .cert-banner img.bg {{ position:absolute; inset:0; width:100%; height:100%; object-fit:cover; }}
    .cert-copy {{ position:relative; padding:24px 0 0 142px; z-index:1; }}
    .cert-copy small {{ color:#b36e29; font-size:16px; }}
    .cert-copy h2 {{ margin:8px 0; font-size:28px; }}
    .cert-copy p {{ margin:0; color:#4c3c35; font-size:18px; }}
    .bottom {{ position:fixed; left:50%; bottom:0; transform:translateX(-50%); width:100%; max-width:851px; height:82px; border-top:1px solid #e8d9d0; background:rgba(255,255,255,.95); display:grid; grid-template-columns:repeat(4,1fr); z-index:20; }}
    .nav {{ display:grid; place-items:center; align-content:center; gap:4px; text-decoration:none; color:#111; font-size:14px; background:transparent; }}
    .nav img {{ width:28px; height:28px; }}
    .nav.active {{ color:#ef4f52; font-weight:900; }}
    .toast {{ position:fixed; left:50%; bottom:96px; transform:translateX(-50%) translateY(10px); opacity:0; transition:.2s; background:rgba(45,25,18,.88); color:#fff; padding:10px 16px; border-radius:999px; z-index:30; }}
    .toast.show {{ opacity:1; transform:translateX(-50%) translateY(0); }}
    @media (max-width:640px) {{
      .phone {{ padding:18px 16px 96px; }}
      .topbar h1 {{ font-size:22px; }}
      .team-pill {{ font-size:16px; height:40px; padding-left:12px; }}
      .team-pill img {{ width:34px; height:34px; }}
      .hero {{ grid-template-columns:1fr; gap:18px; }}
      .main-img {{ width:100%; height:auto; aspect-ratio:307/400; }}
      .quick button {{ grid-template-columns:44px 1fr; padding:0 12px; }}
      .quick img {{ width:44px; height:44px; }}
      .quick b {{ font-size:18px; }}
      .quick span {{ font-size:13px; }}
      .options {{ gap:8px; }}
      .option {{ height:76px; }}
      .option b {{ font-size:18px; }}
      .rank-list {{ gap:4px; }}
      .ranker img {{ width:54px; height:54px; }}
      .field {{ grid-template-columns:40px 1fr; height:auto; min-height:62px; }}
      .field span,.upload {{ grid-column:2; justify-self:start; }}
    }}
  </style>
</head>
<body>
  <main class="phone">
    <header class="topbar">
      <button class="back" data-action="back"><img src="product-assets/icons/back.svg" alt=""></button>
      <h1>氨基酸柔顺洗发水套装</h1>
      <a class="team-pill" href="team.html">小凤小队 <img src="product-assets/images/team-avatar.png" alt=""></a>
    </header>

    <section class="hero">
      <img class="main-img" src="product-assets/images/product-main.png" alt="">
      <div class="detail">
        <span class="status">征集中</span>
        <h2>氨基酸柔顺洗发水套装</h2>
        <div class="sub">温和清洁 · 柔顺蓬松不毛躁</div>
        <div class="joined"><img src="product-assets/images/user-1.png" alt=""><img src="product-assets/images/user-2.png" alt=""><img src="product-assets/images/user-3.png" alt=""><img src="product-assets/images/user-4.png" alt=""><img src="product-assets/images/user-5.png" alt=""><span>236人参与</span></div>
        <div class="signals"><span><i class="heart">♥</i>128人想买</span><span>💬 42条真实反馈</span></div>
        <div class="bonus"><label>本产品榜奖金池</label><b>¥1,000</b></div>
      </div>
    </section>

    <section class="quick">
      <button data-action="want"><img src="product-assets/icons/heart.svg" alt=""><div><b>我想买</b><span>128人想买</span></div></button>
      <button data-action="feedback"><img src="product-assets/icons/pen.svg" alt=""><div><b>写真反馈</b><span>分享使用感受</span></div></button>
      <button data-action="photo"><img src="product-assets/icons/camera.svg" alt=""><div><b>上传实拍</b><span>购物截图选填</span></div></button>
    </section>

    <section class="card price">
      <div class="card-title">你能接受的价格？（单选）</div>
      <div class="options"><button class="option"> <div><b>69元内</b><span>68票</span></div></button><button class="option active"><div><b>79元内</b><span>112票</span></div></button><button class="option"><div><b>99元内</b><span>39票</span></div></button><button class="option"><div><b>看直播优惠</b><span>17票</span></div></button></div>
      <div class="tip"><span>💡 本产品贡献计入产品榜，也会汇总到小队总榜。</span><button data-action="rules">规则说明 〉</button></div>
    </section>

    <section class="card rank">
      <div class="head"><h2>产品贡献榜 TOP5</h2><button data-action="full-rank">查看完整榜单 〉</button></div>
      <div class="rank-list">{rank_html}</div>
      <div class="my-rank"><span>我的排名：第 <b>12</b> 名</span><span>我的贡献：<b>36</b> 分 〉</span></div>
    </section>

    <section class="card feedback">
      <div class="head"><h2>提交真实反馈 <span>（为大家提供真实参考）</span></h2><button class="cert-link" data-action="cert">完成可领取证书 🏅</button></div>
      <div class="field"><img src="product-assets/icons/calendar.svg" alt=""><b>用了多久 <i>*</i></b><span>请选择使用时长 〉</span></div>
      <div class="field"><img src="product-assets/icons/good.svg" alt=""><b>喜欢哪里 <i>*</i></b><span>说说你最喜欢的优点 〉</span></div>
      <div class="field"><img src="product-assets/icons/neutral.svg" alt=""><b>不满意哪里</b><span>说说可以改进的地方 〉</span></div>
      <div class="field"><img src="product-assets/icons/image.svg" alt=""><b>购物截图（选填）</b><span>上传后更容易通过认证</span><button class="upload" data-action="upload">去上传</button></div>
    </section>

    <section class="cert-banner">
      <img class="bg" src="product-assets/images/certificate-banner.png" alt="">
      <div class="cert-copy"><small>完成真实反馈可领取</small><h2>真实体验官证书</h2><p>为认真分享的你，颁发专属证书</p></div>
    </section>
  </main>
  <nav class="bottom">
    <a class="nav" href="index.html"><img src="product-assets/icons/home.svg" alt="">首页</a>
    <a class="nav" href="team.html"><img src="product-assets/icons/team.svg" alt="">小队</a>
    <a class="nav active" href="product.html"><img src="product-assets/icons/bag.svg" alt="">产品</a>
    <a class="nav" href="{MINE.as_posix()}"><img src="product-assets/icons/mine.svg" alt="">我的</a>
  </nav>
  <div class="toast" id="toast"></div>
  <script>
    const toast = document.getElementById('toast');
    function showToast(text) {{ toast.textContent = text; toast.classList.add('show'); clearTimeout(window.__t); window.__t = setTimeout(() => toast.classList.remove('show'), 1500); }}
    document.addEventListener('click', (e) => {{
      const btn = e.target.closest('[data-action], .option');
      if (!btn) return;
      if (btn.classList.contains('option')) {{ document.querySelectorAll('.option').forEach(x => x.classList.remove('active')); btn.classList.add('active'); showToast('已记录价格选择'); return; }}
      const map = {{ back:'返回上一页', want:'已加入想买', feedback:'去写真反馈', photo:'去上传实拍', rules:'查看规则说明', 'full-rank':'查看完整榜单', cert:'查看证书领取条件', upload:'去上传截图' }};
      showToast(map[btn.dataset.action] || '已点击');
    }});
  </script>
</body>
</html>
"""

(ROOT / "product.html").write_text(html, encoding="utf-8")
(ASSETS / "asset-manifest.txt").write_text(
    "\n".join(
        ["reference-03-product.png"]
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

print("product html:", ROOT / "product.html")
print("assets:", ASSETS)
print("zip:", zip_path, zip_path.stat().st_size)
