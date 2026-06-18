from pathlib import Path
import shutil

import clr

clr.AddReference("System.Drawing")
from System.Drawing import Bitmap, Rectangle  # noqa: E402
from System.Drawing.Imaging import ImageFormat  # noqa: E402


BASE = Path(__file__).resolve().parents[1]
REF = BASE / "outputs/kanzhong-complete-original-design-pngs/23-team-settings.png"
ROOT = BASE / "outputs/kanzhong-standard-mobile-suite"
ASSETS = ROOT / "team-settings-assets"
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

shutil.copy2(REF, ASSETS / "reference-23-team-settings.png")

for name, box in {
    "captain-avatar.png": (60, 178, 154, 154),
    "team-gift-art.png": (548, 139, 274, 302),
    "avatar-small.png": (688, 755, 62, 62),
}.items():
    crop_png(REF, IMG_DIR / name, box)

icons = {
    "back.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44" fill="none" stroke="#2b100d" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"><path d="M27 9 14 22l13 13"/></svg>',
    "down.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" fill="none" stroke="#f24d46" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="m9 12 7 7 7-7"/></svg>',
    "edit.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44" fill="none" stroke="#7b7b7b" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="M8 34h8L35 15l-8-8L8 26v8Z"/><path d="m24 10 8 8"/></svg>',
    "arrow.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 34 34" fill="none" stroke="#6e6662" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="m13 8 9 9-9 9"/></svg>',
    "info.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 34 34" fill="none" stroke="#a9a9a9" stroke-width="2.3"><circle cx="17" cy="17" r="11"/><path d="M17 15v8" stroke-linecap="round"/><circle cx="17" cy="10.5" r="1.6" fill="#a9a9a9"/></svg>',
    "shield-badge.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 56 56"><defs><linearGradient id="g" x1="0" x2="1"><stop stop-color="#ffbd56"/><stop offset="1" stop-color="#d88726"/></linearGradient></defs><circle cx="28" cy="28" r="25" fill="#fff" stroke="#ffd9ad" stroke-width="3"/><path d="M28 11 43 17v12c0 11-7 18-15 22-8-4-15-11-15-22V17l15-6Z" fill="url(#g)"/><path d="m21 29 5 5 10-13" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "team-info.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 54 54"><defs><linearGradient id="g" x1="0" x2="1"><stop stop-color="#ff675f"/><stop offset="1" stop-color="#ef2d2d"/></linearGradient></defs><rect x="12" y="10" width="30" height="34" rx="5" fill="url(#g)"/><circle cx="27" cy="22" r="5" fill="#fff"/><path d="M18 36c2-7 16-7 18 0" fill="#fff"/></svg>',
    "join.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 54 54"><defs><linearGradient id="g" x1="0" x2="1"><stop stop-color="#ff625d"/><stop offset="1" stop-color="#f43635"/></linearGradient></defs><circle cx="20" cy="17" r="8" fill="url(#g)"/><path d="M5 43c2-12 9-18 20-18 4 0 8 1 11 4" fill="url(#g)"/><path d="M41 28v18M32 37h18" stroke="url(#g)" stroke-width="5" stroke-linecap="round"/></svg>',
    "gift.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 54 54"><defs><linearGradient id="g" x1="0" x2="1"><stop stop-color="#ffa936"/><stop offset="1" stop-color="#ff7e18"/></linearGradient></defs><rect x="10" y="22" width="34" height="24" rx="4" fill="url(#g)"/><rect x="7" y="17" width="40" height="9" rx="3" fill="url(#g)"/><path d="M27 17v29M14 17c-4-7 3-13 8-4l5 4M40 17c4-7-3-13-8-4l-5 4" stroke="#fff" stroke-width="3.2" fill="none" stroke-linecap="round"/></svg>',
    "eye.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 54 54"><defs><linearGradient id="g" x1="0" x2="1"><stop stop-color="#8c75ff"/><stop offset="1" stop-color="#6658e8"/></linearGradient></defs><path d="M5 27s8-14 22-14 22 14 22 14-8 14-22 14S5 27 5 27Z" fill="url(#g)"/><circle cx="27" cy="27" r="8" fill="#fff"/><circle cx="27" cy="27" r="4" fill="#6d60ee"/></svg>',
    "save.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 54 54" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><path d="M12 9h25l5 5v31H12z"/><path d="M20 9v13h15V9M19 45V31h16v14"/></svg>',
    "lock.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40" fill="none" stroke="#8a8784" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 18v-4a8 8 0 0 1 16 0v4"/><rect x="9" y="18" width="22" height="16" rx="4"/><path d="M20 25v4"/></svg>',
}
for name, text in icons.items():
    (ICON_DIR / name).write_text(text, encoding="utf-8")


html = """<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
  <title>小队设置 - 看中小队</title>
  <style>
    *{box-sizing:border-box;min-width:0}html,body{margin:0;overflow-x:hidden;background:#fff8f3;color:#2e130e;font-family:-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',Arial,sans-serif}button,input{font:inherit}button{cursor:pointer}
    .phone{width:100%;max-width:852px;margin:0 auto;min-height:100vh;padding:38px 30px 30px;background:linear-gradient(180deg,#fffaf7 0,#fff 60%,#fff 100%)}
    .top{height:58px;display:flex;align-items:center;justify-content:center;position:relative;margin-bottom:39px}.back{position:absolute;left:0;width:52px;height:52px;border:0;background:transparent;padding:4px}.back img{width:100%;height:100%}.title{font-size:34px;font-weight:900}.team-pill{position:absolute;right:0;height:56px;min-width:174px;border:1px solid #ffb2aa;border-radius:30px;background:#fff9f6;color:#9c291f;font-size:26px;font-weight:700;display:flex;align-items:center;justify-content:center;gap:8px}.team-pill img{width:28px}
    .hero{position:relative;height:326px;border:1px solid #f1cdb6;border-radius:17px;overflow:hidden;background:linear-gradient(90deg,#fff3e7 0,#fff8f2 46%,#fff 100%);margin-bottom:18px}.hero-art{position:absolute;right:0;top:0;width:36%;height:100%;object-fit:cover}.hero::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(255,246,238,0) 0,rgba(255,246,238,0) 43%,rgba(255,246,238,.2) 58%,rgba(255,246,238,0) 100%)}.avatar-wrap{position:absolute;left:27px;top:38px;width:172px;height:172px;border-radius:50%;background:#fff;border:4px solid #fff;box-shadow:0 0 0 2px #f6cfb6;z-index:2}.avatar-wrap .avatar{width:100%;height:100%;border-radius:50%;object-fit:cover}.badge{position:absolute;right:-7px;bottom:6px;width:58px;height:58px}.hero-main{position:absolute;left:217px;top:63px;z-index:2}.name-line{display:flex;align-items:center;gap:20px}.name-line h1{margin:0;font-size:42px;font-weight:900}.name-line img{width:43px;height:43px}.captain{display:inline-block;margin-top:20px;background:#fff1e8;border-radius:6px;color:#c44a20;padding:8px 14px;font-size:24px}.slogan{position:absolute;z-index:2;left:27px;bottom:26px;width:436px;height:62px;border:1px solid #efa977;border-radius:32px;background:rgba(255,255,255,.7);display:flex;align-items:center;justify-content:space-between;padding:0 19px;font-size:24px;color:#2d120d;white-space:nowrap}.slogan img{width:31px;height:31px;flex:0 0 auto}
    .card{border:1px solid #efe0d7;border-radius:18px;background:rgba(255,255,255,.96);box-shadow:0 10px 24px rgba(74,35,16,.04);padding:26px 28px;margin-bottom:22px}.card-title{display:flex;align-items:center;gap:14px;font-size:30px;font-weight:900;margin-bottom:24px}.card-title img{width:36px;height:36px}.row{height:82px;border-top:1px solid #f0e6df;display:grid;grid-template-columns:220px 1fr 30px;align-items:center;gap:12px;background:transparent;border-left:0;border-right:0;border-bottom:0;width:100%;text-align:left;padding:0;color:#2d120d}.row-label{font-size:26px}.row-value{justify-self:end;color:#6d6662;font-size:24px;text-align:right;line-height:1.45}.row-value img{width:62px;height:62px;border-radius:50%;vertical-align:middle}.arrow{width:28px;height:28px}.help{width:25px;height:25px;margin-left:10px;vertical-align:-4px}
    .switch-row{grid-template-columns:1fr 88px}.switch{width:76px;height:43px;border:0;border-radius:24px;background:#ff3d39;position:relative;box-shadow:inset 0 0 0 1px rgba(0,0,0,.03);justify-self:end}.switch::after{content:"";position:absolute;right:4px;top:4px;width:35px;height:35px;border-radius:50%;background:#fff;box-shadow:0 2px 6px rgba(0,0,0,.15)}.switch.off{background:#ddd}.switch.off::after{right:37px}.save{width:100%;height:90px;border:0;border-radius:45px;background:linear-gradient(90deg,#ff4f49,#f52627);color:#fff;display:flex;align-items:center;justify-content:center;gap:17px;font-size:32px;font-weight:900;box-shadow:0 12px 24px rgba(242,48,43,.18)}.save img{width:42px}.foot{display:flex;align-items:center;justify-content:center;gap:10px;margin-top:17px;color:#8a8581;font-size:20px}.foot img{width:26px}.toast{position:fixed;left:50%;bottom:34px;transform:translateX(-50%) translateY(120%);opacity:0;pointer-events:none;background:rgba(45,18,13,.88);color:#fff;padding:12px 20px;border-radius:28px;font-size:16px;transition:.24s}.toast.show{opacity:1;transform:translateX(-50%) translateY(0)}
    @media(max-width:560px){.phone{padding:22px 20px 28px}.top{height:48px;margin-bottom:24px}.title{font-size:27px}.back{width:42px;height:42px}.team-pill{height:42px;min-width:112px;font-size:16px}.team-pill img{width:20px}.hero{height:262px}.hero-art{right:-36px;width:48%;opacity:.9}.avatar-wrap{left:22px;top:36px;width:118px;height:118px}.badge{width:44px;height:44px}.hero-main{left:156px;top:55px}.name-line h1{font-size:31px}.name-line img{width:33px}.captain{font-size:18px;margin-top:12px}.slogan{left:22px;right:22px;width:auto;bottom:24px;height:52px;font-size:18px;line-height:1.25;white-space:normal}.card{padding:22px 20px}.card-title{font-size:26px}.row{height:auto;min-height:74px;grid-template-columns:112px 1fr 22px}.row-label{font-size:21px}.row-value{font-size:18px;white-space:normal;overflow-wrap:anywhere}.switch-row{grid-template-columns:1fr 72px}.switch{width:66px;height:38px}.switch::after{width:30px;height:30px}.switch.off::after{right:32px}.save{height:72px;font-size:25px}.foot{font-size:17px}}
  </style>
</head>
<body>
  <main class="phone">
    <header class="top">
      <button class="back" data-link="captain-dashboard.html" aria-label="返回"><img src="team-settings-assets/icons/back.svg" alt=""></button>
      <div class="title">小队设置</div>
      <button class="team-pill" data-link="switch-team.html">小凤小队 <img src="team-settings-assets/icons/down.svg" alt=""></button>
    </header>

    <section class="hero">
      <img class="hero-art" src="team-settings-assets/images/team-gift-art.png" alt="">
      <div class="avatar-wrap"><img class="avatar" src="team-settings-assets/images/captain-avatar.png" alt=""><img class="badge" src="team-settings-assets/icons/shield-badge.svg" alt=""></div>
      <div class="hero-main"><div class="name-line"><h1>小凤小队</h1><img src="team-settings-assets/icons/edit.svg" alt=""></div><span class="captain">队长：小凤</span></div>
      <div class="slogan"><span>一起推荐好物，认真反馈拿认可</span><img src="team-settings-assets/icons/edit.svg" alt=""></div>
    </section>

    <section class="card">
      <div class="card-title"><img src="team-settings-assets/icons/team-info.svg" alt="">小队资料</div>
      <button class="row" data-action="edit-name"><span class="row-label">小队名称</span><span class="row-value">小凤小队</span><img class="arrow" src="team-settings-assets/icons/arrow.svg" alt=""></button>
      <button class="row" data-action="edit-desc"><span class="row-label">小队介绍</span><span class="row-value">分享真实好物，陪你一起精致生活</span><img class="arrow" src="team-settings-assets/icons/arrow.svg" alt=""></button>
      <button class="row" data-action="edit-avatar"><span class="row-label">队长头像</span><span class="row-value"><img src="team-settings-assets/images/avatar-small.png" alt=""></span><img class="arrow" src="team-settings-assets/icons/arrow.svg" alt=""></button>
    </section>

    <section class="card">
      <div class="card-title"><img src="team-settings-assets/icons/join.svg" alt="">入队设置</div>
      <div class="row switch-row"><span class="row-label">是否允许直接加入 <img class="help" src="team-settings-assets/icons/info.svg" alt=""></span><button class="switch" data-action="toggle" aria-label="是否允许直接加入"></button></div>
      <button class="row" data-action="welcome"><span class="row-label">入队欢迎语</span><span class="row-value">欢迎加入小凤小队～一起分享好物、认真反馈，解锁证书和专属纪念品！</span><img class="arrow" src="team-settings-assets/icons/arrow.svg" alt=""></button>
    </section>

    <section class="card">
      <div class="card-title"><img src="team-settings-assets/icons/gift.svg" alt="">活动设置</div>
      <button class="row" data-action="limit"><span class="row-label">每月活动产品上限 <img class="help" src="team-settings-assets/icons/info.svg" alt=""></span><span class="row-value">10 个</span><img class="arrow" src="team-settings-assets/icons/arrow.svg" alt=""></button>
      <button class="row" data-link="rules.html"><span class="row-label">贡献规则</span><span class="row-value">查看贡献方式与积分规则</span><img class="arrow" src="team-settings-assets/icons/arrow.svg" alt=""></button>
    </section>

    <section class="card">
      <div class="card-title"><img src="team-settings-assets/icons/eye.svg" alt="">展示设置</div>
      <div class="row switch-row"><span class="row-label">是否展示奖励池 <img class="help" src="team-settings-assets/icons/info.svg" alt=""></span><button class="switch" data-action="toggle" aria-label="是否展示奖励池"></button></div>
      <div class="row switch-row"><span class="row-label">是否展示纪念品 <img class="help" src="team-settings-assets/icons/info.svg" alt=""></span><button class="switch" data-action="toggle" aria-label="是否展示纪念品"></button></div>
    </section>

    <button class="save" data-action="save"><img src="team-settings-assets/icons/save.svg" alt="">保存设置</button>
    <div class="foot"><img src="team-settings-assets/icons/lock.svg" alt="">设置仅队长可见，修改后立即生效</div>
  </main>
  <div id="toast" class="toast">已保存设置</div>
  <script>
    const toast=document.getElementById('toast');
    function showToast(text){toast.textContent=text;toast.classList.add('show');clearTimeout(window.__t);window.__t=setTimeout(()=>toast.classList.remove('show'),1500)}
    document.addEventListener('click',event=>{
      const link=event.target.closest('[data-link]'); if(link){location.href=link.dataset.link; return;}
      const toggle=event.target.closest('[data-action="toggle"]'); if(toggle){toggle.classList.toggle('off'); showToast(toggle.classList.contains('off')?'已关闭':'已开启'); return;}
      const action=event.target.closest('[data-action]'); if(!action) return;
      if(action.dataset.action==='save'){showToast('设置已保存'); return;}
      const map={ 'edit-name':'编辑小队名称','edit-desc':'编辑小队介绍','edit-avatar':'更换队长头像','welcome':'编辑入队欢迎语','limit':'设置每月活动产品上限' };
      showToast(map[action.dataset.action]||'已点击');
    });
  </script>
</body>
</html>
"""

(ROOT / "team-settings.html").write_text(html, encoding="utf-8")
