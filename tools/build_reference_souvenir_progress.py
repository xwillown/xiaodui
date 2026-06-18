from pathlib import Path
import shutil

import clr

clr.AddReference("System.Drawing")
from System.Drawing import Bitmap, Rectangle  # noqa: E402
from System.Drawing.Imaging import ImageFormat  # noqa: E402


BASE = Path(__file__).resolve().parents[1]
REF = BASE / "outputs/kanzhong-complete-original-design-pngs/22-souvenir-progress.png"
ROOT = BASE / "outputs/kanzhong-standard-mobile-suite"
ASSETS = ROOT / "souvenir-progress-assets"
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

shutil.copy2(REF, ASSETS / "reference-22-souvenir-progress.png")

image_crops = {
    "hero-mug.png": (378, 124, 443, 330),
    "captain-avatar.png": (58, 1428, 86, 86),
    "logistics-box.png": (626, 1584, 166, 104),
}
for name, box in image_crops.items():
    crop_png(REF, IMG_DIR / name, box)

icons = {
    "back.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44" fill="none" stroke="#2b100d" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"><path d="M27 9 14 22l13 13"/></svg>',
    "question.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44" fill="none" stroke="#35150f" stroke-width="2.6"><circle cx="22" cy="22" r="16"/><path d="M18 17c1-4 8-5 10-1 3 5-5 7-5 11" stroke-linecap="round"/><circle cx="22" cy="32" r="1.9" fill="#35150f"/></svg>',
    "gift.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 54 54"><defs><linearGradient id="g" x1="0" x2="1"><stop stop-color="#ffad45"/><stop offset="1" stop-color="#d98222"/></linearGradient></defs><rect x="10" y="22" width="34" height="24" rx="4" fill="url(#g)"/><rect x="7" y="17" width="40" height="9" rx="3" fill="url(#g)"/><path d="M27 17v29M14 17c-4-7 3-13 8-4l5 4M40 17c4-7-3-13-8-4l-5 4" stroke="#fff" stroke-width="3.2" fill="none" stroke-linecap="round"/></svg>',
    "clock.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 70 70"><defs><linearGradient id="g" x1="0" x2="1"><stop stop-color="#ffb151"/><stop offset="1" stop-color="#ff7c48"/></linearGradient></defs><circle cx="35" cy="35" r="30" fill="url(#g)"/><circle cx="35" cy="35" r="21" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="2 8"/><path d="M35 20v17l11 7" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "check.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 54 54"><defs><linearGradient id="g" x1="0" x2="1"><stop stop-color="#ff625d"/><stop offset="1" stop-color="#f3332e"/></linearGradient></defs><circle cx="27" cy="27" r="23" fill="url(#g)"/><path d="m17 27 7 7 14-16" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "location.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><defs><linearGradient id="g" x1="0" x2="1"><stop stop-color="#ffb04b"/><stop offset="1" stop-color="#ff8142"/></linearGradient></defs><path d="M24 5c9 0 16 7 16 16 0 12-16 23-16 23S8 33 8 21C8 12 15 5 24 5Z" fill="url(#g)"/><circle cx="24" cy="21" r="6" fill="#fff"/></svg>',
    "calendar.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 54 54"><defs><linearGradient id="g" x1="0" x2="1"><stop stop-color="#ff8c38"/><stop offset="1" stop-color="#ee6545"/></linearGradient></defs><rect x="10" y="13" width="34" height="31" rx="5" fill="url(#g)"/><path d="M10 23h34" stroke="#fff" stroke-width="3"/><path d="M18 8v10M36 8v10" stroke="#fff" stroke-width="4" stroke-linecap="round"/><circle cx="20" cy="31" r="2" fill="#fff"/><circle cx="28" cy="31" r="2" fill="#fff"/><circle cx="36" cy="31" r="2" fill="#fff"/></svg>',
    "box.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 54 54"><defs><linearGradient id="g" x1="0" x2="1"><stop stop-color="#ff8c38"/><stop offset="1" stop-color="#d95c3c"/></linearGradient></defs><path d="M27 7 45 16 27 25 9 16 27 7Z" fill="url(#g)"/><path d="M9 20v17l18 10V29L9 20Z" fill="#e86f43"/><path d="M45 20v17L27 47V29l18-9Z" fill="#c95738"/></svg>',
    "chat.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 54 54" fill="none" stroke="#ff4946" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M27 9c12 0 21 8 21 18s-9 18-21 18c-3 0-6-.5-8-1.4L8 47l4-9c-4-3-6-7-6-11C6 17 15 9 27 9Z"/><path d="M18 27h.1M27 27h.1M36 27h.1"/></svg>',
    "home.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 54 54" fill="#fff"><path d="M8 27 27 10l19 17v18a4 4 0 0 1-4 4H31V35h-8v14H12a4 4 0 0 1-4-4V27Z"/></svg>',
    "truck.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 70 70" fill="none" stroke="#9a9a9a" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22h31v23H12z"/><path d="M43 30h10l8 9v6H43z"/><circle cx="24" cy="49" r="5"/><circle cx="52" cy="49" r="5"/></svg>',
}
for name, text in icons.items():
    (ICON_DIR / name).write_text(text, encoding="utf-8")


html = """<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
  <title>领取进度 - 看中小队</title>
  <style>
    *{box-sizing:border-box;min-width:0} html{background:#f7f1ed;overflow-x:hidden} body{margin:0;overflow-x:hidden;font-family:-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',Arial,sans-serif;color:#2d120d;background:linear-gradient(90deg,#fbf8f5 0,#fff 12%,#fff 88%,#fbf1e8 100%)} button{font:inherit}
    .phone{width:100%;max-width:852px;margin:0 auto;min-height:100vh;padding:37px 30px 28px;background:linear-gradient(180deg,#fff9f4 0,#fff 36%,#fff 100%);overflow-x:hidden}
    .top{height:58px;display:flex;align-items:center;justify-content:center;position:relative;margin-bottom:27px}
    .back{position:absolute;left:0;top:2px;width:50px;height:50px;border:0;background:transparent;padding:4px;cursor:pointer}.back img{width:100%;height:100%;display:block}
    .title{font-size:32px;font-weight:900;letter-spacing:.02em}.rule{position:absolute;right:0;top:0;height:50px;padding:0 21px 0 15px;border:1px solid #efd3c1;border-radius:28px;background:rgba(255,250,247,.94);display:flex;align-items:center;gap:8px;color:#35150f;font-size:22px;font-weight:800;cursor:pointer}.rule img{width:28px;height:28px}
    .card{border:1px solid #f1ded1;border-radius:20px;background:#fff;box-shadow:0 10px 25px rgba(82,41,21,.06);overflow:hidden}
    .hero{position:relative;height:333px;padding:31px 34px;margin-bottom:22px;background:linear-gradient(90deg,#fff4e9 0,#fff4e9 38%,rgba(255,244,233,.1) 56%);overflow:hidden}.hero-art{position:absolute;right:0;top:0;width:53%;height:100%;object-fit:cover}.hero::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,#fff4e9 0%,rgba(255,244,233,.98) 42%,rgba(255,244,233,.25) 65%,rgba(255,244,233,0) 100%)}.hero-text{position:relative;z-index:2;width:51%}.label{display:flex;align-items:center;gap:11px;font-size:25px;color:#87331e;font-weight:700}.label img{width:33px;height:33px}.hero h1{font-size:40px;line-height:1.12;margin:24px 0 20px;color:#672413;font-weight:900}.pill{display:inline-flex;border:1px solid #d89462;border-radius:22px;padding:7px 17px;font-size:24px;color:#9c421d;background:rgba(fff,255,255,.55);white-space:nowrap}
    .status{position:absolute;z-index:3;left:32px;bottom:18px;width:316px;height:92px;border-radius:16px;background:rgba(255,255,255,.78);box-shadow:0 8px 18px rgba(123,57,26,.08);display:flex;align-items:center;gap:18px;padding:16px}.status img{width:58px;height:58px}.status b{font-size:28px}.status span{display:block;margin-top:4px;color:#5f4d48;font-size:19px}
    .timeline{padding:16px 28px 22px;margin-bottom:24px}.step{position:relative;display:grid;grid-template-columns:70px 1fr 210px;min-height:105px;align-items:center;border-bottom:1px solid #f0e5de}.step:last-child{border-bottom:0}.marker{position:relative;z-index:2;width:44px;height:44px;margin:auto;border-radius:50%;display:grid;place-items:center;background:#e5e5e5;color:#424242;font-size:25px}.marker img{width:54px;height:54px}.step:not(:last-child)::before{content:"";position:absolute;left:35px;top:58px;width:4px;height:92px;background:#f2c5bf}.step h3{margin:0 0 10px;font-size:29px}.step p{margin:0;color:#70615c;font-size:20px}.time{justify-self:end;color:#6c6866;font-size:20px;white-space:nowrap}.step.active{min-height:110px;background:linear-gradient(90deg,#fff2f0 0,rgba(255,242,240,.6) 70%,transparent);border-radius:18px;margin-left:39px;padding-left:50px;grid-template-columns:1fr 210px}.step.active .marker{position:absolute;left:-39px;width:58px;height:58px;background:#f4433c;color:#fff;border:7px solid #ffd6d2;box-shadow:0 0 0 4px rgba(244,67,60,.15);font-weight:900}.step.active>div:nth-child(2){grid-column:1}.step.active .time{grid-column:2}.step.active h3,.step.active .time{color:#f3332e}
    .address{padding:25px 28px;margin-bottom:22px}.section-title{display:flex;align-items:center;gap:12px;font-size:28px;font-weight:900;margin-bottom:22px}.section-title img{width:32px;height:32px}.edit{margin-left:auto;height:40px;border:1px solid #ffb4ad;border-radius:22px;background:#fff;color:#f14740;padding:0 20px;font-size:19px}.rows{display:grid;grid-template-columns:118px 1fr;row-gap:19px;color:#655a57;font-size:22px}.rows b{font-weight:500;color:#2d120d}
    .stats{display:grid;grid-template-columns:1fr 1fr 1fr;gap:24px;margin-bottom:22px}.stat{min-height:122px;padding:26px 24px;border-radius:15px;border:1px solid #f1ded1;background:linear-gradient(180deg,#fffaf7,#fff);display:grid;grid-template-columns:34px 1fr;column-gap:15px;align-items:start}.stat img{width:31px;height:31px}.stat b{font-size:22px}.stat span{display:block;grid-column:1/3;margin-top:16px;color:#83321f;font-size:23px}.stat strong{font-size:35px;color:#f23d38;margin-right:6px}
    .message{position:relative;display:flex;align-items:center;gap:20px;padding:24px 26px;margin-bottom:22px;min-height:140px}.message .avatar{width:86px;height:86px;border-radius:50%;object-fit:cover}.message b{display:block;font-size:25px;margin-bottom:10px}.message p{margin:0;line-height:1.55;color:#5d4e49;font-size:21px}.heartline{position:absolute;right:27px;bottom:18px;width:160px;height:75px;border:6px solid #ffd3d3;border-left:0;border-bottom:0;border-radius:50% 50% 0 0;opacity:.75;transform:rotate(-12deg)}.heartline::after{content:"";position:absolute;right:8px;top:-28px;width:42px;height:42px;border:6px solid #ffd3d3;border-left:0;border-bottom:0;border-radius:50%;transform:rotate(45deg)}
    .logistics{display:flex;align-items:center;gap:28px;padding:24px 27px;min-height:126px;margin-bottom:30px;background:linear-gradient(90deg,#fff,#fbfbfb)}.truck-icon{width:62px;height:62px;border-radius:50%;background:#f0f0f0;padding:10px}.logistics b{font-size:26px}.logistics p{margin:10px 0 0;color:#6f6663;font-size:21px}.box-art{margin-left:auto;width:160px;opacity:.72}
    .bottom-actions{display:grid;grid-template-columns:1fr 1.33fr;gap:22px}.bottom-actions button{height:80px;border-radius:40px;font-size:28px;font-weight:900;display:flex;align-items:center;justify-content:center;gap:14px;cursor:pointer}.contact{background:#fff;border:2px solid #ff3935;color:#f63834}.contact img{width:39px;height:39px}.mine{border:0;color:#fff;background:linear-gradient(90deg,#ff4843,#f92c2d);box-shadow:0 10px 20px rgba(245,53,48,.16)}.mine img{width:39px;height:39px}
    .toast{position:fixed;left:50%;bottom:34px;transform:translateX(-50%) translateY(120%);opacity:0;pointer-events:none;padding:13px 21px;border-radius:28px;background:rgba(45,18,13,.88);color:#fff;font-size:16px;transition:.25s;z-index:10}.toast.show{transform:translateX(-50%) translateY(0);opacity:1}
    @media (max-width:560px){.phone{padding:22px 20px 24px}.top{height:48px;margin-bottom:18px}.back{width:42px;height:42px}.title{font-size:26px}.rule{left:calc(100vw - 124px);right:auto;width:104px;height:38px;font-size:15px;padding:0 9px;gap:3px;justify-content:center}.rule img{width:20px;height:20px}.hero{height:auto;min-height:285px;padding:22px}.hero-art{right:-48px;width:76%;opacity:.92}.hero::after{background:linear-gradient(90deg,#fff4e9 0%,rgba(255,244,233,.96) 48%,rgba(255,244,233,.32) 74%,rgba(255,244,233,0) 100%)}.hero-text{width:72%}.label{font-size:20px}.label img{width:27px;height:27px}.hero h1{font-size:30px;margin:18px 0 16px}.pill{font-size:16px;padding:6px 12px}.status{left:22px;bottom:16px;width:min(285px,82%);height:auto;padding:12px}.status img{width:52px;height:52px}.status b{font-size:24px}.status span{font-size:17px}.timeline{padding:12px 16px}.step{grid-template-columns:56px 1fr;min-height:104px}.step h3{font-size:26px}.step p{font-size:18px}.time{grid-column:2;justify-self:start;margin-top:6px;font-size:17px}.step.active{grid-template-columns:1fr;min-height:126px;margin-left:32px;padding-left:42px}.step.active .time{grid-column:1}.address{padding:22px 18px}.section-title{position:relative;padding-right:90px;font-size:25px}.edit{position:absolute;right:0;margin-left:0;height:36px;padding:0 12px;font-size:17px;white-space:nowrap}.rows{grid-template-columns:86px 1fr;font-size:20px}.stats{gap:10px}.stat{padding:18px 10px}.stat span{font-size:17px}.stat strong{font-size:28px}.message p{font-size:18px}.heartline{display:none}.logistics{gap:16px}.box-art{width:116px}.bottom-actions{grid-template-columns:1fr 1fr}.bottom-actions button{height:64px;font-size:21px}}
  </style>
</head>
<body>
  <main class="phone">
    <header class="top">
      <button class="back" data-link="souvenir-claim.html" aria-label="返回"><img src="souvenir-progress-assets/icons/back.svg" alt=""></button>
      <div class="title">领取进度</div>
      <button class="rule" data-link="rules.html"><img src="souvenir-progress-assets/icons/question.svg" alt="">规则说明</button>
    </header>

    <section class="card hero">
      <img class="hero-art" src="souvenir-progress-assets/images/hero-mug.png" alt="">
      <div class="hero-text">
        <div class="label"><img src="souvenir-progress-assets/icons/gift.svg" alt="">小凤小队纪念品</div>
        <h1>小凤暖心纪念杯</h1>
        <span class="pill">小凤小队 · 限量30份</span>
      </div>
      <div class="status"><img src="souvenir-progress-assets/icons/clock.svg" alt=""><div><b>审核中</b><span>队长正在确认中，请耐心等待</span></div></div>
    </section>

    <section class="card timeline">
      <div class="step done"><div class="marker"><img src="souvenir-progress-assets/icons/check.svg" alt=""></div><div><h3>已获得资格</h3><p>满足领取条件，获得申请资格</p></div><div class="time">2024.05.26 10:20</div></div>
      <div class="step done"><div class="marker"><img src="souvenir-progress-assets/icons/check.svg" alt=""></div><div><h3>已提交地址</h3><p>收件信息已提交成功</p></div><div class="time">2024.05.26 10:35</div></div>
      <div class="step active"><div class="marker">3</div><div><h3>队长确认中</h3><p>队长正在确认您的申请</p></div><div class="time">2024.05.27 09:30</div></div>
      <div class="step"><div class="marker">4</div><div><h3>安排寄出</h3><p>礼品打包中，寄出后将更新物流</p></div><div class="time">--</div></div>
      <div class="step"><div class="marker">5</div><div><h3>已签收</h3><p>期待您收到纪念品，继续一起选好物</p></div><div class="time">--</div></div>
    </section>

    <section class="card address">
      <div class="section-title"><img src="souvenir-progress-assets/icons/location.svg" alt="">收件信息 <button class="edit" data-link="souvenir-claim.html">修改地址</button></div>
      <div class="rows">
        <span>收件人</span><b>小美</b>
        <span>手机号</span><b>138 **** 5678</b>
        <span>收货地址</span><b>广东省广州市天河区珠江新城花城大道 66 号 601 室</b>
      </div>
    </section>

    <section class="stats">
      <div class="stat"><img src="souvenir-progress-assets/icons/calendar.svg" alt=""><b>申请时间</b><span>2024.05.26 10:20</span></div>
      <div class="stat"><img src="souvenir-progress-assets/icons/gift.svg" alt=""><b>剩余名额</b><span><strong>12</strong>份</span></div>
      <div class="stat"><img src="souvenir-progress-assets/icons/box.svg" alt=""><b>纪念品总数</b><span><strong>30</strong>份</span></div>
    </section>

    <section class="card message">
      <img class="avatar" src="souvenir-progress-assets/images/captain-avatar.png" alt="">
      <div><b>小凤队长留言</b><p>谢谢你认真参与和分享，礼品会尽快安排发出，<br>希望你喜欢～</p></div>
      <div class="heartline" aria-hidden="true"></div>
    </section>

    <section class="card logistics">
      <img class="truck-icon" src="souvenir-progress-assets/icons/truck.svg" alt="">
      <div><b>物流信息</b><p>暂未安排寄出，物流信息将在寄出后更新</p></div>
      <img class="box-art" src="souvenir-progress-assets/images/logistics-box.png" alt="">
    </section>

    <div class="bottom-actions">
      <button class="contact" data-action="contact"><img src="souvenir-progress-assets/icons/chat.svg" alt="">联系队长</button>
      <button class="mine" data-link="../kanzhong-redesigned-pages/04-mine-v2/design-source.html"><img src="souvenir-progress-assets/icons/home.svg" alt="">返回我的</button>
    </div>
  </main>
  <div class="toast" id="toast">已联系队长</div>
  <script>
    const toast=document.getElementById('toast');
    function showToast(text){toast.textContent=text;toast.classList.add('show');clearTimeout(window.__t);window.__t=setTimeout(()=>toast.classList.remove('show'),1500)}
    document.addEventListener('click',e=>{const link=e.target.closest('[data-link]');if(link){location.href=link.dataset.link;return}const action=e.target.closest('[data-action]');if(action){showToast(action.dataset.action==='contact'?'已为你联系队长':'已点击')}});
  </script>
</body>
</html>
"""

(ROOT / "souvenir-progress.html").write_text(html, encoding="utf-8")
