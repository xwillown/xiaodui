from pathlib import Path
import shutil
import zipfile

import clr

clr.AddReference("System.Drawing")
from System.Drawing import Bitmap, Rectangle  # noqa: E402
from System.Drawing.Imaging import ImageFormat  # noqa: E402


BASE = Path(__file__).resolve().parents[1]
REF = BASE / "outputs/kanzhong-complete-original-design-pngs/20-submit-success.png"
ROOT = BASE / "outputs/kanzhong-standard-mobile-suite"
ASSETS = ROOT / "submit-success-assets"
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

shutil.copy2(REF, ASSETS / "reference-20-submit-success.png")

image_crops = {
    "success-medal.png": (260, 112, 340, 320),
    "notice-art.png": (620, 1664, 160, 100),
}
for name, box in image_crops.items():
    crop_png(REF, IMG_DIR / name, box)

icons = {
    "bag-star.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><defs><linearGradient id="g" x1="0" x2="1"><stop stop-color="#ffb237"/><stop offset="1" stop-color="#ff7e20"/></linearGradient></defs><rect x="14" y="20" width="36" height="34" rx="7" fill="url(#g)"/><path d="M23 22c0-8 4-13 9-13s9 5 9 13" fill="none" stroke="#ff9a23" stroke-width="6" stroke-linecap="round"/><path d="m32 30 4 8 8 1-6 6 2 8-8-4-8 4 2-8-6-6 8-1 4-8Z" fill="#fff"/></svg>',
    "message.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><defs><linearGradient id="g" x1="0" x2="1"><stop stop-color="#95d75d"/><stop offset="1" stop-color="#63b848"/></linearGradient></defs><circle cx="32" cy="32" r="27" fill="url(#g)"/><path d="M20 22h24v18H28l-8 7V22Z" fill="#fff"/><path d="M27 29h13M27 35h9" stroke="#75c957" stroke-width="3" stroke-linecap="round"/></svg>',
    "purple-badge.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 92 92"><defs><linearGradient id="p" x1="0" x2="1"><stop stop-color="#9b79ff"/><stop offset="1" stop-color="#6b43c7"/></linearGradient></defs><path d="M46 5 74 17v25c0 20-13 32-28 41-15-9-28-21-28-41V17L46 5Z" fill="url(#p)"/><path d="M23 66 15 88l20-9M69 66l8 22-20-9" fill="#7b52dd"/><circle cx="46" cy="38" r="12" fill="#fff" opacity=".9"/><path d="M25 62c4-13 11-19 21-19s17 6 21 19" fill="#fff" opacity=".9"/></svg>',
    "chart.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><defs><linearGradient id="g" x1="0" x2="1"><stop stop-color="#ffc045"/><stop offset="1" stop-color="#ff8e24"/></linearGradient></defs><circle cx="32" cy="32" r="27" fill="url(#g)"/><path d="M21 42V28M32 42V20M43 42V34" stroke="#fff" stroke-width="6" stroke-linecap="round"/></svg>',
    "product.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><defs><linearGradient id="g" x1="0" x2="1"><stop stop-color="#ff7768"/><stop offset="1" stop-color="#ef383c"/></linearGradient></defs><circle cx="32" cy="32" r="27" fill="url(#g)"/><rect x="20" y="23" width="24" height="23" rx="4" fill="#fff"/><path d="M25 24c0-6 3-10 7-10s7 4 7 10" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round"/><path d="m32 31 4 6 7 1-5 5 1 7-7-3-7 3 1-7-5-5 7-1 4-6Z" fill="#ef4b42"/></svg>',
    "team.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><defs><linearGradient id="g" x1="0" x2="1"><stop stop-color="#ffc348"/><stop offset="1" stop-color="#ff9c25"/></linearGradient></defs><circle cx="32" cy="32" r="27" fill="url(#g)"/><circle cx="25" cy="25" r="7" fill="#fff"/><circle cx="40" cy="26" r="6" fill="#fff"/><path d="M13 48c3-11 9-17 19-17s16 6 19 17" fill="#fff"/></svg>',
    "bell.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><defs><linearGradient id="g" x1="0" x2="1"><stop stop-color="#ffd98c"/><stop offset="1" stop-color="#f3b750"/></linearGradient></defs><circle cx="32" cy="32" r="27" fill="url(#g)"/><path d="M22 42V29c0-7 4-12 10-12s10 5 10 12v13l5 6H17l5-6Z" fill="#fff"/><path d="M28 50c1 4 7 4 8 0" stroke="#fff" stroke-width="5" stroke-linecap="round"/></svg>',
    "arrow.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 34 34" fill="none" stroke="#7f7773" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="m13 8 9 9-9 9"/></svg>',
    "spark.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42"><path d="M21 2c3 10 9 16 19 19-10 3-16 9-19 19-3-10-9-16-19-19C12 18 18 12 21 2Z" fill="#f7bd67"/></svg>',
}
for name, text in icons.items():
    (ICON_DIR / name).write_text(text, encoding="utf-8")


actions = [
    ("chart.svg", "查看我的贡献", "看看我的贡献和排名", "leaderboard.html"),
    ("product.svg", "继续参与产品", "看看还有哪些产品在征集", "products-list.html"),
    ("team.svg", "返回小队主页", "回到小队继续参与活动", "team.html"),
]

action_html = "\n".join(
    f"""<button class="action-row" data-href="{href}">
      <img src="submit-success-assets/icons/{icon}" alt="">
      <div><h3>{title}</h3><p>{desc}</p></div>
      <img class="arrow" src="submit-success-assets/icons/arrow.svg" alt="">
    </button>"""
    for icon, title, desc, href in actions
)

html = f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>提交成功 - 看中小队</title>
  <style>
    :root {{
      --red:#ef4b42;
      --brown:#35150f;
      --muted:#746b66;
      --line:#f0e1d8;
      --purple:#7e51d8;
    }}
    * {{ box-sizing:border-box; }}
    body {{
      margin:0;
      min-height:100vh;
      font-family:-apple-system,BlinkMacSystemFont,"PingFang SC","Microsoft YaHei",Arial,sans-serif;
      color:var(--brown);
      background:
        radial-gradient(circle at 50% 12%, rgba(255,239,198,.95), transparent 25%),
        radial-gradient(circle at 0% 23%, rgba(255,212,187,.7), transparent 20%),
        radial-gradient(circle at 100% 22%, rgba(255,211,181,.72), transparent 22%),
        linear-gradient(180deg,#fff9f2 0%,#fffefb 45%,#fff8f2 100%);
      overflow-x:hidden;
    }}
    button {{ border:0; background:none; padding:0; font:inherit; color:inherit; cursor:pointer; }}
    .phone {{ width:100%; max-width:852px; margin:0 auto; padding:72px 46px 36px; position:relative; overflow:hidden; }}
    .confetti span {{ position:absolute; display:block; border-radius:10px; opacity:.68; transform:rotate(var(--r)); background:var(--c); }}
    .confetti span:nth-child(1) {{ --c:#ff7b6d; --r:18deg; left:190px; top:90px; width:50px; height:18px; border-radius:0 0 30px 30px; }}
    .confetti span:nth-child(2) {{ --c:#ffd27a; --r:-22deg; left:84px; top:164px; width:44px; height:18px; border-radius:0 0 30px 30px; }}
    .confetti span:nth-child(3) {{ --c:#ffe0a2; --r:22deg; right:218px; top:54px; width:18px; height:34px; }}
    .confetti span:nth-child(4) {{ --c:#ffb1a5; --r:-28deg; right:110px; top:126px; width:22px; height:22px; }}
    .confetti span:nth-child(5) {{ --c:#ffd990; --r:22deg; right:174px; top:210px; width:24px; height:18px; }}
    .success-medal {{ width:350px; height:330px; object-fit:contain; display:block; margin:0 auto 30px; filter:drop-shadow(0 14px 24px rgba(198,116,34,.18)); -webkit-mask-image:radial-gradient(ellipse at center,#000 58%,rgba(0,0,0,.88) 72%,transparent 100%); mask-image:radial-gradient(ellipse at center,#000 58%,rgba(0,0,0,.88) 72%,transparent 100%); }}
    .headline {{ text-align:center; }}
    .headline h1 {{ margin:0; font-size:58px; font-weight:950; letter-spacing:0; }}
    .headline p {{ margin:20px 0 46px; color:#756a66; font-size:29px; }}
    .result-grid {{ display:grid; grid-template-columns:1fr 1fr; gap:18px; }}
    .result-card {{
      min-height:166px;
      border:1px solid #f1e1d7;
      border-radius:18px;
      background:rgba(255,255,255,.86);
      box-shadow:0 12px 30px rgba(109,56,30,.055);
      padding:28px 28px;
      display:grid;
      grid-template-columns:88px 1fr;
      gap:22px;
      align-items:center;
    }}
    .result-card.green {{ background:linear-gradient(110deg,#f8fff5,#fffefa); }}
    .result-card img {{ width:72px; height:72px; }}
    .result-card h2 {{ margin:0 0 10px; font-size:31px; font-weight:950; }}
    .result-card strong {{ display:block; color:#e26722; font-size:26px; font-weight:600; }}
    .result-card.green strong {{ color:#e05d24; }}
    .result-card p {{ grid-column:1 / -1; margin:4px 0 0 110px; color:#8b817c; font-size:24px; }}
    .certificate {{
      margin-top:36px;
      border:1px solid #eadcf4;
      border-radius:16px;
      background:rgba(255,255,255,.92);
      min-height:174px;
      display:grid;
      grid-template-columns:160px minmax(0,1fr) 42px;
      gap:18px;
      align-items:center;
      padding:24px 28px;
      box-shadow:0 10px 26px rgba(107,67,199,.05);
    }}
    .certificate > img:first-child {{ width:126px; height:126px; }}
    .certificate h2 {{ margin:0 0 12px; font-size:34px; color:var(--purple); font-weight:950; }}
    .cert-progress {{ display:flex; align-items:center; gap:16px; margin-bottom:10px; }}
    .cert-progress b {{ color:var(--purple); font-size:40px; }}
    .bar {{ width:350px; max-width:100%; height:17px; border-radius:999px; background:#e8e3e2; overflow:hidden; }}
    .bar i {{ display:block; width:66%; height:100%; border-radius:999px; background:linear-gradient(90deg,#8c52d9,#9157d8); }}
    .certificate p {{ margin:0; color:#2e211d; font-size:24px; }}
    .section-kicker {{ margin:52px 0 24px; display:flex; align-items:center; justify-content:center; gap:16px; color:#53332a; font-size:34px; font-weight:900; }}
    .section-kicker img {{ width:26px; height:26px; }}
    .actions {{
      border:1px solid #efe0d7;
      border-radius:20px;
      background:rgba(255,255,255,.95);
      box-shadow:0 12px 32px rgba(93,52,29,.06);
      padding:8px 28px;
    }}
    .action-row {{ width:100%; min-height:130px; display:grid; grid-template-columns:82px minmax(0,1fr) 34px; gap:22px; align-items:center; text-align:left; border-bottom:1px solid #eee2dc; }}
    .action-row:last-child {{ border-bottom:0; }}
    .action-row > img:first-child {{ width:72px; height:72px; }}
    .action-row h3 {{ margin:0 0 10px; font-size:31px; font-weight:950; }}
    .action-row p {{ margin:0; color:#786f6a; font-size:24px; }}
    .arrow {{ width:34px; height:34px; }}
    .notice {{
      margin-top:48px;
      min-height:130px;
      border-radius:18px;
      background:linear-gradient(105deg,#fff0db,#fff8ee);
      display:grid;
      grid-template-columns:92px 1fr 174px;
      gap:22px;
      align-items:center;
      padding:20px 28px;
      overflow:hidden;
    }}
    .notice .bell {{ width:72px; height:72px; }}
    .notice h3 {{ margin:0 0 10px; font-size:30px; font-weight:950; }}
    .notice p {{ margin:0; color:#766c68; font-size:23px; }}
    .notice-art {{ width:160px; height:100px; object-fit:contain; }}
    .toast {{ position:fixed; left:50%; bottom:28px; transform:translateX(-50%) translateY(20px); opacity:0; pointer-events:none; transition:.25s ease; background:rgba(48,21,17,.9); color:#fff; padding:12px 22px; border-radius:999px; font-size:17px; z-index:20; white-space:nowrap; }}
    .toast.show {{ opacity:1; transform:translateX(-50%) translateY(0); }}
    @media (max-width:680px) {{
      .phone {{ width:100vw; max-width:100vw; padding:42px 18px 30px; }}
      .success-medal {{ width:230px; height:216px; margin-bottom:18px; }}
      .headline h1 {{ font-size:40px; }}
      .headline p {{ font-size:20px; margin-bottom:30px; }}
      .result-grid {{ grid-template-columns:1fr; }}
      .result-card {{ min-height:132px; grid-template-columns:68px 1fr; padding:20px; gap:16px; }}
      .result-card img {{ width:58px; height:58px; }}
      .result-card h2 {{ font-size:25px; }}
      .result-card strong {{ font-size:21px; }}
      .result-card p {{ margin-left:84px; font-size:17px; }}
      .certificate {{ grid-template-columns:90px minmax(0,1fr) 28px; padding:18px; min-height:130px; }}
      .certificate > img:first-child {{ width:78px; height:78px; }}
      .certificate h2 {{ font-size:24px; }}
      .cert-progress b {{ font-size:28px; }}
      .bar {{ height:12px; }}
      .certificate p {{ font-size:16px; }}
      .section-kicker {{ margin:34px 0 18px; font-size:25px; }}
      .actions {{ padding:4px 18px; }}
      .action-row {{ min-height:102px; grid-template-columns:62px minmax(0,1fr) 28px; gap:14px; }}
      .action-row > img:first-child {{ width:56px; height:56px; }}
      .action-row h3 {{ font-size:24px; }}
      .action-row p {{ font-size:17px; }}
      .notice {{ grid-template-columns:64px minmax(0,1fr); padding:18px; min-height:110px; }}
      .notice .bell {{ width:56px; height:56px; }}
      .notice h3 {{ font-size:22px; }}
      .notice p {{ font-size:16px; }}
      .notice-art {{ display:none; }}
    }}
  </style>
</head>
<body>
  <main class="phone">
    <div class="confetti" aria-hidden="true"><span></span><span></span><span></span><span></span><span></span></div>
    <img class="success-medal" src="submit-success-assets/images/success-medal.png" alt="提交成功">
    <section class="headline">
      <h1>提交成功</h1>
      <p>已提交给小凤小队队长确认</p>
    </section>

    <section class="result-grid">
      <div class="result-card">
        <img src="submit-success-assets/icons/bag-star.svg" alt="">
        <div><h2>推荐产品</h2><strong>已进入待确认</strong></div>
        <p>队长确认后将加入产品库</p>
      </div>
      <div class="result-card green">
        <img src="submit-success-assets/icons/message.svg" alt="">
        <div><h2>真实反馈</h2><strong>已增加 +20 贡献</strong></div>
        <p>感谢你的真实分享</p>
      </div>
    </section>

    <button class="certificate" data-href="certificate.html">
      <img src="submit-success-assets/icons/purple-badge.svg" alt="">
      <div>
        <h2>真实体验官证书</h2>
        <div class="cert-progress"><b>2/3</b><div class="bar"><i></i></div></div>
        <p>再完成 1 条真实反馈即可申请</p>
      </div>
      <img class="arrow" src="submit-success-assets/icons/arrow.svg" alt="">
    </button>

    <div class="section-kicker"><img src="submit-success-assets/icons/spark.svg" alt="">接下来你可以<img src="submit-success-assets/icons/spark.svg" alt=""></div>
    <section class="actions">
      {action_html}
    </section>

    <section class="notice">
      <img class="bell" src="submit-success-assets/icons/bell.svg" alt="">
      <div><h3>队长确认后，你会收到通知</h3><p>请留意站内消息和系统通知哦~</p></div>
      <img class="notice-art" src="submit-success-assets/images/notice-art.png" alt="">
    </section>
  </main>
  <div class="toast" id="toast">已打开</div>
  <script>
    const toast = document.getElementById('toast');
    function showToast(text) {{
      toast.textContent = text;
      toast.classList.add('show');
      clearTimeout(window.__toastTimer);
      window.__toastTimer = setTimeout(() => toast.classList.remove('show'), 1400);
    }}
    document.addEventListener('click', event => {{
      const target = event.target.closest('[data-href]');
      if (!target) return;
      location.href = target.dataset.href;
    }});
  </script>
</body>
</html>
"""

(ROOT / "submit-success.html").write_text(html, encoding="utf-8")

for page_name in ("recommend-product.html", "feedback.html"):
    page = ROOT / page_name
    if not page.exists():
        continue
    text = page.read_text(encoding="utf-8")
    hook = "if(e.target.closest('[data-action=\"submit\"]')){location.href='submit-success.html';return}"
    if hook not in text:
        text = text.replace(
            "document.addEventListener('click',e=>{",
            f"document.addEventListener('click',e=>{{{hook};",
            1,
        )
    page.write_text(text, encoding="utf-8")

zip_path = BASE / "outputs/kanzhong-standard-mobile-suite.zip"
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
    for path in ROOT.rglob("*"):
        if path.is_file():
            zf.write(path, path.relative_to(ROOT.parent))

print(ROOT / "submit-success.html")
print(ASSETS)
