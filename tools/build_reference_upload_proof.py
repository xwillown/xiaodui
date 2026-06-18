from pathlib import Path
import shutil
import zipfile

import clr

clr.AddReference("System.Drawing")
from System.Drawing import Bitmap, Rectangle  # noqa: E402
from System.Drawing.Imaging import ImageFormat  # noqa: E402


BASE = Path(__file__).resolve().parents[1]
REF = BASE / "outputs/kanzhong-complete-original-design-pngs/21-upload-proof.png"
ROOT = BASE / "outputs/kanzhong-standard-mobile-suite"
ASSETS = ROOT / "upload-proof-assets"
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

shutil.copy2(REF, ASSETS / "reference-21-upload-proof.png")

image_crops = {
    "product-main.png": (50, 132, 168, 178),
    "bonus-gift.png": (694, 250, 120, 82),
    "avatar-strip.png": (242, 247, 182, 40),
    "upload-thumb-1.png": (525, 689, 72, 80),
    "upload-thumb-2.png": (610, 689, 72, 80),
    "upload-thumb-3.png": (693, 689, 72, 80),
    "sample-package.png": (60, 862, 176, 120),
    "sample-detail.png": (260, 862, 176, 120),
    "sample-use.png": (477, 862, 176, 120),
    "receipt-thumb.png": (525, 1381, 150, 86),
    "privacy-art.png": (677, 1582, 120, 98),
}
for name, box in image_crops.items():
    crop_png(REF, IMG_DIR / name, box)

icons = {
    "back.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40" fill="none" stroke="#2b100d" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><path d="M25 8 13 20l12 12"/></svg>',
    "info.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40" fill="none" stroke="#35150f" stroke-width="2.8"><circle cx="20" cy="20" r="15"/><path d="M20 18v10" stroke-linecap="round"/><circle cx="20" cy="12" r="2" fill="#35150f"/></svg>',
    "people.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42" fill="none" stroke="#6b625d" stroke-width="2.4" stroke-linecap="round"><circle cx="17" cy="16" r="6"/><path d="M5 35c2-9 7-14 14-14s12 5 14 14"/><circle cx="30" cy="18" r="4"/><path d="M30 24c5 1 8 5 9 11"/></svg>',
    "camera.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 72 72"><defs><linearGradient id="g" x1="0" x2="1"><stop stop-color="#ff756d"/><stop offset="1" stop-color="#ef3f3c"/></linearGradient></defs><rect x="16" y="24" width="40" height="30" rx="8" fill="url(#g)"/><path d="M26 24l5-8h10l5 8" fill="url(#g)"/><circle cx="36" cy="39" r="9" fill="#fff"/><circle cx="36" cy="39" r="5" fill="#ef514b"/></svg>',
    "check.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42"><circle cx="21" cy="21" r="17" fill="#45b746"/><path d="m13 21 5 6 11-14" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "dot.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20"><circle cx="10" cy="10" r="7" fill="#c9c9c9"/></svg>',
    "arrow.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 34 34" fill="none" stroke="#8a817d" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="m13 8 9 9-9 9"/></svg>',
    "shield.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 54 54" fill="none" stroke="#65605d" stroke-width="2.8" stroke-linejoin="round"><path d="M27 6 44 13v14c0 12-8 19-17 24-9-5-17-12-17-24V13l17-7Z"/><path d="m19 27 5 5 11-14" stroke-linecap="round"/></svg>',
    "shield-gold.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 84 84"><defs><linearGradient id="g" x1="0" x2="1"><stop stop-color="#ffc462"/><stop offset="1" stop-color="#d98920"/></linearGradient></defs><path d="M42 6 68 17v23c0 18-12 30-26 38-14-8-26-20-26-38V17L42 6Z" fill="url(#g)"/><path d="M42 20 58 27v15c0 11-7 19-16 24-9-5-16-13-16-24V27l16-7Z" fill="#fff1cf" opacity=".7"/><path d="M33 42V34c0-6 4-10 9-10s9 4 9 10v8" fill="none" stroke="#b77422" stroke-width="5" stroke-linecap="round"/><rect x="30" y="39" width="24" height="19" rx="5" fill="#b77422"/></svg>',
    "light.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42" fill="none" stroke="#f39a1f" stroke-width="2.8" stroke-linecap="round"><path d="M13 18a8 8 0 1 1 16 0c0 5-5 6-5 11h-6c0-5-5-6-5-11Z"/><path d="M18 34h6M19 39h4M21 3v5M7 10l4 4M35 10l-4 4"/></svg>',
    "upload.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 54 54"><path d="M13 37c-6 0-10-4-10-10s5-10 11-9C17 10 23 6 31 7c10 1 16 9 16 18 4 1 7 4 7 9 0 6-4 10-11 10H13Z" fill="#fff"/><path d="M27 36V19M19 27l8-8 8 8" fill="none" stroke="#ef463f" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>',
}
for name, text in icons.items():
    (ICON_DIR / name).write_text(text, encoding="utf-8")


samples = [
    ("sample-package.png", "整体包装"),
    ("sample-detail.png", "产品细节"),
    ("sample-use.png", "使用场景"),
]


def sample_html():
    return "\n".join(
        f'<div class="sample"><div><img src="upload-proof-assets/images/{img}" alt=""><img class="ok" src="upload-proof-assets/icons/check.svg" alt=""></div><span>{label}</span></div>'
        for img, label in samples
    )


html = f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>上传资料 - 看中小队</title>
  <style>
    :root {{
      --red:#ef4b42;
      --brown:#35150f;
      --muted:#746b66;
      --line:#f0e1d8;
      --soft:#fff8f4;
    }}
    * {{ box-sizing:border-box; }}
    body {{
      margin:0;
      min-height:100vh;
      color:var(--brown);
      background:linear-gradient(180deg,#fffaf6 0%,#fffefd 45%,#fff8f2 100%);
      font-family:-apple-system,BlinkMacSystemFont,"PingFang SC","Microsoft YaHei",Arial,sans-serif;
      overflow-x:hidden;
    }}
    button,input {{ font:inherit; color:inherit; }}
    button {{ border:0; background:none; padding:0; cursor:pointer; }}
    .phone {{ width:100%; max-width:852px; margin:0 auto; padding:34px 30px 32px; }}
    .topbar {{ display:grid; grid-template-columns:56px 1fr auto; align-items:center; min-height:62px; gap:14px; }}
    .back {{ width:48px; height:48px; display:grid; place-items:center; }}
    .back img {{ width:38px; height:38px; }}
    h1 {{ margin:0; text-align:center; font-size:38px; font-weight:950; }}
    .help {{ height:52px; min-width:144px; border-radius:999px; background:#f6eee9; display:flex; align-items:center; justify-content:center; gap:8px; font-size:22px; font-weight:800; }}
    .help img {{ width:28px; height:28px; }}
    .product-card {{
      margin-top:18px;
      min-height:210px;
      border:1px solid #f1e0d7;
      border-radius:20px;
      background:rgba(255,255,255,.95);
      box-shadow:0 12px 30px rgba(93,52,29,.06);
      padding:18px;
      display:grid;
      grid-template-columns:174px minmax(0,1fr) 210px;
      gap:18px;
      align-items:center;
    }}
    .product-img {{ width:168px; height:178px; border-radius:12px; object-fit:cover; }}
    .product-info h2 {{ margin:0 0 18px; font-size:29px; font-weight:950; white-space:nowrap; overflow:hidden; text-overflow:ellipsis; }}
    .product-info p {{ margin:0 0 18px; color:#5f5551; font-size:23px; }}
    .participants {{ display:flex; align-items:center; gap:14px; color:#5f5551; font-size:21px; }}
    .participants .faces {{ width:182px; height:40px; object-fit:contain; }}
    .participants .people {{ width:28px; height:28px; }}
    .bonus {{ height:110px; border-radius:16px; background:linear-gradient(100deg,#fff0d9,#fff7eb); display:grid; grid-template-columns:minmax(0,1fr) 54px; gap:6px; align-items:center; padding:16px 12px; color:#b66521; overflow:hidden; }}
    .bonus label {{ display:block; font-size:16px; margin-bottom:8px; white-space:nowrap; }}
    .bonus b {{ color:var(--red); font-size:36px; line-height:1; white-space:nowrap; }}
    .bonus img {{ width:54px; height:44px; object-fit:contain; }}
    .proof-card {{
      margin-top:22px;
      border-radius:20px;
      border:1px solid #f0e1d8;
      background:rgba(255,255,255,.95);
      box-shadow:0 12px 30px rgba(93,52,29,.055);
      padding:28px;
    }}
    .proof-head {{ display:grid; grid-template-columns:42px minmax(0,1fr) auto; gap:12px; align-items:start; }}
    .num {{ width:34px; height:34px; border-radius:50%; color:#fff; background:var(--red); display:grid; place-items:center; font-size:21px; font-weight:900; margin-top:4px; }}
    .proof-title h2 {{ margin:0 0 10px; font-size:31px; font-weight:950; display:flex; align-items:center; gap:10px; }}
    .tag {{ height:32px; padding:0 10px; border:1px solid #ffaea5; color:var(--red); border-radius:8px; display:inline-flex; align-items:center; font-size:18px; font-weight:500; }}
    .proof-title p {{ margin:0; color:#746b66; font-size:22px; }}
    .points {{ height:58px; min-width:170px; border-radius:999px; background:#fff0ee; display:flex; align-items:center; justify-content:center; color:var(--red); font-size:29px; font-weight:950; }}
    .proof-body {{ margin-top:22px; display:grid; grid-template-columns:1.18fr .88fr; gap:16px; align-items:stretch; }}
    .dropzone {{
      height:330px;
      border:2px dashed #ffb5aa;
      border-radius:14px;
      background:linear-gradient(180deg,#fffaf8,#fff);
      display:flex;
      flex-direction:column;
      align-items:center;
      justify-content:center;
      text-align:center;
    }}
    .dropzone .camera-wrap {{ width:110px; height:110px; border-radius:50%; background:#fff0ec; display:grid; place-items:center; margin-bottom:28px; }}
    .dropzone img {{ width:72px; height:72px; }}
    .dropzone b {{ font-size:25px; margin-bottom:18px; }}
    .dropzone span {{ color:#746b66; font-size:20px; }}
    .status {{ min-height:330px; border-radius:18px; background:linear-gradient(130deg,#fff,#fff8f6); padding:28px; }}
    .status-line {{ display:flex; gap:10px; align-items:flex-start; padding-bottom:24px; border-bottom:1px dashed #f0d0c7; margin-bottom:24px; }}
    .status-line img {{ width:22px; height:22px; margin-top:5px; }}
    .status-line b {{ display:block; font-size:23px; font-weight:500; margin-bottom:8px; }}
    .status-line span {{ color:#7d746f; font-size:18px; }}
    .thumbs {{ display:flex; align-items:center; gap:8px; margin-top:12px; }}
    .thumbs img:not(.arrow) {{ width:72px; height:80px; border-radius:8px; object-fit:cover; }}
    .thumbs .receipt {{ width:150px !important; height:86px !important; object-fit:cover; }}
    .thumbs .arrow {{ width:28px; height:28px; margin-left:auto; }}
    .sample-title {{ margin:26px 0 14px; font-size:23px; }}
    .samples {{ display:grid; grid-template-columns:repeat(3,1fr); gap:24px; }}
    .sample {{ text-align:center; }}
    .sample div {{ position:relative; border-radius:8px; overflow:hidden; }}
    .sample img:first-child {{ width:100%; aspect-ratio:1.48; object-fit:cover; display:block; }}
    .sample .ok {{ position:absolute; right:0; top:0; width:28px; height:28px; }}
    .sample span {{ display:block; margin-top:10px; color:#5b514d; font-size:19px; }}
    .tip {{ margin-top:20px; display:flex; align-items:center; gap:8px; color:#9a4c2b; font-size:20px; }}
    .tip img {{ width:26px; height:26px; }}
    .privacy-note {{ margin-top:20px; display:flex; align-items:center; gap:10px; color:#77706b; font-size:20px; }}
    .privacy-note img {{ width:28px; height:28px; }}
    .privacy-card {{ margin-top:22px; min-height:130px; border:1px solid #f0d4bf; border-radius:18px; background:linear-gradient(100deg,#fff4e7,#fff9f1); padding:22px 26px; display:grid; grid-template-columns:94px minmax(0,1fr) 134px; gap:18px; align-items:center; }}
    .privacy-card img:first-child {{ width:76px; height:76px; }}
    .privacy-card h2 {{ margin:0 0 8px; font-size:29px; font-weight:950; }}
    .privacy-card p {{ margin:0; color:#5f5551; font-size:22px; line-height:1.45; }}
    .privacy-art {{ width:120px; height:98px; object-fit:contain; }}
    .submit {{ width:100%; height:76px; margin-top:24px; border-radius:999px; color:#fff; background:linear-gradient(135deg,#ff5f59,#ef2528); display:flex; align-items:center; justify-content:center; gap:14px; font-size:32px; font-weight:950; box-shadow:0 16px 30px rgba(239,79,82,.18); }}
    .submit img {{ width:42px; height:42px; }}
    .bottom-tip {{ margin-top:18px; display:flex; align-items:center; justify-content:center; gap:8px; color:#a05d29; font-size:20px; }}
    .bottom-tip img {{ width:26px; height:26px; }}
    .toast {{ position:fixed; left:50%; bottom:28px; transform:translateX(-50%) translateY(20px); opacity:0; pointer-events:none; transition:.25s ease; background:rgba(48,21,17,.9); color:#fff; padding:12px 22px; border-radius:999px; font-size:17px; z-index:20; white-space:nowrap; }}
    .toast.show {{ opacity:1; transform:translateX(-50%) translateY(0); }}
    @media (max-width:680px) {{
      .phone {{ width:100vw; max-width:100vw; padding:24px 16px 30px; overflow:hidden; }}
      .topbar {{ grid-template-columns:42px minmax(0,1fr) 104px; }}
      h1 {{ font-size:28px; }}
      .help {{ min-width:0; height:42px; font-size:16px; gap:4px; }}
      .help img {{ width:22px; height:22px; }}
      .product-card {{ grid-template-columns:104px minmax(0,1fr); gap:12px; padding:16px; }}
      .product-img {{ width:100px; height:108px; }}
      .product-info h2 {{ font-size:20px; }}
      .product-info p,.participants {{ font-size:15px; }}
      .participants .faces {{ width:120px; }}
      .bonus {{ grid-column:1 / -1; height:82px; }}
      .bonus b {{ font-size:32px; }}
      .proof-card {{ padding:18px; }}
      .proof-head {{ grid-template-columns:34px minmax(0,1fr); }}
      .points {{ grid-column:2; justify-self:start; height:42px; min-width:130px; font-size:21px; margin-top:10px; }}
      .proof-title h2 {{ font-size:25px; flex-wrap:wrap; }}
      .proof-title p {{ font-size:17px; }}
      .proof-body {{ grid-template-columns:1fr; }}
      .dropzone {{ height:220px; }}
      .dropzone .camera-wrap {{ width:80px; height:80px; margin-bottom:18px; }}
      .dropzone img {{ width:54px; height:54px; }}
      .dropzone b {{ font-size:20px; }}
      .dropzone span {{ font-size:16px; }}
      .status {{ min-height:0; padding:18px; }}
      .samples {{ gap:10px; }}
      .sample span,.tip,.privacy-note {{ font-size:15px; }}
      .privacy-card {{ grid-template-columns:70px minmax(0,1fr); padding:18px; }}
      .privacy-card img:first-child {{ width:60px; height:60px; }}
      .privacy-card h2 {{ font-size:24px; }}
      .privacy-card p {{ font-size:16px; }}
      .privacy-art {{ display:none; }}
      .submit {{ height:68px; font-size:25px; }}
      .bottom-tip {{ font-size:15px; }}
    }}
  </style>
</head>
<body>
  <main class="phone">
    <header class="topbar">
      <button class="back" data-action="back"><img src="upload-proof-assets/icons/back.svg" alt="返回"></button>
      <h1>上传资料</h1>
      <button class="help" data-action="help"><img src="upload-proof-assets/icons/info.svg" alt="">上传说明</button>
    </header>

    <section class="product-card">
      <img class="product-img" src="upload-proof-assets/images/product-main.png" alt="">
      <div class="product-info">
        <h2>小凤小队 · 氨基酸柔顺洗发水套装</h2>
        <p>温和清洁 · 柔顺蓬松不毛躁</p>
        <div class="participants"><img class="faces" src="upload-proof-assets/images/avatar-strip.png" alt=""><img class="people" src="upload-proof-assets/icons/people.svg" alt="">236人参与</div>
      </div>
      <div class="bonus"><div><label>本产品榜奖金池</label><b>￥1,000</b></div><img src="upload-proof-assets/images/bonus-gift.png" alt=""></div>
    </section>

    <section class="proof-card">
      <div class="proof-head">
        <span class="num">1</span>
        <div class="proof-title"><h2>产品实拍 <span class="tag">必填</span><span class="tag">推荐</span></h2><p>拍下你正在使用的产品照片</p></div>
        <div class="points">+10 贡献值</div>
      </div>
      <div class="proof-body">
        <button class="dropzone" data-action="upload-product"><span class="camera-wrap"><img src="upload-proof-assets/icons/camera.svg" alt=""></span><b>点击上传产品实拍</b><span>支持 JPG / PNG，最多 6 张</span></button>
        <div class="status">
          <div class="status-line"><img src="upload-proof-assets/icons/dot.svg" alt=""><div><b>未上传</b><span>请上传产品实拍</span></div></div>
          <div class="status-line"><img src="upload-proof-assets/icons/check.svg" alt=""><div><b>已上传</b><span>共 3 张</span><div class="thumbs"><img src="upload-proof-assets/images/upload-thumb-1.png" alt=""><img src="upload-proof-assets/images/upload-thumb-2.png" alt=""><img src="upload-proof-assets/images/upload-thumb-3.png" alt=""><img class="arrow" src="upload-proof-assets/icons/arrow.svg" alt=""></div></div></div>
        </div>
      </div>
      <div class="sample-title">示例参考</div>
      <div class="samples">{sample_html()}</div>
      <div class="tip"><img src="upload-proof-assets/icons/light.svg" alt="">真实清晰的实拍，更有助于队长审核和获得认可哦~</div>
    </section>

    <section class="proof-card">
      <div class="proof-head">
        <span class="num">2</span>
        <div class="proof-title"><h2>购物截图 <small>（选填）</small><span class="tag">选填</span></h2><p>上传后更容易通过认证</p></div>
        <div class="points">+10 贡献值</div>
      </div>
      <div class="proof-body">
        <button class="dropzone" data-action="upload-receipt"><span class="camera-wrap"><img src="upload-proof-assets/icons/camera.svg" alt=""></span><b>点击上传购物截图</b><span>支持 JPG / PNG，最多 6 张</span></button>
        <div class="status">
          <div class="status-line"><img src="upload-proof-assets/icons/dot.svg" alt=""><div><b>未上传</b><span>请上传购物截图</span></div></div>
          <div class="status-line"><img src="upload-proof-assets/icons/check.svg" alt=""><div><b>已上传</b><span>共 1 张</span><div class="thumbs"><img class="receipt" src="upload-proof-assets/images/receipt-thumb.png" alt=""><img class="arrow" src="upload-proof-assets/icons/arrow.svg" alt=""></div></div></div>
        </div>
      </div>
      <div class="privacy-note"><img src="upload-proof-assets/icons/shield.svg" alt="">可遮挡姓名、手机号、地址等隐私信息</div>
    </section>

    <section class="privacy-card">
      <img src="upload-proof-assets/icons/shield-gold.svg" alt="">
      <div><h2>隐私保护</h2><p>你的隐私我们会严格保护，可遮挡姓名、手机号、地址，只用于队长确认真实使用。</p></div>
      <img class="privacy-art" src="upload-proof-assets/images/privacy-art.png" alt="">
    </section>

    <button class="submit" data-action="save"><img src="upload-proof-assets/icons/upload.svg" alt="">保存上传</button>
    <div class="bottom-tip"><img src="upload-proof-assets/icons/light.svg" alt="">上传资料可获得贡献值，助力成绩和证书进度哦~</div>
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
    document.addEventListener('click', event => {{
      if (event.target.closest('[data-action="back"]')) {{ history.length > 1 ? history.back() : location.href = 'feedback.html'; return; }}
      if (event.target.closest('[data-action="help"]')) {{ showToast('展示上传说明'); return; }}
      if (event.target.closest('[data-action="upload-product"]')) {{ showToast('选择产品实拍图片'); return; }}
      if (event.target.closest('[data-action="upload-receipt"]')) {{ showToast('选择购物截图'); return; }}
      if (event.target.closest('[data-action="save"]')) {{ location.href = 'submit-success.html'; return; }}
    }});
  </script>
</body>
</html>
"""

(ROOT / "upload-proof.html").write_text(html, encoding="utf-8")

for page_name in ("feedback.html", "product.html"):
    page = ROOT / page_name
    if not page.exists():
        continue
    text = page.read_text(encoding="utf-8")
    if page_name == "feedback.html":
        hook = "if(e.target.closest('[data-action=\"photo\"]')||e.target.closest('[data-action=\"receipt\"]')){location.href='upload-proof.html';return}"
        if hook not in text:
            text = text.replace(
                "document.addEventListener('click',e=>{",
                f"document.addEventListener('click',e=>{{{hook};",
                1,
            )
    else:
        hook = "if(e.target.closest('[data-action=\"photo\"]')||e.target.closest('[data-action=\"upload\"]')){location.href='upload-proof.html';return}"
        if hook not in text:
            text = text.replace(
                "document.addEventListener('click', (e) => {",
                f"document.addEventListener('click', (e) => {{ {hook};",
                1,
            )
    page.write_text(text, encoding="utf-8")

zip_path = BASE / "outputs/kanzhong-standard-mobile-suite.zip"
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
    for path in ROOT.rglob("*"):
        if path.is_file():
            zf.write(path, path.relative_to(ROOT.parent))

print(ROOT / "upload-proof.html")
print(ASSETS)
