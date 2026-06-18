from pathlib import Path
import shutil
import zipfile

import clr

clr.AddReference("System.Drawing")
from System.Drawing import Bitmap, Rectangle  # noqa: E402
from System.Drawing.Imaging import ImageFormat  # noqa: E402


BASE = Path(__file__).resolve().parents[1]
REF = BASE / "outputs/kanzhong-complete-original-design-pngs/06-profile-setup.png"
ROOT = BASE / "outputs/kanzhong-standard-mobile-suite"
ASSETS = ROOT / "profile-assets"
IMG_DIR = ASSETS / "images"
ICON_DIR = ASSETS / "icons"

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


shutil.copy2(REF, ASSETS / "reference-06-profile-setup.png")

crop_png(REF, IMG_DIR / "avatar-large.png", (272, 337, 308, 308))
crop_png(REF, IMG_DIR / "gift-bg.png", (650, 325, 201, 250))


icons = {
    "back.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 10 16l10 10"/></svg>',
    "camera.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><circle cx="32" cy="32" r="30" fill="#ff625d"/><path d="M19 27h8l3-5h8l3 5h4v18H19V27Z" fill="none" stroke="#fff" stroke-width="5" stroke-linejoin="round"/><circle cx="32" cy="36" r="7" fill="none" stroke="#fff" stroke-width="5"/></svg>',
    "refresh.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M25 10a10 10 0 0 0-17-3l-2 3"/><path d="M6 5v5h5"/><path d="M7 22a10 10 0 0 0 17 3l2-3"/><path d="M26 27v-5h-5"/></svg>',
    "close.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><circle cx="16" cy="16" r="13" fill="#bdb9b6"/><path d="m12 12 8 8M20 12l-8 8" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/></svg>',
    "check.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><circle cx="16" cy="16" r="15" fill="#ff5b55"/><path d="m10 16 4 4 8-10" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "beauty.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><path d="M12 6h8v20h-8z" fill="#ef4f52"/><path d="M14 3h4v5h-4zM10 24h12v5H10z" fill="#ef4f52"/><circle cx="16" cy="15" r="3" fill="#fff" opacity=".45"/></svg>',
    "home.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><path d="M7 14h18v13H7z" fill="#b6814d"/><path d="M4 15 16 6l12 9" fill="none" stroke="#b6814d" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "leaf.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><path d="M26 5C14 6 8 13 8 23c9 1 17-6 18-18Z" fill="#76b852"/><path d="M8 24c4-6 9-10 16-15" stroke="#fff" stroke-width="2" stroke-linecap="round"/></svg>',
    "dress.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><path d="M12 5h8l2 7-4 2 5 13H9l5-13-4-2 2-7Z" fill="#b6814d"/></svg>',
    "heart-badge.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 72 72"><circle cx="36" cy="36" r="32" fill="url(#g)"/><path d="M36 49S21 40 21 29c0-5 4-8 8-8 3 0 5.5 1.8 7 5 1.5-3.2 4-5 7-5 4 0 8 3 8 8 0 11-15 20-15 20Z" fill="#fff"/><defs><linearGradient id="g" x1="12" y1="9" x2="60" y2="63"><stop stop-color="#ffd98a"/><stop offset="1" stop-color="#f0a541"/></linearGradient></defs></svg>',
}
for name, text in icons.items():
    (ICON_DIR / name).write_text(text, encoding="utf-8")


html = """<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>设置头像昵称</title>
  <style>
    * { box-sizing: border-box; }
    body { margin:0; font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",Arial,sans-serif; color:#2b1510; background:#fff6ef; }
    button,input,textarea { font:inherit; }
    button { border:0; cursor:pointer; background:transparent; }
    .phone { width:min(100%,851px); min-height:100vh; margin:0 auto; position:relative; overflow:hidden; padding:38px 40px 32px; background:radial-gradient(circle at 88% 32%, rgba(255,215,189,.55), transparent 24%), linear-gradient(135deg,#fff9f5 0%,#fff 46%,#fff1e7 100%); }
    .topbar { display:grid; grid-template-columns:64px 1fr 88px; align-items:center; position:relative; z-index:2; }
    .back { width:52px; height:52px; color:#2a1712; }
    .back img { width:40px; height:40px; }
    .topbar h1 { margin:0; text-align:center; font-size:31px; font-weight:950; }
    .skip { color:#4b2a20; font-size:24px; white-space:nowrap; }
    .hero { position:relative; z-index:2; margin-top:70px; text-align:center; }
    .gift-bg { position:absolute; right:-40px; top:260px; width:230px; height:285px; object-fit:cover; opacity:.34; z-index:1; pointer-events:none; -webkit-mask-image:radial-gradient(circle at 45% 45%, #000 0%, rgba(0,0,0,.78) 42%, transparent 72%); mask-image:radial-gradient(circle at 45% 45%, #000 0%, rgba(0,0,0,.78) 42%, transparent 72%); }
    .hero h2 { margin:0; font-size:62px; line-height:1.12; letter-spacing:0; font-weight:950; }
    .hero h2 span { color:#ef4f52; }
    .hero .heart { color:#ff968f; font-weight:400; }
    .hero p { margin:24px 0 34px; color:#5c514d; font-size:24px; }
    .avatar-area { display:grid; place-items:center; gap:26px; }
    .avatar-wrap { position:relative; width:384px; height:384px; border:3px solid #ff5d58; border-radius:50%; padding:12px; background:#fff; box-shadow:0 18px 40px rgba(116,55,25,.08); }
    .avatar-wrap img.avatar { width:100%; height:100%; border-radius:50%; object-fit:cover; display:block; }
    .camera { position:absolute; right:2px; bottom:28px; width:82px; height:82px; border-radius:50%; background:#fff; display:grid; place-items:center; box-shadow:0 6px 18px rgba(116,55,25,.14); }
    .camera img { width:66px; height:66px; }
    .change { height:72px; padding:0 42px; border-radius:999px; border:1.5px solid #ff5d58; color:#ef4f52; background:#fff9f7; display:inline-flex; align-items:center; gap:14px; font-size:28px; font-weight:850; }
    .change img { width:34px; height:34px; }
    .form-card { position:relative; z-index:2; margin-top:36px; border-radius:24px; background:rgba(255,255,255,.96); box-shadow:0 16px 46px rgba(116,55,25,.10); padding:50px 38px 40px; }
    .label { margin:0 0 18px; font-size:31px; font-weight:950; }
    .label .required { color:#ef4f52; }
    .input-wrap { height:84px; border:1px solid #ddd4ce; border-radius:17px; display:grid; grid-template-columns:1fr 52px; align-items:center; padding-left:24px; margin-bottom:46px; }
    .input-wrap input { border:0; outline:0; min-width:0; font-size:28px; color:#15100e; }
    .clear { width:38px; height:38px; }
    textarea { width:100%; height:154px; resize:none; border:1px solid #ddd4ce; border-radius:17px; outline:0; padding:28px 24px; font-size:25px; color:#15100e; line-height:1.5; }
    .counter { text-align:right; margin:-34px 22px 52px 0; color:#9b9693; font-size:20px; position:relative; z-index:1; }
    .category-title { margin:0 0 24px; font-size:30px; font-weight:950; }
    .category-title span { color:#756d69; font-size:24px; font-weight:400; }
    .chips { display:grid; grid-template-columns:repeat(4,1fr); gap:14px; margin-bottom:54px; }
    .chip { height:72px; border:1px solid #ead8ca; border-radius:14px; color:#6a5147; background:#fff; display:flex; align-items:center; justify-content:center; gap:10px; font-size:22px; position:relative; }
    .chip img { width:26px; height:26px; }
    .chip.active { border-color:#ef4f52; color:#ef4f52; background:#fffafa; }
    .chip.active .check { position:absolute; right:-12px; top:-14px; width:32px; height:32px; }
    .save { width:100%; height:92px; border-radius:999px; color:#fff; font-size:34px; font-weight:950; background:linear-gradient(135deg,#ff6661,#ef2427); box-shadow:0 15px 32px rgba(239,79,82,.18); }
    .tip { position:relative; z-index:2; margin-top:26px; min-height:106px; border:1px solid #f1d7bd; border-radius:14px; background:#fff8ef; display:grid; grid-template-columns:86px 1fr auto; align-items:center; gap:18px; padding:18px 24px; color:#6a5147; font-size:22px; line-height:1.55; }
    .tip img { width:64px; height:64px; }
    .spark { color:#f4b45d; font-size:44px; padding-right:4px; }
    .toast { position:fixed; left:50%; bottom:36px; transform:translateX(-50%) translateY(12px); opacity:0; pointer-events:none; background:rgba(45,25,18,.88); color:#fff; border-radius:999px; padding:10px 16px; transition:.2s; z-index:20; }
    .toast.show { opacity:1; transform:translateX(-50%) translateY(0); }
    @media (max-width:640px) {
      .phone { padding:28px 18px 28px; }
      .topbar { grid-template-columns:46px 1fr 64px; }
      .topbar h1 { font-size:24px; }
      .skip { font-size:18px; }
      .hero { margin-top:44px; }
      .hero h2 { font-size:42px; }
      .hero p { font-size:18px; line-height:1.5; }
      .avatar-wrap { width:260px; height:260px; }
      .camera { width:62px; height:62px; bottom:16px; }
      .camera img { width:50px; height:50px; }
      .change { height:56px; font-size:22px; }
      .form-card { padding:34px 20px 30px; }
      .label,.category-title { font-size:24px; }
      .input-wrap { height:68px; }
      .input-wrap input, textarea { font-size:20px; }
      .chips { grid-template-columns:repeat(2,1fr); }
      .chip { font-size:18px; }
      .save { height:72px; font-size:28px; }
      .tip { grid-template-columns:60px 1fr; font-size:17px; }
      .spark { display:none; }
    }
  </style>
</head>
<body>
  <main class="phone">
    <img class="gift-bg" src="profile-assets/images/gift-bg.png" alt="">
    <header class="topbar">
      <button class="back" data-action="back"><img src="profile-assets/icons/back.svg" alt=""></button>
      <h1>设置头像昵称</h1>
      <button class="skip" data-action="skip">跳过 〉</button>
    </header>
    <section class="hero">
      <h2>让队长<span>认识你</span><span class="heart">♡</span></h2>
      <p>设置一个大家熟悉的头像和昵称，加入小队后更容易被看见</p>
      <div class="avatar-area">
        <div class="avatar-wrap">
          <img class="avatar" src="profile-assets/images/avatar-large.png" alt="">
          <button class="camera" data-action="avatar"><img src="profile-assets/icons/camera.svg" alt=""></button>
        </div>
        <button class="change" data-action="avatar"><img src="profile-assets/icons/refresh.svg" alt="">更换头像</button>
      </div>
    </section>
    <section class="form-card">
      <div class="label">昵称 <span class="required">*</span></div>
      <label class="input-wrap"><input id="nickname" value="小美"><button class="clear" type="button" data-action="clear"><img src="profile-assets/icons/close.svg" alt=""></button></label>
      <div class="label">个人介绍</div>
      <textarea maxlength="30">认真生活，热爱分享好物</textarea>
      <div class="counter">10/30</div>
      <div class="category-title">关注品类 <span>（可多选）</span></div>
      <div class="chips">
        <button class="chip active" data-chip><img src="profile-assets/icons/beauty.svg" alt="">护肤美妆<img class="check" src="profile-assets/icons/check.svg" alt=""></button>
        <button class="chip" data-chip><img src="profile-assets/icons/home.svg" alt="">家居日用</button>
        <button class="chip" data-chip><img src="profile-assets/icons/leaf.svg" alt="">健康滋补</button>
        <button class="chip" data-chip><img src="profile-assets/icons/dress.svg" alt="">服饰内衣</button>
      </div>
      <button class="save" data-action="save">保存并继续</button>
    </section>
    <section class="tip">
      <img src="profile-assets/icons/heart-badge.svg" alt="">
      <div>头像和昵称会展示在小队榜单、证书和反馈中，<br>帮助队长和队友更快认识你哦~</div>
      <div class="spark">✦</div>
    </section>
  </main>
  <div class="toast" id="toast"></div>
  <script>
    const toast = document.getElementById('toast');
    function showToast(text) { toast.textContent = text; toast.classList.add('show'); clearTimeout(window.__t); window.__t = setTimeout(() => toast.classList.remove('show'), 1500); }
    document.addEventListener('click', (event) => {
      const chip = event.target.closest('[data-chip]');
      if (chip) {
        chip.classList.toggle('active');
        const check = chip.querySelector('.check');
        if (chip.classList.contains('active') && !check) chip.insertAdjacentHTML('beforeend', '<img class="check" src="profile-assets/icons/check.svg" alt="">');
        if (!chip.classList.contains('active') && check) check.remove();
        showToast('已更新关注品类');
      }
      const action = event.target.closest('[data-action]');
      if (!action) return;
      if (action.dataset.action === 'clear') document.getElementById('nickname').value = '';
      const map = { back:'返回上一页', skip:'已跳过设置', avatar:'选择头像', clear:'已清空昵称', save:'资料已保存' };
      showToast(map[action.dataset.action] || '已点击');
    });
  </script>
</body>
</html>
"""

(ROOT / "profile-setup.html").write_text(html, encoding="utf-8")
(ASSETS / "asset-manifest.txt").write_text(
    "\n".join(
        ["reference-06-profile-setup.png"]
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

print("profile setup html:", ROOT / "profile-setup.html")
print("assets:", ASSETS)
print("zip:", zip_path, zip_path.stat().st_size)
