from pathlib import Path
import shutil
import zipfile

import clr

clr.AddReference("System.Drawing")
from System.Drawing import Bitmap, Rectangle  # noqa: E402
from System.Drawing.Imaging import ImageFormat  # noqa: E402


BASE = Path(__file__).resolve().parents[1]
REF = BASE / "outputs/kanzhong-complete-original-design-pngs/11-feedback.png"
ROOT = BASE / "outputs/kanzhong-standard-mobile-suite"
ASSETS = ROOT / "feedback-assets"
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

shutil.copy2(REF, ASSETS / "reference-11-feedback.png")
crop_png(REF, IMG_DIR / "product-shampoo.png", (54, 138, 194, 210))
crop_png(REF, IMG_DIR / "bonus-gift.png", (642, 250, 138, 72))
crop_png(REF, IMG_DIR / "certificate-medal.png", (82, 1562, 116, 116))

icons = {
    "back.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 36 36" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 7 11 18l11 11"/></svg>',
    "info.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"><circle cx="21" cy="21" r="16"/><path d="M21 19v10M21 13h.1"/></svg>',
    "star.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><circle cx="24" cy="24" r="18" fill="#f5a43a"/><path d="m24 12 4 8 9 1-7 6 2 9-8-4-8 4 2-9-7-6 9-1 4-8Z" fill="#fff"/></svg>',
    "check.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42"><circle cx="21" cy="21" r="18" fill="#ff5b55"/><path d="m13 21 5 5 11-13" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "camera.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 72 72"><rect x="13" y="20" width="46" height="38" rx="10" fill="#ff941f"/><path d="M26 20h20l-4-8H30l-4 8Z" fill="#ff941f"/><circle cx="36" cy="40" r="10" fill="none" stroke="#fff" stroke-width="5"/></svg>',
    "shield.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42" fill="none" stroke="#9c928d" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="M21 5 35 10v11c0 10-6 16-14 21C13 37 7 31 7 21V10l14-5Z"/><path d="m15 22 4 4 8-10"/></svg>',
    "send.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 54 54" fill="none"><path d="M47 8 8 26l16 6 7 15L47 8Z" fill="#fff"/><path d="m24 32 23-24" stroke="#ff4a45" stroke-width="3" stroke-linecap="round"/></svg>',
    "arrow.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 36 36" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="m13 8 10 10-10 10"/></svg>',
}
for name, text in icons.items():
    (ICON_DIR / name).write_text(text, encoding="utf-8")

html = r'''<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>写真实反馈</title>
  <style>
    *{box-sizing:border-box}body{margin:0;background:#fff6ef;color:#2b1510;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",Arial,sans-serif}button,textarea{font:inherit}button{border:0;background:transparent;cursor:pointer}.phone{width:min(100%,852px);margin:0 auto;min-height:100vh;padding:36px 30px 40px;background:linear-gradient(135deg,#fffaf7 0%,#fff 50%,#fff4eb 100%)}.topbar{display:grid;grid-template-columns:68px 1fr 150px;align-items:center}.back{width:48px;height:48px}.back img{width:48px;height:48px}.topbar h1{text-align:center;margin:0;font-size:34px;font-weight:950}.guide{height:50px;border:1px solid #efcdb7;border-radius:999px;color:#5b2b20;background:#fff8f3;font-size:20px;display:flex;align-items:center;justify-content:center;gap:7px}.guide img{width:25px;height:25px}
    .product-card{margin-top:26px;border:1px solid #eee0d7;border-radius:18px;background:#fff;box-shadow:0 12px 28px rgba(116,55,25,.08);padding:22px 24px 18px}.product-main{display:grid;grid-template-columns:196px 1fr;gap:26px}.product-img{width:194px;height:210px;border-radius:12px;object-fit:cover}.product h2{margin:6px 0 12px;font-size:28px}.product h2 span{color:#b54a2a;font-size:22px}.product p{margin:0 0 18px;color:#675d58;font-size:22px}.bonus{border:1px solid #f1d5b7;border-radius:14px;background:#fff8ed;min-height:110px;display:grid;grid-template-columns:1fr 150px;align-items:center;padding:16px 22px}.bonus label{color:#b76a28;font-size:20px}.bonus b{display:block;color:#ef4f52;font-size:48px}.bonus img{width:138px;height:72px;object-fit:cover}.product-foot{margin-top:18px;border-top:1px solid #f0e5df;padding-top:16px;display:flex;align-items:center;justify-content:space-between;color:#675d58;font-size:21px}.product-foot img{width:30px;height:30px;vertical-align:-8px}.product-foot b{color:#ef4f52;margin:0 6px}.rule{color:#7a6d67}.rule:after{content:"›";font-size:32px;vertical-align:-4px;margin-left:10px}
    .form-card{margin-top:22px;border-radius:18px;background:rgba(255,255,255,.96);border:1px solid #eee0d7;box-shadow:0 12px 30px rgba(116,55,25,.08);padding:26px}.block{padding:0 0 24px;margin-bottom:24px;border-bottom:1px solid #eee7e3}.block:last-child{margin-bottom:0}.label{display:block;font-size:25px;font-weight:950;margin-bottom:18px}.req{color:#ef4f52}.options{display:grid;grid-template-columns:repeat(4,1fr);gap:18px}.option{height:66px;border:1px solid #ded8d4;border-radius:999px;background:#fff;color:#3f342f;font-size:21px;position:relative}.option.active{border-color:#ef4f52;color:#ef4f52;background:#fff8f6}.option.active:after{content:"";position:absolute;right:-4px;top:-8px;width:34px;height:34px;background:url("feedback-assets/icons/check.svg") center/contain no-repeat}.textarea{width:100%;height:162px;border:1px solid #ded8d4;border-radius:12px;background:#fff;outline:0;resize:none;padding:22px;font-size:20px;line-height:1.6;color:#332a26}.count{text-align:right;color:#918985;margin-top:-34px;padding-right:18px;font-size:18px}.recommend-options{display:grid;grid-template-columns:repeat(3,1fr);gap:28px}.rec{height:62px;border:1px solid #ded8d4;border-radius:999px;background:#fff;color:#3f342f;font-size:21px;position:relative}.rec.active{border-color:#ef4f52;color:#ef4f52;background:#fff8f6}.rec.active:after{content:"";position:absolute;right:22px;top:14px;width:34px;height:34px;background:url("feedback-assets/icons/check.svg") center/contain no-repeat}.upload-list{border:1px solid #f0dfd4;border-radius:14px;overflow:hidden;background:#fff}.upload-row{min-height:104px;display:grid;grid-template-columns:88px 1fr 110px 140px;align-items:center;gap:16px;padding:16px 24px;border-bottom:1px solid #eee7e3}.upload-row:last-child{border-bottom:0}.upload-row img.ico{width:66px;height:66px}.upload-row h3{margin:0 0 8px;font-size:22px}.upload-row p{margin:0;color:#7d746f;font-size:18px}.points{height:36px;border-radius:8px;background:#fff1ed;color:#ef4f52;font-size:18px;display:grid;place-items:center}.upload-btn{height:46px;border:1px solid #ef4f52;border-radius:999px;color:#ef4f52;background:#fff;font-size:20px}.privacy{grid-column:2/5;display:flex;align-items:center;gap:8px;color:#7d746f;font-size:17px}.privacy img{width:24px;height:24px}.certificate{margin-top:22px;border:1px solid #f0dfd4;border-radius:14px;background:#fff8ef;display:grid;grid-template-columns:120px 1fr 170px 36px;align-items:center;gap:16px;padding:18px 20px}.certificate img.medal{width:108px;height:108px}.certificate h3{margin:0 0 10px;font-size:25px}.certificate p{margin:0;color:#5e5550;font-size:19px}.progress b{font-size:36px;color:#6b2e1e}.bar{width:132px;height:8px;border-radius:999px;background:#e8dfd8;margin-top:10px;overflow:hidden}.bar i{display:block;width:66%;height:100%;background:#ef4f52;border-radius:999px}.arrow{width:30px;height:30px}.submit{width:100%;height:90px;margin-top:22px;border-radius:999px;background:linear-gradient(135deg,#ff5f59,#ef2528);color:#fff;font-size:32px;font-weight:950;display:flex;align-items:center;justify-content:center;gap:16px;box-shadow:0 14px 28px rgba(239,79,82,.18)}.submit img{width:42px;height:42px}.safe{margin-top:18px;display:flex;align-items:center;justify-content:center;gap:10px;color:#9a928e;font-size:19px}.safe img{width:24px;height:24px}.toast{position:fixed;left:50%;bottom:34px;transform:translateX(-50%) translateY(12px);opacity:0;background:rgba(45,25,18,.88);color:#fff;border-radius:999px;padding:10px 16px;transition:.2s;pointer-events:none}.toast.show{opacity:1;transform:translateX(-50%) translateY(0)}
    @media(max-width:680px){.phone{padding:24px 16px 34px}.topbar{grid-template-columns:44px 1fr 118px}.topbar h1{font-size:26px}.guide{font-size:16px}.product-main{grid-template-columns:116px 1fr;gap:14px}.product-img{width:112px;height:124px}.product h2{font-size:21px}.product p{font-size:16px}.bonus{grid-template-columns:1fr 90px}.bonus b{font-size:34px}.bonus img{width:90px}.product-foot{font-size:16px}.options{grid-template-columns:repeat(2,1fr)}.recommend-options{gap:10px}.rec{font-size:16px}.upload-row{grid-template-columns:62px 1fr 76px 98px;padding:12px}.points,.upload-btn{font-size:15px}.certificate{grid-template-columns:78px 1fr 88px 24px}.certificate img.medal{width:72px;height:72px}.certificate h3{font-size:20px}.bar{width:80px}.submit{height:72px;font-size:24px}}
  </style>
</head>
<body>
  <main class="phone">
    <header class="topbar"><button class="back" data-link="team.html"><img src="feedback-assets/icons/back.svg" alt=""></button><h1>写真实反馈</h1><button class="guide" data-action="guide"><img src="feedback-assets/icons/info.svg" alt="">反馈指南</button></header>
    <section class="product-card"><div class="product-main"><img class="product-img" src="feedback-assets/images/product-shampoo.png" alt=""><div class="product"><h2>氨基酸柔顺洗发水套装 · <span>小凤小队</span></h2><p>温和清洁 · 柔顺蓬松不毛躁</p><div class="bonus"><div><label>本产品榜奖金池</label><b>¥1,000</b></div><img src="feedback-assets/images/bonus-gift.png" alt=""></div></div></div><div class="product-foot"><span><img src="feedback-assets/icons/star.svg" alt=""> 完成后 <b>+20</b> 贡献，可推进真实体验官证书</span><button class="rule" data-action="rules">规则说明</button></div></section>
    <section class="form-card">
      <div class="block"><label class="label">用了多久 <span class="req">*</span></label><div class="options"><button class="option">1周内</button><button class="option active">1个月</button><button class="option">3个月</button><button class="option">半年以上</button></div></div>
      <div class="block"><label class="label">喜欢哪里 <span class="req">*</span></label><textarea class="textarea" maxlength="300" placeholder="说说最满意的地方，如使用感受、效果、成分、香味、包装等"></textarea><div class="count">0/300</div></div>
      <div class="block"><label class="label">不满意哪里 <small>（选填）</small></label><textarea class="textarea" maxlength="300" placeholder="说说有待改进的地方"></textarea><div class="count">0/300</div></div>
      <div class="block"><label class="label">会推荐给朋友吗 <span class="req">*</span></label><div class="recommend-options"><button class="rec active">会</button><button class="rec">不确定</button><button class="rec">不会</button></div></div>
      <div class="upload-list"><div class="upload-row"><img class="ico" src="feedback-assets/icons/camera.svg" alt=""><div><h3>产品实拍 <span class="req">*</span></h3><p>上传正在使用的产品照片</p></div><span class="points">+10 贡献</span><button class="upload-btn" data-action="photo">上传照片</button></div><div class="upload-row"><img class="ico" src="feedback-assets/icons/camera.svg" alt=""><div><h3>购物截图 <small>（选填）</small></h3><p>上传后更容易通过认证</p></div><span class="points">+10 贡献</span><button class="upload-btn" data-action="receipt">上传截图</button><div class="privacy"><img src="feedback-assets/icons/shield.svg" alt="">购物截图可遮挡姓名、手机号、地址等隐私信息</div></div></div>
      <button class="certificate" data-action="certificate"><img class="medal" src="feedback-assets/images/certificate-medal.png" alt=""><div><h3>真实体验官证书 <img src="feedback-assets/icons/info.svg" style="width:24px;height:24px;vertical-align:-4px" alt=""></h3><p>再完成 1 条真实反馈即可申请证书</p></div><div class="progress"><b>2/3</b><div class="bar"><i></i></div></div><img class="arrow" src="feedback-assets/icons/arrow.svg" alt=""></button>
    </section>
    <button class="submit" data-action="submit"><img src="feedback-assets/icons/send.svg" alt="">提交真实反馈</button>
    <div class="safe"><img src="feedback-assets/icons/shield.svg" alt="">我们将严格保护你的个人信息安全</div>
  </main>
  <div class="toast" id="toast"></div>
  <script>
    const toast=document.getElementById('toast');function showToast(t){toast.textContent=t;toast.classList.add('show');clearTimeout(window.__t);window.__t=setTimeout(()=>toast.classList.remove('show'),1500)}
    document.querySelectorAll('.textarea').forEach(t=>t.addEventListener('input',e=>{e.target.nextElementSibling.textContent=e.target.value.length+'/300'}));
    document.addEventListener('click',e=>{const link=e.target.closest('[data-link]');if(link){location.href=link.dataset.link;return}const opt=e.target.closest('.option');if(opt){opt.parentElement.querySelectorAll('.option').forEach(x=>x.classList.remove('active'));opt.classList.add('active');showToast('已选择使用时长');return}const rec=e.target.closest('.rec');if(rec){rec.parentElement.querySelectorAll('.rec').forEach(x=>x.classList.remove('active'));rec.classList.add('active');showToast('已选择推荐意愿');return}const btn=e.target.closest('[data-action]');if(!btn)return;const map={guide:'打开反馈指南',rules:'查看规则说明',photo:'选择产品照片',receipt:'选择购物截图',certificate:'查看证书进度',submit:'已提交真实反馈'};showToast(map[btn.dataset.action]||'已点击');});
  </script>
</body>
</html>'''

(ROOT / "feedback.html").write_text(html, encoding="utf-8")
(ASSETS / "asset-manifest.txt").write_text(
    "\n".join(
        ["reference-11-feedback.png"]
        + [f"images/{p.name}" for p in sorted(IMG_DIR.glob("*"))]
        + [f"icons/{p.name}" for p in sorted(ICON_DIR.glob("*"))]
    ),
    encoding="utf-8",
)

team_html = ROOT / "team.html"
if team_html.exists():
    text = team_html.read_text(encoding="utf-8")
    marker = "document.addEventListener('click',"
    intercept = "if (e.target.closest('[data-action=\"feedback\"]')) { location.href='feedback.html'; return; }"
    if marker in text and "feedback.html" not in text:
        text = text.replace(
            marker,
            f"document.addEventListener('click', e => {{ {intercept} }});\n    " + marker,
            1,
        )
        team_html.write_text(text, encoding="utf-8")

zip_path = BASE / "outputs/kanzhong-standard-mobile-suite.zip"
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
    for path in ROOT.rglob("*"):
        if path.is_file():
            zf.write(path, path.relative_to(ROOT.parent))

print("feedback html:", ROOT / "feedback.html")
print("assets:", ASSETS)
print("zip:", zip_path, zip_path.stat().st_size)
