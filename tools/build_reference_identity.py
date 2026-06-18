from pathlib import Path
import shutil
import zipfile

import clr

clr.AddReference("System.Drawing")
from System.Drawing import Bitmap, Rectangle  # noqa: E402
from System.Drawing.Imaging import ImageFormat  # noqa: E402


BASE = Path(__file__).resolve().parents[1]
REF = BASE / "outputs/kanzhong-complete-original-design-pngs/07-identity.png"
ROOT = BASE / "outputs/kanzhong-standard-mobile-suite"
ASSETS = ROOT / "identity-assets"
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

shutil.copy2(REF, ASSETS / "reference-07-identity.png")
crop_png(REF, IMG_DIR / "hero-flowers.png", (604, 94, 247, 238))

icons = {
    "back.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 10 16l10 10"/></svg>',
    "heart-card.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 88 88"><circle cx="44" cy="44" r="34" fill="#fff0f0"/><rect x="29" y="30" width="30" height="30" rx="8" fill="#ff5b55"/><path d="M44 53s-12-7-12-15c0-4 3-6 6-6 3 0 5 2 6 4 1-2 3-4 6-4 3 0 6 2 6 6 0 8-12 15-12 15Z" fill="#fff"/></svg>',
    "gift-card.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 88 88"><circle cx="44" cy="44" r="34" fill="#fff3df"/><path d="M25 39h38v11H25zM30 50h28v24H30z" fill="#e8952f"/><path d="M41 39h7v35h-7z" fill="#fff5df"/><path d="M44 38c-8-1-15-6-14-12 1-6 10-4 14 12Zm0 0c8-1 15-6 14-12-1-6-10-4-14 12Z" fill="none" stroke="#d98a25" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "leader-card.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 88 88"><circle cx="44" cy="44" r="34" fill="#f3e9ff"/><circle cx="37" cy="35" r="11" fill="#9a78df"/><circle cx="55" cy="32" r="9" fill="#b399ec"/><path d="M18 66c4-14 12-21 23-21 9 0 16 5 20 14" fill="#9a78df"/><path d="m60 51 3 6 7 1-5 5 1 7-6-3-6 3 1-7-5-5 7-1 3-6Z" fill="#fff" stroke="#9a78df" stroke-width="3"/></svg>',
    "check.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40"><circle cx="20" cy="20" r="19" fill="#ff5b55"/><path d="m12 20 5 5 11-13" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "location.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><path d="M24 44S10 30 10 19c0-8 6-14 14-14s14 6 14 14c0 11-14 25-14 25Z" fill="#ff5b55"/><circle cx="24" cy="19" r="5" fill="#fff"/></svg>',
    "shield.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48" fill="none" stroke="#e79a2f" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"><path d="M24 5 38 10v11c0 10-6 16-14 21-8-5-14-11-14-21V10l14-5Z"/><path d="m17 24 5 5 10-12"/></svg>',
    "upload.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 72 72"><rect x="16" y="22" width="40" height="34" rx="8" fill="#ff6b64"/><path d="M26 22h20l-4-7H30l-4 7Z" fill="#ff6b64"/><circle cx="36" cy="39" r="9" fill="none" stroke="#fff" stroke-width="5"/></svg>',
    "lock.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><path d="M9 14h14v13H9z"/><path d="M12 14v-3a4 4 0 0 1 8 0v3"/></svg>',
    "benefit-shield.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 72 72"><circle cx="36" cy="36" r="32" fill="#fff4df"/><path d="M36 10 56 18v17c0 14-8 23-20 29-12-6-20-15-20-29V18l20-8Z" fill="#e9a13a"/><path d="m27 36 6 6 13-15" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "benefit-medal.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 72 72"><circle cx="36" cy="30" r="22" fill="#f0a940"/><path d="m26 48-6 18 16-8 16 8-6-18" fill="#d88725"/><path d="m36 18 4 8 9 1-7 6 2 9-8-5-8 5 2-9-7-6 9-1 4-8Z" fill="#fff9df"/></svg>',
    "benefit-gift.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 72 72"><path d="M14 28h44v13H14zM20 41h32v25H20z" fill="#e99b35"/><path d="M32 28h8v38h-8z" fill="#fff2db"/><path d="M36 27c-9-1-17-6-16-13 1-7 12-4 16 13Zm0 0c9-1 17-6 16-13-1-7-12-4-16 13Z" fill="none" stroke="#d88926" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>',
}
for name, text in icons.items():
    (ICON_DIR / name).write_text(text, encoding="utf-8")

html = r'''<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>完善认证资料</title>
  <style>
    *{box-sizing:border-box} body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",Arial,sans-serif;color:#2b1510;background:#fff6ef} button{font:inherit;border:0;background:transparent;cursor:pointer}
    .phone{width:min(100%,851px);margin:0 auto;min-height:100vh;position:relative;overflow:hidden;padding:36px 30px 42px;background:linear-gradient(135deg,#fffaf7 0%,#fff 48%,#fff3ea 100%)}
    .flowers{position:absolute;right:0;top:92px;width:300px;height:250px;object-fit:cover;opacity:.86;pointer-events:none;-webkit-mask-image:linear-gradient(90deg,transparent 0%,rgba(0,0,0,.35) 17%,#000 42%);mask-image:linear-gradient(90deg,transparent 0%,rgba(0,0,0,.35) 17%,#000 42%)}.topbar{position:relative;z-index:2;display:grid;grid-template-columns:64px 1fr 80px;align-items:center}.back{width:50px;height:50px}.back img{width:40px;height:40px}.topbar h1{margin:0;text-align:center;font-size:31px;font-weight:950}.later{color:#8d8784;font-size:24px}
    .hero{position:relative;z-index:2;margin-top:70px}.hero h2{margin:0;font-size:45px;line-height:1.18;font-weight:950}.hero h2 span{color:#ef4f52}.hero p{margin:24px 0 34px;color:#4f4541;font-size:24px;line-height:1.55}
    .card{position:relative;z-index:2;border-radius:18px;background:rgba(255,255,255,.96);box-shadow:0 14px 42px rgba(116,55,25,.09);padding:30px 22px;border:1px solid #f1dfd3}.identity-title{font-size:25px;font-weight:850;margin-bottom:24px}.identity-title span{font-size:18px;font-weight:400;color:#5f5652;margin-left:12px}
    .identity-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}.identity{height:240px;border:1px solid #eadbd2;border-radius:16px;background:#fff;display:grid;place-items:center;text-align:center;position:relative;padding:20px}.identity.active{border:2px solid #ef4f52}.identity img.main{width:88px;height:88px}.identity h3{margin:18px 0 8px;font-size:24px}.identity p{margin:0;color:#6e6561;font-size:18px}.identity .check{position:absolute;right:18px;top:16px;width:40px;height:40px}
    .form-block{margin-top:28px;border:1px solid #f0ded2;border-radius:16px;padding:22px;background:#fff}.form-block h3{margin:0 0 16px;font-size:24px}.form-block h3 span{color:#ef4f52}.select-row{height:70px;border:1px solid #eadfd8;border-radius:14px;display:grid;grid-template-columns:54px 1fr 34px;align-items:center;padding:0 14px;color:#3a302c;font-size:22px;width:100%;text-align:left}.select-row img{width:38px;height:38px}.select-row:after{content:"";width:13px;height:13px;border-right:2px solid #6d625e;border-bottom:2px solid #6d625e;transform:rotate(-45deg)}.hint{margin:14px 0 0;color:#8c8581;font-size:17px}
    .upload{margin-top:28px;border:1px solid #f0ded2;border-radius:16px;padding:24px 20px;background:#fff}.upload h3{margin:0 0 12px;font-size:24px}.upload p{margin:0 0 18px;color:#8c8581;font-size:18px}.drop{width:100%;height:182px;border:1.5px dashed #ffb0ad;border-radius:12px;display:grid;place-items:center;text-align:center;color:#6b625e;font-size:20px}.drop img{width:72px;height:72px}.privacy{display:flex;gap:12px;align-items:center;margin-top:18px;color:#8c8581;font-size:18px}.privacy img{width:24px;height:24px}
    .benefits{height:116px;margin-top:18px;border:1px solid #f0ded2;border-radius:14px;background:#fffaf5;display:grid;grid-template-columns:repeat(3,1fr);align-items:center}.benefit{display:grid;grid-template-columns:64px 1fr;gap:12px;align-items:center;padding:0 22px;border-right:1px solid #eadbd2}.benefit:last-child{border-right:0}.benefit img{width:58px;height:58px}.benefit b{display:block;font-size:21px}.benefit span{color:#6b625e;font-size:17px}
    .finish{position:relative;z-index:2;width:100%;height:92px;margin-top:28px;border-radius:16px;background:linear-gradient(135deg,#ff5d58,#ef2427);color:#fff;font-size:31px;font-weight:950;box-shadow:0 15px 30px rgba(239,79,82,.16)}.safe{position:relative;z-index:2;margin-top:24px;display:flex;justify-content:center;align-items:center;gap:10px;color:#9a928e;font-size:19px}.safe img{width:24px;height:24px}.toast{position:fixed;left:50%;bottom:36px;transform:translateX(-50%) translateY(12px);opacity:0;pointer-events:none;background:rgba(45,25,18,.88);color:#fff;border-radius:999px;padding:10px 16px;transition:.2s;z-index:20}.toast.show{opacity:1;transform:translateX(-50%) translateY(0)}
    @media(max-width:640px){.phone{padding:28px 16px}.topbar{grid-template-columns:46px 1fr 60px}.topbar h1{font-size:24px}.later{font-size:18px}.hero{margin-top:48px}.hero h2{font-size:34px}.hero p{font-size:18px}.identity-grid{gap:8px}.identity{height:170px;padding:10px}.identity img.main{width:60px;height:60px}.identity h3{font-size:17px}.identity p{font-size:13px}.benefits{height:auto;grid-template-columns:1fr}.benefit{border-right:0;border-bottom:1px solid #eadbd2;padding:14px}.benefit:last-child{border-bottom:0}.finish{font-size:24px;height:72px}}
  </style>
</head>
<body>
  <main class="phone">
    <img class="flowers" src="identity-assets/images/hero-flowers.png" alt="">
    <header class="topbar"><button class="back" data-action="back"><img src="identity-assets/icons/back.svg" alt=""></button><h1>完善认证资料</h1><button class="later" data-action="later">稍后</button></header>
    <section class="hero"><h2>帮助小队确认<span>真实身份</span></h2><p>这些信息只用于小队活动、证书和纪念品领取，<br>不会展示给其他队员。</p></section>
    <section class="card">
      <div class="identity-title">你的身份是？ <span>（单选）</span></div>
      <div class="identity-grid">
        <button class="identity active" data-role><img class="check" src="identity-assets/icons/check.svg" alt=""><img class="main" src="identity-assets/icons/heart-card.svg" alt=""><h3>直播间老朋友</h3><p>经常在直播间购买</p></button>
        <button class="identity" data-role><img class="main" src="identity-assets/icons/gift-card.svg" alt=""><h3>好物爱分享</h3><p>喜欢推荐和分享好物</p></button>
        <button class="identity" data-role><img class="main" src="identity-assets/icons/leader-card.svg" alt=""><h3>小队带头人</h3><p>创建或管理小队</p></button>
      </div>
      <div class="form-block"><h3>常用收货地区 <span>*</span></h3><button class="select-row" data-action="area"><img src="identity-assets/icons/location.svg" alt=""><span>请选择省市区</span></button><p class="hint">用于小队纪念品寄送，请确保填写准确</p></div>
      <div class="form-block"><h3>购买用户认证 <span>*</span></h3><button class="select-row" data-action="buyer"><img src="identity-assets/icons/shield.svg" alt=""><span>请选择主要购买人身份</span></button><p class="hint">用于确认真实购买用户，保障小队活动公平</p></div>
      <div class="upload"><h3>上传直播间购买截图 <span style="font-weight:400;color:#756d69">（选填）</span></h3><p>上传后更容易通过认证，提升证书通过率</p><button class="drop" data-action="upload"><div><img src="identity-assets/icons/upload.svg" alt=""><br>点击上传截图<br><small>支持 JPG / PNG，最多 6 张</small></div></button><div class="privacy"><img src="identity-assets/icons/lock.svg" alt="">可遮挡姓名、手机号、地址等隐私信息</div></div>
      <div class="benefits"><div class="benefit"><img src="identity-assets/icons/benefit-shield.svg" alt=""><div><b>已认证用户</b><span>身份更可信</span></div></div><div class="benefit"><img src="identity-assets/icons/benefit-medal.svg" alt=""><div><b>证书通过率提升</b><span>更快获得证书</span></div></div><div class="benefit"><img src="identity-assets/icons/benefit-gift.svg" alt=""><div><b>纪念品领取</b><span>更顺利</span></div></div></div>
    </section>
    <button class="finish" data-action="finish">✓ 完成设置，进入首页</button>
    <div class="safe"><img src="identity-assets/icons/shield.svg" alt="">我们将严格保护你的个人信息安全</div>
  </main>
  <div class="toast" id="toast"></div>
  <script>
    const toast=document.getElementById('toast');function showToast(t){toast.textContent=t;toast.classList.add('show');clearTimeout(window.__t);window.__t=setTimeout(()=>toast.classList.remove('show'),1500)}
    document.addEventListener('click',e=>{const role=e.target.closest('[data-role]');if(role){document.querySelectorAll('[data-role]').forEach(x=>{x.classList.remove('active');const c=x.querySelector('.check');if(c)c.remove()});role.classList.add('active');role.insertAdjacentHTML('afterbegin','<img class="check" src="identity-assets/icons/check.svg" alt="">');showToast('已选择身份');}
    const a=e.target.closest('[data-action]');if(!a)return;const map={back:'返回上一页',later:'稍后完善',area:'选择收货地区',buyer:'选择购买人身份',upload:'选择截图上传',finish:'完成设置，进入首页'};showToast(map[a.dataset.action]||'已点击');});
  </script>
</body>
</html>'''

(ROOT / "identity.html").write_text(html, encoding="utf-8")
(ASSETS / "asset-manifest.txt").write_text(
    "\n".join(
        ["reference-07-identity.png"]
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

print("identity html:", ROOT / "identity.html")
print("assets:", ASSETS)
print("zip:", zip_path, zip_path.stat().st_size)
