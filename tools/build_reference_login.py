from pathlib import Path
import shutil
import zipfile

import clr

clr.AddReference("System.Drawing")
from System.Drawing import Bitmap, Rectangle  # noqa: E402
from System.Drawing.Imaging import ImageFormat  # noqa: E402


BASE = Path(__file__).resolve().parents[1]
REF = BASE / "outputs/kanzhong-complete-original-design-pngs/05-login.png"
ROOT = BASE / "outputs/kanzhong-standard-mobile-suite"
ASSETS = ROOT / "login-assets"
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


shutil.copy2(REF, ASSETS / "reference-05-login.png")

crop_png(REF, IMG_DIR / "brand-logo.png", (52, 68, 280, 76))
crop_png(REF, IMG_DIR / "hero-gift-cup.png", (570, 110, 281, 430))
crop_png(REF, IMG_DIR / "member-1.png", (119, 1281, 108, 108))
crop_png(REF, IMG_DIR / "member-2.png", (251, 1281, 108, 108))
crop_png(REF, IMG_DIR / "member-3.png", (383, 1281, 108, 108))
crop_png(REF, IMG_DIR / "member-4.png", (515, 1281, 108, 108))
crop_png(REF, IMG_DIR / "member-5.png", (647, 1281, 108, 108))
crop_png(REF, IMG_DIR / "benefit-activity.png", (62, 1466, 190, 160))
crop_png(REF, IMG_DIR / "benefit-cert.png", (331, 1462, 190, 164))
crop_png(REF, IMG_DIR / "benefit-gift.png", (601, 1458, 190, 168))


icons = {
    "shield.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M16 4 26 8v7c0 7-4 11-10 14C10 26 6 22 6 15V8l10-4Z"/><path d="m12 16 3 3 6-7"/></svg>',
    "phone.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><rect x="10" y="4" width="12" height="24" rx="3"/><path d="M15 24h2"/></svg>',
    "check.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M16 4 26 8v7c0 7-4 11-10 14C10 26 6 22 6 15V8l10-4Z"/><path d="m12 16 3 3 6-7"/></svg>',
    "heart.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 72 72" fill="none"><path d="M36 56S14 43 14 27c0-7 5-12 12-12 5 0 8 3 10 7 2-4 5-7 10-7 7 0 12 5 12 12 0 16-22 29-22 29Z" fill="#ff5a55"/></svg>',
    "lock.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><path d="M9 14h14v13H9z"/><path d="M12 14v-3a4 4 0 0 1 8 0v3"/></svg>',
}
for name, text in icons.items():
    (ICON_DIR / name).write_text(text, encoding="utf-8")


html = """<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>看中小队 - 登录注册</title>
  <style>
    * { box-sizing: border-box; }
    body { margin:0; font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",Arial,sans-serif; color:#35150e; background:#fff4eb; }
    button,input { font:inherit; }
    button { border:0; cursor:pointer; }
    .phone { width:min(100%,851px); min-height:100vh; margin:0 auto; position:relative; overflow:hidden; padding:68px 36px 42px; background:linear-gradient(135deg,#fff9f6 0%,#fff 42%,#ffe7d7 100%); }
    .phone::after { content:""; position:absolute; left:-8%; right:-8%; bottom:-60px; height:210px; background:radial-gradient(90% 95% at 50% 100%, #ffd7bf 0%, #fff4ea 58%, rgba(255,244,234,0) 72%); border-radius:50% 50% 0 0; pointer-events:none; }
    .top { position:relative; z-index:2; display:flex; justify-content:space-between; align-items:flex-start; }
    .logo { width:280px; height:auto; object-fit:contain; }
    .rule { height:56px; padding:0 22px; border-radius:999px; border:1px solid #ead1bf; background:rgba(255,250,247,.88); color:#5b2b20; display:flex; align-items:center; gap:8px; font-size:22px; font-weight:850; box-shadow:0 6px 18px rgba(126,62,33,.08); }
    .rule img { width:24px; height:24px; }
    .hero-art { position:absolute; right:0; top:0; width:330px; height:430px; object-fit:cover; object-position:top center; opacity:.96; z-index:1; pointer-events:none; }
    .hero { position:relative; z-index:2; margin-top:82px; width:66%; }
    .hero h1 { margin:0; font-size:52px; line-height:1.18; letter-spacing:0; font-weight:950; }
    .hero h1 span { color:#ef4f52; }
    .hero .heart { color:#ff9189; font-weight:400; }
    .hero p { margin:26px 0 0; color:#51433f; font-size:27px; line-height:1.75; }
    .login-card { position:relative; z-index:3; margin-top:50px; border-radius:24px; background:rgba(255,255,255,.96); box-shadow:0 18px 50px rgba(116,55,25,.12); overflow:hidden; }
    .tabs { height:98px; display:grid; grid-template-columns:1fr 1fr; background:#fff; border-radius:24px 24px 0 0; }
    .tab { background:#fff; color:#25130f; font-size:28px; font-weight:850; position:relative; }
    .tab.active { color:#ef4f52; }
    .tab.active::after { content:""; position:absolute; left:50%; bottom:16px; width:82px; height:6px; border-radius:999px; background:#ef4f52; transform:translateX(-50%); }
    .form { padding:42px 40px 40px; }
    .label { margin:0 0 18px 4px; font-size:28px; font-weight:850; }
    .field { height:86px; border:1px solid #e3dad5; border-radius:22px; display:grid; grid-template-columns:70px 1fr auto; align-items:center; margin-bottom:40px; background:#fff; overflow:hidden; }
    .field img { width:30px; height:30px; margin:auto; color:#a7a7a7; opacity:.78; }
    .field input { border:0; outline:0; min-width:0; font-size:26px; color:#25130f; }
    .field input::placeholder { color:#a5a3a3; }
    .code-btn { height:44px; padding:0 28px; color:#ef4f52; background:#fff; border-left:1px solid #eadfda; font-size:22px; white-space:nowrap; }
    .submit { width:100%; height:90px; border-radius:999px; color:#fff; font-size:32px; font-weight:950; background:linear-gradient(135deg,#ff6963,#ef4f52); box-shadow:0 14px 28px rgba(239,79,82,.18); margin:6px 0 32px; }
    .agree { display:flex; justify-content:center; align-items:center; gap:12px; color:#6c625e; font-size:21px; }
    .radio { width:30px; height:30px; border-radius:50%; border:2px solid #b9b5b2; display:inline-block; background:#fff; }
    .agree a { color:#ef4f52; text-decoration:none; }
    .community { position:relative; z-index:2; margin-top:52px; text-align:center; }
    .community h2 { margin:0; font-size:31px; line-height:1.4; }
    .members { display:flex; justify-content:center; gap:16px; margin:30px 0 50px; }
    .member { width:112px; height:112px; border-radius:50%; object-fit:cover; border:4px solid #fff; box-shadow:0 0 0 2px #f4c7b0; }
    .benefits { display:grid; grid-template-columns:repeat(3,1fr); gap:28px; position:relative; z-index:2; }
    .benefit { text-align:center; padding:0 16px; border-right:1px solid rgba(235,203,183,.7); }
    .benefit:last-child { border-right:0; }
    .benefit img { height:142px; max-width:190px; object-fit:contain; }
    .benefit h3 { margin:18px 0 10px; font-size:28px; }
    .benefit p { margin:0; color:#634b43; font-size:20px; line-height:1.5; }
    .safe { position:relative; z-index:3; margin-top:58px; display:flex; justify-content:center; align-items:center; gap:10px; color:#8a7d77; font-size:20px; }
    .safe img { width:24px; height:24px; opacity:.72; }
    .toast { position:fixed; left:50%; bottom:42px; transform:translateX(-50%) translateY(12px); opacity:0; pointer-events:none; background:rgba(45,25,18,.88); color:#fff; border-radius:999px; padding:10px 16px; transition:.2s; z-index:20; }
    .toast.show { opacity:1; transform:translateX(-50%) translateY(0); }
    @media (max-width:640px) {
      .phone { padding:40px 18px 32px; }
      .logo { width:210px; }
      .rule { height:44px; font-size:16px; padding:0 14px; }
      .hero-art { width:220px; height:310px; opacity:.72; }
      .hero { width:100%; margin-top:60px; }
      .hero h1 { font-size:38px; }
      .hero p { font-size:20px; }
      .tabs { height:76px; }
      .tab { font-size:21px; }
      .form { padding:30px 22px; }
      .label { font-size:22px; }
      .field { height:70px; grid-template-columns:54px 1fr auto; margin-bottom:28px; border-radius:18px; }
      .field input { font-size:20px; }
      .code-btn { font-size:17px; padding:0 14px; }
      .submit { height:70px; font-size:26px; }
      .agree { font-size:16px; }
      .community h2 { font-size:24px; }
      .members { gap:8px; }
      .member { width:64px; height:64px; }
      .benefits { gap:8px; }
      .benefit { padding:0 6px; }
      .benefit img { height:86px; max-width:100%; }
      .benefit h3 { font-size:20px; }
      .benefit p { font-size:15px; }
    }
  </style>
</head>
<body>
  <main class="phone">
    <img class="hero-art" src="login-assets/images/hero-gift-cup.png" alt="">
    <header class="top">
      <img class="logo" src="login-assets/images/brand-logo.png" alt="看中小队 一起选好物">
      <button class="rule" data-action="rules"><img src="login-assets/icons/shield.svg" alt="">规则说明</button>
    </header>
    <section class="hero">
      <h1>欢迎加入 <span>看中小队</span><span class="heart">♡</span></h1>
      <p>登录后可以加入熟悉的带头人小队，<br>参与真实反馈，领取证书和小队纪念品。</p>
    </section>
    <section class="login-card">
      <div class="tabs"><button class="tab active" data-tab="code">验证码登录</button><button class="tab" data-tab="wechat">微信快捷登录</button></div>
      <div class="form">
        <div class="label">手机号</div>
        <label class="field"><img src="login-assets/icons/phone.svg" alt=""><input placeholder="请输入手机号" inputmode="tel"></label>
        <div class="label">验证码</div>
        <label class="field"><img src="login-assets/icons/check.svg" alt=""><input placeholder="请输入验证码" inputmode="numeric"><button class="code-btn" type="button" data-action="code">获取验证码</button></label>
        <button class="submit" data-action="submit">登录 / 注册</button>
        <div class="agree"><span class="radio"></span><span>我已阅读并同意 <a href="#">《用户协议》</a> 和 <a href="#">《隐私说明》</a></span></div>
      </div>
    </section>
    <section class="community">
      <h2>和大家一起选好物，收获更多认可与惊喜</h2>
      <div class="members"><img class="member" src="login-assets/images/member-1.png" alt=""><img class="member" src="login-assets/images/member-2.png" alt=""><img class="member" src="login-assets/images/member-3.png" alt=""><img class="member" src="login-assets/images/member-4.png" alt=""><img class="member" src="login-assets/images/member-5.png" alt=""></div>
    </section>
    <section class="benefits">
      <div class="benefit"><img src="login-assets/images/benefit-activity.png" alt=""><h3>小队活动</h3><p>参与好物推荐<br>赢取认可</p></div>
      <div class="benefit"><img src="login-assets/images/benefit-cert.png" alt=""><h3>荣誉证书</h3><p>记录你的真实分享<br>见证每一份用心</p></div>
      <div class="benefit"><img src="login-assets/images/benefit-gift.png" alt=""><h3>小队纪念品</h3><p>专属礼遇<br>暖心相伴</p></div>
    </section>
    <div class="safe"><img src="login-assets/icons/lock.svg" alt="">信息安全保护中，请放心使用</div>
  </main>
  <div class="toast" id="toast"></div>
  <script>
    const toast = document.getElementById('toast');
    function showToast(text) { toast.textContent = text; toast.classList.add('show'); clearTimeout(window.__t); window.__t = setTimeout(() => toast.classList.remove('show'), 1500); }
    document.addEventListener('click', (event) => {
      const tab = event.target.closest('[data-tab]');
      if (tab) { document.querySelectorAll('.tab').forEach(t => t.classList.remove('active')); tab.classList.add('active'); showToast(tab.dataset.tab === 'wechat' ? '切换到微信快捷登录' : '切换到验证码登录'); }
      const action = event.target.closest('[data-action]');
      if (action) {
        const map = { rules:'查看规则说明', code:'验证码已发送', submit:'已提交登录/注册' };
        showToast(map[action.dataset.action] || '已点击');
      }
    });
  </script>
</body>
</html>
"""

(ROOT / "login.html").write_text(html, encoding="utf-8")
(ASSETS / "asset-manifest.txt").write_text(
    "\n".join(
        ["reference-05-login.png"]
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

print("login html:", ROOT / "login.html")
print("assets:", ASSETS)
print("zip:", zip_path, zip_path.stat().st_size)
