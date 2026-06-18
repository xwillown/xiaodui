from pathlib import Path
import shutil

import clr

clr.AddReference("System.Drawing")
from System.Drawing import Bitmap, Rectangle  # noqa: E402
from System.Drawing.Imaging import ImageFormat  # noqa: E402


BASE = Path(__file__).resolve().parents[1]
REF = BASE / "outputs/kanzhong-complete-original-design-pngs/29-souvenir-settings.png"
ROOT = BASE / "outputs/kanzhong-standard-mobile-suite"
ASSETS = ROOT / "souvenir-settings-assets"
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

shutil.copy2(REF, ASSETS / "reference-29-souvenir-settings.png")

for name, box in {
    "team-avatar.png": (774, 25, 60, 60),
    "hero-mug.png": (395, 111, 425, 237),
    "upload-mug.png": (269, 613, 150, 156),
    "upload-card.png": (453, 613, 150, 156),
    "upload-gift.png": (636, 613, 150, 156),
    "preview-card.png": (76, 1486, 184, 136),
    "avatar-strip.png": (293, 1596, 167, 31),
}.items():
    crop_png(REF, IMG_DIR / name, box)

icons = {
    "back.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44" fill="none" stroke="#2b100d" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"><path d="M27 9 14 22l13 13"/></svg>',
    "down.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" fill="none" stroke="#b56631" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="m9 12 7 7 7-7"/></svg>',
    "gift.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 54 54" fill="none" stroke="#e88916" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M9 23h36v24H9zM7 17h40v8H7zM27 17v30"/><path d="M20 17c-8 0-8-10-2-10 5 0 9 10 9 10s4-10 9-10c6 0 6 10-2 10"/></svg>',
    "person.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42" fill="none" stroke="#ff7a22" stroke-width="2.6" stroke-linecap="round"><circle cx="21" cy="15" r="6"/><path d="M9 35c2-9 7-14 12-14s10 5 12 14"/></svg>',
    "clock.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42" fill="none" stroke="#f39a14" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="21" cy="21" r="13"/><path d="M21 12v10l7 4"/></svg>',
    "truck.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 50 42" fill="none" stroke="#55a34e" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12h25v18H4zM29 19h8l6 6v5H29z"/><circle cx="13" cy="32" r="4"/><circle cx="35" cy="32" r="4"/></svg>',
    "camera.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 58 58"><rect x="10" y="18" width="38" height="29" rx="8" fill="#ff4b43"/><path d="M20 18l4-7h11l4 7" fill="#ff4b43"/><circle cx="29" cy="32" r="8" fill="none" stroke="#fff" stroke-width="4"/></svg>',
    "close.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 34 34"><circle cx="17" cy="17" r="15" fill="#777"/><path d="M11 11l12 12M23 11 11 23" stroke="#fff" stroke-width="3" stroke-linecap="round"/></svg>',
    "minus.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40" fill="none" stroke="#777" stroke-width="2.6" stroke-linecap="round"><path d="M13 20h14"/></svg>',
    "plus.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40" fill="none" stroke="#777" stroke-width="2.6" stroke-linecap="round"><path d="M20 12v16M12 20h16"/></svg>',
    "check.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42"><circle cx="21" cy="21" r="12" fill="#63bd65"/><path d="m15 21 4 4 9-11" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "arrow.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 34 34" fill="none" stroke="#6a5d58" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="m13 8 9 9-9 9"/></svg>',
    "info.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 38 38"><circle cx="19" cy="19" r="11" fill="#f39a14"/><path d="M19 17v9" stroke="#fff" stroke-width="3" stroke-linecap="round"/><circle cx="19" cy="12" r="2" fill="#fff"/></svg>',
    "location.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48" fill="none" stroke="#ff9b1f" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M24 43s14-13 14-25A14 14 0 1 0 10 18c0 12 14 25 14 25Z"/><circle cx="24" cy="18" r="5"/></svg>',
    "shield.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42" fill="none" stroke="#f39a14" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="M21 5 34 11v11c0 9-6 15-13 18C14 37 8 31 8 22V11l13-6Z"/><path d="m15 21 4 4 8-11"/></svg>',
    "eye.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42" fill="none" stroke="#777" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 21s6-10 16-10 16 10 16 10-6 10-16 10S5 21 5 21Z"/><circle cx="21" cy="21" r="5"/></svg>',
    "save.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44"><rect x="10" y="8" width="25" height="28" rx="4" fill="#fff"/><path d="M15 15h14M15 22h14M15 29h10" stroke="#ff403b" stroke-width="3" stroke-linecap="round"/></svg>',
    "lock.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 38 38" fill="none" stroke="#9b9b9b" stroke-width="2.4" stroke-linecap="round"><path d="M12 17v-4c0-5 3-8 7-8s7 3 7 8v4"/><rect x="9" y="17" width="20" height="16" rx="4"/></svg>',
}

for name, text in icons.items():
    (ICON_DIR / name).write_text(text, encoding="utf-8")


condition_rows = [
    ("提交真实反馈", "已启用"),
    ("上传产品实拍", "已启用"),
    ("获得真实体验官证书", "已启用"),
    ("队长审核", "已启用"),
]


def conditions_html():
    return "".join(
        f"""
          <div class="condition-row">
            <img src="souvenir-settings-assets/icons/check.svg" alt="">
            <span>{label}</span>
            <b>{state}</b>
            <img class="arrow" src="souvenir-settings-assets/icons/arrow.svg" alt="">
          </div>"""
        for label, state in condition_rows
    )


html = f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
  <title>纪念品设置 - 看中小队</title>
  <style>
    *{{box-sizing:border-box;min-width:0}}html,body{{margin:0;overflow-x:hidden;background:#fff8f3;color:#2b120e;font-family:-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',Arial,sans-serif}}button,input{{font:inherit}}button{{cursor:pointer}}.phone{{width:100%;max-width:852px;margin:0 auto;min-height:100vh;padding:30px 32px 18px;background:linear-gradient(180deg,#fffaf6 0,#fff 70%,#fff8f1 100%)}}
    .top{{height:56px;display:flex;align-items:center;justify-content:center;position:relative;margin-bottom:24px}}.back{{position:absolute;left:0;width:50px;height:50px;border:0;background:transparent;padding:4px}}.back img{{width:100%;height:100%}}.title{{font-size:34px;font-weight:950}}.team-pill{{position:absolute;right:0;height:52px;border:0;border-radius:28px;background:#ffe8d9;color:#5b2c20;font-size:20px;font-weight:700;display:flex;align-items:center;gap:5px;padding:0 8px 0 20px}}.team-pill .avatar{{width:58px;height:58px;border-radius:50%;object-fit:cover;border:2px solid #f2bd99}}.team-pill .down{{width:24px;height:24px}}
    .hero{{height:338px;border:1px solid #f0d4c2;border-radius:18px;background:linear-gradient(90deg,#fff4e8,#fff8f2);position:relative;overflow:hidden;margin-bottom:16px}}.hero-art{{position:absolute;right:0;top:0;width:425px;height:237px;object-fit:cover}}.hero-copy{{position:relative;z-index:1;padding:31px 0 0 28px;width:440px}}.hero-copy .eyebrow{{display:flex;align-items:center;gap:10px;color:#92431e;font-size:24px;font-weight:700;margin-bottom:24px}}.hero-copy .eyebrow img{{width:34px;height:34px}}.hero-copy h2{{margin:0 0 13px;font-size:40px;letter-spacing:0}}.limit{{display:inline-flex;height:42px;align-items:center;border:1px solid #c77b49;border-radius:22px;padding:0 17px;color:#a44a1e;font-size:24px;margin-bottom:24px}}.hero-copy p{{margin:0;color:#5d3a2e;font-size:21px}}.hero-stats{{position:absolute;left:0;right:0;bottom:0;height:99px;background:rgba(255,255,255,.88);display:grid;grid-template-columns:1fr 1fr 1fr;align-items:center}}.hero-stat{{display:grid;grid-template-columns:46px 1fr;align-items:center;justify-content:center;padding-left:58px;border-right:1px solid #efdcd1}}.hero-stat:last-child{{border-right:0}}.hero-stat img{{width:34px;height:34px;grid-row:1/3}}.hero-stat span{{color:#714235;font-size:20px}}.hero-stat b{{font-size:36px;color:#ff3c36}}.hero-stat.orange b{{color:#f39a14}}.hero-stat.green b{{color:#4ca450}}.hero-stat small{{font-size:22px;font-weight:400;margin-left:4px}}
    .form-card{{background:#fff;border-radius:18px;padding:22px 26px 20px;box-shadow:0 6px 22px rgba(70,31,14,.06);border:1px solid #f1e4dd}}.form-row{{display:grid;grid-template-columns:165px 1fr;align-items:center;margin-bottom:20px}}.form-row label,.form-section-title{{font-size:25px;font-weight:850}}.form-row label b{{color:#ff3e38}}.text-input{{height:58px;border:1px solid #ddd8d4;border-radius:11px;padding:0 22px;display:flex;align-items:center;background:#fff}}.text-input input{{border:0;outline:0;flex:1;font-size:23px;color:#2b120e}}.text-input span{{color:#9a918d;font-size:18px}}.upload-row{{display:grid;grid-template-columns:176px repeat(3,150px);gap:34px;align-items:center;margin-bottom:25px}}.upload-box{{height:156px;border:1px dashed #ffafa2;border-radius:8px;background:#fff8f5;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;color:#6a3e31;font-size:18px}}.upload-box img{{width:58px;height:58px;margin-bottom:9px}}.upload-box small{{color:#8a746c;margin-top:6px}}.thumb{{width:150px;height:156px;border-radius:7px;object-fit:cover;position:relative}}.thumb-wrap{{position:relative}}.thumb-wrap .close{{position:absolute;right:-13px;top:-13px;width:32px;height:32px}}.number-row{{display:grid;grid-template-columns:165px 238px 1fr;align-items:center;margin-bottom:20px}}.stepper{{height:54px;border:1px solid #ddd8d4;border-radius:10px;display:grid;grid-template-columns:70px 1fr 70px;align-items:center;text-align:center;overflow:hidden}}.stepper button{{height:100%;border:0;background:#fff}}.stepper button img{{width:32px;height:32px}}.stepper span{{font-size:25px;border-left:1px solid #eee4dd;border-right:1px solid #eee4dd;height:100%;display:flex;align-items:center;justify-content:center}}.unit{{font-size:20px;margin-left:14px}}.remain{{justify-self:end;color:#6b5d58;font-size:19px}}.remain b{{color:#ff3c36}}.condition-title{{margin:0 0 12px;font-size:24px;font-weight:850}}.condition-title span{{font-size:18px;color:#777;font-weight:400}}.condition-box{{border:1px solid #f0decf;border-radius:13px;overflow:hidden;margin-bottom:22px}}.condition-row{{height:55px;display:grid;grid-template-columns:38px 1fr auto 28px;align-items:center;padding:0 18px;border-bottom:1px solid #eee1d8;font-size:22px}}.condition-row:last-child{{border-bottom:0}}.condition-row img{{width:28px;height:28px}}.condition-row b{{font-weight:400;color:#3f973b;font-size:19px}}.condition-row .arrow{{width:22px;height:22px}}.condition-tip{{height:53px;background:#fff7ef;display:flex;align-items:center;gap:9px;padding:0 19px;color:#d86b1e;font-size:18px}}.condition-tip span{{flex:1}}.condition-tip img{{width:26px}}.condition-tip a{{white-space:nowrap;color:#d86b1e;text-decoration:none}}.setting-block{{margin-bottom:24px}}.setting-block h3,.preview-head h3{{margin:0 0 10px;font-size:24px}}.switch-box{{border:1px solid #eee1d8;border-radius:13px;overflow:hidden}}.switch-row{{height:70px;display:grid;grid-template-columns:50px 1fr 62px;align-items:center;padding:0 19px;border-bottom:1px solid #eee1d8}}.switch-row:last-child{{border-bottom:0}}.switch-row>img{{width:34px;height:34px}}.switch-row b{{font-size:20px}}.switch-row p{{margin:4px 0 0;color:#777;font-size:16px}}.switch{{width:58px;height:34px;border:0;border-radius:20px;background:#f23d38;position:relative}}.switch i{{position:absolute;right:4px;top:4px;width:26px;height:26px;background:#fff;border-radius:50%}}.preview-head{{display:flex;align-items:center;justify-content:space-between}}.preview-head a{{color:#777;text-decoration:none;font-size:18px;display:flex;align-items:center;gap:7px}}.preview-head img{{width:22px}}.preview-card{{height:187px;border:1px solid #f0d4c2;border-radius:12px;padding:12px;display:grid;grid-template-columns:184px 1fr 146px;gap:21px;align-items:center;background:#fffaf5}}.preview-card>img{{width:184px;height:136px;border-radius:9px;object-fit:cover}}.preview-info .eyebrow{{display:flex;align-items:center;gap:8px;color:#b35c21;font-size:18px;margin-bottom:10px}}.preview-info .eyebrow img{{width:24px}}.preview-info h3{{margin:0 0 8px;font-size:26px}}.preview-info .limit{{height:30px;font-size:16px;padding:0 9px;margin-left:7px;margin-bottom:0}}.preview-info p{{margin:0 0 18px;color:#6e4c41;font-size:18px}}.avatar-strip{{width:167px;height:31px;object-fit:contain;vertical-align:middle;margin-right:10px}}.preview-info small{{color:#6e4c41;font-size:17px}}.preview-info small b{{color:#ff3c36}}.preview-action{{text-align:center}}.preview-action button{{width:132px;height:60px;border:0;border-radius:31px;background:linear-gradient(90deg,#ff514a,#f52e2f);color:#fff;font-size:24px;font-weight:850;margin-bottom:17px}}.preview-action p{{margin:0;color:#7b6b65;font-size:17px}}.preview-action b{{color:#ff3c36}}
    .save{{margin-top:23px;width:100%;height:76px;border:0;border-radius:39px;background:linear-gradient(90deg,#ff514a,#f52e2f);color:#fff;font-size:31px;font-weight:950;display:flex;align-items:center;justify-content:center;gap:12px;box-shadow:0 10px 22px rgba(242,48,45,.2)}}.save img{{width:38px}}.safe{{text-align:center;color:#8b8582;margin:14px 0 0;font-size:17px}}.safe img{{width:20px;vertical-align:-4px;margin-right:6px}}.toast{{position:fixed;left:50%;bottom:34px;transform:translateX(-50%) translateY(120%);opacity:0;pointer-events:none;background:rgba(45,18,13,.88);color:#fff;padding:12px 20px;border-radius:28px;font-size:16px;transition:.24s}}.toast.show{{opacity:1;transform:translateX(-50%) translateY(0)}}
    @media(max-width:560px){{.phone{{padding:22px 16px 14px}}.top{{height:48px;margin-bottom:18px}}.title{{font-size:25px}}.back{{width:42px;height:42px}}.team-pill{{height:42px;font-size:16px;padding:0 7px 0 12px}}.team-pill .avatar{{width:40px;height:40px}}.hero{{height:auto;min-height:260px}}.hero-art{{width:55%;height:160px}}.hero-copy{{width:70%;padding:20px 0 0 18px}}.hero-copy .eyebrow{{font-size:18px;margin-bottom:13px}}.hero-copy h2{{font-size:28px}}.limit{{height:34px;font-size:18px}}.hero-copy p{{font-size:16px}}.hero-stats{{height:84px}}.hero-stat{{padding-left:14px;grid-template-columns:32px 1fr}}.hero-stat img{{width:26px;height:26px}}.hero-stat span{{font-size:14px}}.hero-stat b{{font-size:24px}}.form-card{{padding:16px 14px}}.form-row,.number-row{{grid-template-columns:1fr;gap:8px}}.form-row label,.form-section-title,.condition-title,.setting-block h3,.preview-head h3{{font-size:20px}}.text-input{{height:50px}}.upload-row{{grid-template-columns:1fr 1fr;gap:12px}}.upload-box,.thumb{{width:100%;height:132px}}.condition-row{{height:48px;font-size:17px;padding:0 10px}}.switch-row{{height:64px;padding:0 12px}}.preview-card{{height:auto;grid-template-columns:96px 1fr;gap:12px}}.preview-card>img{{width:96px;height:82px}}.preview-info h3{{font-size:19px}}.preview-info p,.preview-info small{{font-size:14px}}.avatar-strip{{width:110px}}.preview-action{{grid-column:1/3;display:flex;align-items:center;justify-content:space-between}}.preview-action button{{width:120px;height:48px;font-size:18px;margin:0}}.save{{height:58px;font-size:23px}}}}
  </style>
</head>
<body>
  <main class="phone">
    <header class="top">
      <button class="back" data-link="captain-dashboard.html" aria-label="返回"><img src="souvenir-settings-assets/icons/back.svg" alt=""></button>
      <div class="title">纪念品设置</div>
      <button class="team-pill" data-link="switch-team.html">小凤小队 <img class="down" src="souvenir-settings-assets/icons/down.svg" alt=""><img class="avatar" src="souvenir-settings-assets/images/team-avatar.png" alt=""></button>
    </header>
    <section class="hero">
      <img class="hero-art" src="souvenir-settings-assets/images/hero-mug.png" alt="">
      <div class="hero-copy">
        <div class="eyebrow"><img src="souvenir-settings-assets/icons/gift.svg" alt="">本月小队纪念品</div>
        <h2>小凤暖心纪念杯</h2>
        <span class="limit">限量 30 份</span>
        <p>完成条件，队员可申请领取</p>
      </div>
      <div class="hero-stats">
        <div class="hero-stat"><img src="souvenir-settings-assets/icons/person.svg" alt=""><span>已申请</span><b>18<small>份</small></b></div>
        <div class="hero-stat orange"><img src="souvenir-settings-assets/icons/clock.svg" alt=""><span>待审核</span><b>6<small>份</small></b></div>
        <div class="hero-stat green"><img src="souvenir-settings-assets/icons/truck.svg" alt=""><span>已寄出</span><b>8<small>份</small></b></div>
      </div>
    </section>
    <section class="form-card">
      <div class="form-row"><label>纪念品名称 <b>*</b></label><div class="text-input"><input value="小凤暖心纪念杯"><span>8/20</span></div></div>
      <div class="form-section-title">纪念品图片 <b style="color:#ff3e38">*</b></div>
      <div class="upload-row">
        <button class="upload-box" data-action="upload"><img src="souvenir-settings-assets/icons/camera.svg" alt="">上传纪念品图片<small>建议 1:1 比例</small></button>
        <div class="thumb-wrap"><img class="thumb" src="souvenir-settings-assets/images/upload-mug.png" alt=""><img class="close" src="souvenir-settings-assets/icons/close.svg" alt=""></div>
        <div class="thumb-wrap"><img class="thumb" src="souvenir-settings-assets/images/upload-card.png" alt=""><img class="close" src="souvenir-settings-assets/icons/close.svg" alt=""></div>
        <div class="thumb-wrap"><img class="thumb" src="souvenir-settings-assets/images/upload-gift.png" alt=""><img class="close" src="souvenir-settings-assets/icons/close.svg" alt=""></div>
      </div>
      <div class="number-row"><label class="form-section-title">纪念品数量 <b style="color:#ff3e38">*</b></label><div><div class="stepper"><button data-action="minus"><img src="souvenir-settings-assets/icons/minus.svg" alt=""></button><span>30</span><button data-action="plus"><img src="souvenir-settings-assets/icons/plus.svg" alt=""></button></div></div><span class="remain">剩余可领 <b>12</b> 份</span></div>
      <h3 class="condition-title">领取条件 <span>（需全部满足）</span></h3>
      <div class="condition-box">
        {conditions_html()}
        <div class="condition-tip"><img src="souvenir-settings-assets/icons/info.svg" alt=""><span>队员完成以上所有条件后，可申请领取纪念品。</span><a data-action="edit">修改条件 〉</a></div>
      </div>
      <section class="setting-block">
        <h3>配送设置</h3>
        <div class="switch-box">
          <div class="switch-row"><img src="souvenir-settings-assets/icons/location.svg" alt=""><div><b>是否需要填写收货地址</b><p>关闭后可不填写地址，统一由队长发放</p></div><button class="switch" data-action="toggle"><i></i></button></div>
          <div class="switch-row"><img src="souvenir-settings-assets/icons/shield.svg" alt=""><div><b>是否需要队长审核</b><p>开启后需队长审核通过才能领取纪念品</p></div><button class="switch" data-action="toggle"><i></i></button></div>
        </div>
      </section>
      <div class="preview-head"><h3>队员看到的纪念品卡片预览</h3><a data-action="preview"><img src="souvenir-settings-assets/icons/eye.svg" alt="">预览效果 〉</a></div>
      <section class="preview-card">
        <img src="souvenir-settings-assets/images/preview-card.png" alt="">
        <div class="preview-info">
          <div class="eyebrow"><img src="souvenir-settings-assets/icons/gift.svg" alt="">本月小队纪念品</div>
          <h3>小凤暖心纪念杯 <span class="limit">限量 30 份</span></h3>
          <p>完成条件即可申请领取</p>
          <small><img class="avatar-strip" src="souvenir-settings-assets/images/avatar-strip.png" alt="">已有 <b>18</b> 人申请</small>
        </div>
        <div class="preview-action"><button data-action="finish">去完成</button><p>剩余 <b>12</b> 份</p></div>
      </section>
    </section>
    <button class="save" data-action="save"><img src="souvenir-settings-assets/icons/save.svg" alt="">保存纪念品设置</button>
    <p class="safe"><img src="souvenir-settings-assets/icons/lock.svg" alt="">设置仅队长可见，修改后立即生效</p>
  </main>
  <div class="toast" id="toast"></div>
  <script>
    const toast = document.getElementById('toast');
    function showToast(text){{ toast.textContent=text; toast.classList.add('show'); clearTimeout(window.__t); window.__t=setTimeout(()=>toast.classList.remove('show'),1400); }}
    document.addEventListener('click', event => {{
      const link = event.target.closest('[data-link]');
      if(link){{ location.href = link.dataset.link; return; }}
      const action = event.target.closest('[data-action]');
      if(action){{ const map={{upload:'选择纪念品图片',minus:'数量已减少',plus:'数量已增加',edit:'打开领取条件设置',toggle:'开关已切换',preview:'预览纪念品卡片',finish:'队员侧完成入口',save:'纪念品设置已保存'}}; showToast(map[action.dataset.action] || '已处理'); }}
    }});
  </script>
</body>
</html>
"""

(ROOT / "souvenir-settings.html").write_text(html, encoding="utf-8")
print(ROOT / "souvenir-settings.html")
