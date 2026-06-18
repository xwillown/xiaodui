from pathlib import Path
import shutil
import zipfile

import clr

clr.AddReference("System.Drawing")
from System.Drawing import Bitmap, Rectangle  # noqa: E402
from System.Drawing.Imaging import ImageFormat  # noqa: E402


BASE = Path(__file__).resolve().parents[1]
REF = BASE / "outputs/kanzhong-complete-original-design-pngs/10-recommend-product.png"
ROOT = BASE / "outputs/kanzhong-standard-mobile-suite"
ASSETS = ROOT / "recommend-product-assets"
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

shutil.copy2(REF, ASSETS / "reference-10-recommend-product.png")
crop_png(REF, IMG_DIR / "leader-avatar.png", (56, 240, 120, 120))
crop_png(REF, IMG_DIR / "top-avatar.png", (775, 31, 54, 54))
crop_png(REF, IMG_DIR / "flower-bg.png", (803, 230, 49, 170))

icons = {
    "back.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 36 36" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 7 11 18l11 11"/></svg>',
    "crown.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42"><path d="M8 14l8 8 5-12 5 12 8-8-3 18H11L8 14Z" fill="#e8952f"/><circle cx="8" cy="14" r="3" fill="#f5b65a"/><circle cx="21" cy="10" r="3" fill="#f5b65a"/><circle cx="34" cy="14" r="3" fill="#f5b65a"/></svg>',
    "light.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 56 56" fill="none" stroke="#e8952f" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M20 30c-4-3-6-7-6-12 0-8 6-13 14-13s14 5 14 13c0 5-2 9-6 12-2 2-3 4-3 7H23c0-3-1-5-3-7Z"/><path d="M23 44h10M24 50h8M28 1v4M8 10l4 4M48 10l-4 4M4 28h6M46 28h6"/></svg>',
    "camera.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 70 70"><rect x="13" y="22" width="44" height="35" rx="9" fill="#ff6b64"/><path d="M25 22h20l-4-7H29l-4 7Z" fill="#ff6b64"/><circle cx="35" cy="40" r="10" fill="none" stroke="#fff" stroke-width="5"/></svg>',
    "image.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 70 70" fill="none" stroke="#c9c9c9" stroke-width="4" stroke-linejoin="round"><rect x="17" y="18" width="36" height="34" rx="4"/><circle cx="28" cy="29" r="4"/><path d="m19 49 12-13 8 8 6-7 8 10"/></svg>',
    "check.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42"><circle cx="21" cy="21" r="18" fill="#ff5b55"/><path d="m13 21 5 5 11-13" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "shield.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 72 72"><circle cx="36" cy="36" r="32" fill="#fff1df"/><path d="M36 10 56 18v17c0 14-8 23-20 29-12-6-20-15-20-29V18l20-8Z" fill="#e9a13a"/><path d="m27 36 6 6 13-15" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "send.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 54 54" fill="none"><path d="M47 8 8 26l16 6 7 15L47 8Z" fill="#fff"/><path d="m24 32 23-24" stroke="#ff4a45" stroke-width="3" stroke-linecap="round"/></svg>',
    "down.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="m9 12 7 7 7-7"/></svg>',
}
for name, text in icons.items():
    (ICON_DIR / name).write_text(text, encoding="utf-8")

html = r'''<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>推荐产品</title>
  <style>
    *{box-sizing:border-box}body{margin:0;background:#fff6ef;color:#2b1510;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",Arial,sans-serif}button,input,textarea{font:inherit}button{border:0;background:transparent;cursor:pointer}.phone{width:min(100%,852px);margin:0 auto;min-height:100vh;padding:34px 30px 48px;position:relative;background:linear-gradient(135deg,#fffaf7 0%,#fff 48%,#fff3ea 100%);overflow:hidden}.topbar{display:grid;grid-template-columns:68px 1fr 174px;align-items:center}.back{width:48px;height:48px;color:#2b1510}.back img{width:48px;height:48px}.topbar h1{margin:0;text-align:center;font-size:34px;font-weight:950}.team-pill{height:54px;border-radius:999px;background:#fff0e5;color:#d94a2b;font-size:22px;font-weight:850;display:flex;align-items:center;justify-content:center;gap:8px}.team-pill img{width:48px;height:48px;border-radius:50%;object-fit:cover;border:2px solid #f2c9b0}
    .tip{margin-top:28px;height:72px;border:1px solid #f0d8c7;border-radius:16px;background:#fff8ef;display:flex;align-items:center;gap:16px;padding:0 26px;font-size:22px;color:#5b2b20}.tip img{width:38px;height:38px}.team-card{margin-top:22px;border-radius:18px;background:rgba(255,255,255,.95);border:1px solid #eee0d7;box-shadow:0 12px 28px rgba(116,55,25,.08);padding:24px 28px;display:grid;grid-template-columns:130px 1fr 150px 150px;align-items:center;gap:22px;position:relative;overflow:hidden}.flower{position:absolute;right:0;top:0;width:76px;height:170px;object-fit:cover;opacity:.58;mask-image:linear-gradient(90deg,transparent 0%,#000 72%);-webkit-mask-image:linear-gradient(90deg,transparent 0%,#000 72%);pointer-events:none}.leader-avatar,.team-info,.stat{position:relative;z-index:2}.leader-avatar{width:120px;height:120px;border-radius:50%;object-fit:cover}.team-info h2{margin:0 0 12px;font-size:29px}.leader-tag{display:inline-flex;align-items:center;gap:5px;height:34px;border:1px solid #f1cfa8;border-radius:999px;background:#fff7ed;color:#d88926;font-size:20px;padding:0 10px;margin-left:8px}.leader-tag img{width:22px;height:22px}.team-info p{margin:0;color:#675d58;font-size:20px}.stat{text-align:center;border-left:1px solid #eadfd8}.stat label{display:block;font-size:21px;color:#3f342f;margin-bottom:12px}.stat b{font-size:32px}.stat b.red{color:#ef4f52}
    .form-card{margin-top:28px;border-radius:18px;background:rgba(255,255,255,.96);border:1px solid #eee0d7;box-shadow:0 12px 30px rgba(116,55,25,.08);padding:30px}.field{display:grid;grid-template-columns:210px 1fr;align-items:center;gap:14px;padding:22px 0;border-bottom:1px solid #eee7e3}.field:first-child{padding-top:0}.field label{font-size:25px;font-weight:900;white-space:nowrap}.field small{font-size:20px;font-weight:400;color:#4f4541}.req{color:#ef4f52}.input,.select,.textarea{width:100%;border:1px solid #ded8d4;border-radius:12px;background:#fff;color:#332a26;font-size:22px;outline:0}.input,.select{height:64px;padding:0 20px}.select{display:flex;align-items:center;justify-content:space-between;color:#a29a96}.select img{width:26px;height:26px}.image-field{display:block;padding:28px 0;border-bottom:1px solid #eee7e3}.image-title{display:flex;align-items:center;gap:14px;margin-bottom:24px}.image-title label{font-size:25px;font-weight:900}.image-title span{color:#7b726e;font-size:19px}.uploads{display:grid;grid-template-columns:140px repeat(4,1fr);gap:18px}.upload,.placeholder{height:162px;border:1px solid #eadfd8;border-radius:12px;background:#fff;display:grid;place-items:center;color:#b4afac}.upload{border-style:dashed;border-color:#ffb1ad;color:#9c3b25}.upload img{width:62px;height:62px}.upload b{display:block;margin-top:8px;font-size:20px}.placeholder img{width:58px;height:58px}.textarea{height:192px;padding:22px;resize:none;line-height:1.65}.count{text-align:right;color:#aaa19d;margin-top:-30px;padding-right:16px;font-size:18px}.relation{display:flex;gap:24px;align-items:center}.chip{height:54px;min-width:156px;border-radius:999px;border:1px solid #ded8d4;background:#fff;color:#3f342f;font-size:21px;display:flex;align-items:center;justify-content:center;gap:8px}.chip.active{border-color:#ef4f52;color:#ef4f52;background:#fff8f6}.chip img{width:28px;height:28px}.check-box{margin-top:24px;border:1px solid #f0d8c7;border-radius:14px;background:#fff8ef;display:grid;grid-template-columns:72px 1fr 28px;align-items:center;gap:12px;padding:18px 22px}.check-box img{width:58px;height:58px}.check-box h3{margin:0 0 6px;font-size:22px}.check-box p{margin:0;color:#6c625d;font-size:18px}.check-box:after{content:"";width:14px;height:14px;border-right:2px solid #a25722;border-bottom:2px solid #a25722;transform:rotate(-45deg)}
    .submit{width:100%;height:90px;margin-top:28px;border-radius:999px;background:linear-gradient(135deg,#ff5f59,#ef2528);color:#fff;font-size:32px;font-weight:950;display:flex;align-items:center;justify-content:center;gap:16px;box-shadow:0 14px 28px rgba(239,79,82,.18)}.submit img{width:42px;height:42px}.toast{position:fixed;left:50%;bottom:34px;transform:translateX(-50%) translateY(12px);opacity:0;background:rgba(45,25,18,.88);color:#fff;border-radius:999px;padding:10px 16px;transition:.2s;pointer-events:none}.toast.show{opacity:1;transform:translateX(-50%) translateY(0)}
    @media(max-width:680px){.phone{padding:24px 16px 36px}.topbar{grid-template-columns:44px 1fr 126px}.topbar h1{font-size:26px}.team-pill{font-size:17px;height:44px}.team-pill img{width:38px;height:38px}.tip{height:auto;min-height:60px;font-size:17px;padding:12px 16px}.team-card{grid-template-columns:86px 1fr 80px 80px;padding:18px;gap:10px}.leader-avatar{width:82px;height:82px}.team-info h2{font-size:22px}.leader-tag{font-size:15px;height:26px}.team-info p{font-size:15px}.stat label{font-size:15px}.stat b{font-size:23px}.field{grid-template-columns:1fr;gap:10px;padding:18px 0}.field label,.image-title label{font-size:21px}.input,.select{height:54px;font-size:17px}.uploads{grid-template-columns:repeat(3,1fr);gap:10px}.upload,.placeholder{height:110px}.relation{gap:10px}.chip{min-width:0;flex:1;font-size:16px}.submit{height:72px;font-size:24px}.check-box h3{font-size:18px}.check-box p{font-size:15px}}
  </style>
</head>
<body>
  <main class="phone">
    <header class="topbar"><button class="back" data-link="team.html"><img src="recommend-product-assets/icons/back.svg" alt=""></button><h1>推荐产品</h1><button class="team-pill" data-action="team">小凤小队 <img src="recommend-product-assets/images/top-avatar.png" alt=""></button></header>
    <section class="tip"><img src="recommend-product-assets/icons/light.svg" alt="">推荐你正在用或觉得值得的小物，队长确认后可进入产品库。</section>
    <section class="team-card"><img class="flower" src="recommend-product-assets/images/flower-bg.png" alt=""><img class="leader-avatar" src="recommend-product-assets/images/leader-avatar.png" alt=""><div class="team-info"><h2>小凤小队 <span class="leader-tag"><img src="recommend-product-assets/icons/crown.svg" alt="">队长</span></h2><p>一起推荐好物，认真反馈拿认可</p></div><div class="stat"><label>本月活动产品</label><b><span class="red">8</span>/10</b></div><div class="stat"><label>产品库</label><b>36 个</b></div></section>
    <section class="form-card">
      <div class="field"><label>产品名称 <span class="req">*</span></label><input class="input" placeholder="请填写产品名称"></div>
      <div class="field"><label>产品品类 <span class="req">*</span></label><button class="select" data-action="category"><span>请选择产品品类</span><img src="recommend-product-assets/icons/down.svg" alt=""></button></div>
      <div class="image-field"><div class="image-title"><label>产品图片 <span class="req">*</span></label><span>请上传清晰图片，最多6张</span></div><div class="uploads"><button class="upload" data-action="upload"><div><img src="recommend-product-assets/icons/camera.svg" alt=""><b>上传图片</b></div></button><button class="placeholder" data-action="upload"><img src="recommend-product-assets/icons/image.svg" alt=""></button><button class="placeholder" data-action="upload"><img src="recommend-product-assets/icons/image.svg" alt=""></button><button class="placeholder" data-action="upload"><img src="recommend-product-assets/icons/image.svg" alt=""></button><button class="placeholder" data-action="upload"><img src="recommend-product-assets/icons/image.svg" alt=""></button></div></div>
      <div class="field"><label>购买渠道 <small>（选填）</small></label><button class="select" data-action="channel"><span>例如：天猫 / 京东 / 线下门店等</span></button></div>
      <div class="field"><label>参考价格 <small>（选填）</small></label><input class="input" placeholder="例如：￥89 / 129元"></div>
      <div class="field" style="display:block"><label>推荐理由 <span class="req">*</span></label><textarea class="textarea" maxlength="300" placeholder="为什么想推荐给小队？&#10;例如：使用体验、适合人群、推荐亮点等"></textarea><div class="count">0/300</div></div>
      <div class="field"><label>与我的关系 <span class="req">*</span></label><div class="relation"><button class="chip active" data-chip><img src="recommend-product-assets/icons/check.svg" alt="">我用过</button><button class="chip" data-chip>想买</button><button class="chip" data-chip>朋友推荐</button></div></div>
      <button class="check-box" data-action="check"><img src="recommend-product-assets/icons/shield.svg" alt=""><div><h3>提交前会自动检查是否已被其他小队录入</h3><p>若已存在，队长会告知你参与现有产品的活动</p></div></button>
    </section>
    <button class="submit" data-action="submit"><img src="recommend-product-assets/icons/send.svg" alt="">提交给队长确认</button>
  </main>
  <div class="toast" id="toast"></div>
  <script>
    const toast=document.getElementById('toast');function showToast(t){toast.textContent=t;toast.classList.add('show');clearTimeout(window.__t);window.__t=setTimeout(()=>toast.classList.remove('show'),1500)}
    document.querySelector('.textarea').addEventListener('input',e=>{document.querySelector('.count').textContent=e.target.value.length+'/300'});
    document.addEventListener('click',e=>{const link=e.target.closest('[data-link]');if(link){location.href=link.dataset.link;return}const chip=e.target.closest('[data-chip]');if(chip){document.querySelectorAll('[data-chip]').forEach(c=>{c.classList.remove('active');c.querySelector('img')?.remove()});chip.classList.add('active');chip.insertAdjacentHTML('afterbegin','<img src="recommend-product-assets/icons/check.svg" alt="">');showToast('已选择关系');return}const btn=e.target.closest('[data-action]');if(!btn)return;const map={team:'切换小队',category:'选择产品品类',upload:'选择图片上传',channel:'填写购买渠道',check:'会在提交前自动检查',submit:'已提交给队长确认'};showToast(map[btn.dataset.action]||'已点击');});
  </script>
</body>
</html>'''

(ROOT / "recommend-product.html").write_text(html, encoding="utf-8")
(ASSETS / "asset-manifest.txt").write_text(
    "\n".join(
        ["reference-10-recommend-product.png"]
        + [f"images/{p.name}" for p in sorted(IMG_DIR.glob("*"))]
        + [f"icons/{p.name}" for p in sorted(ICON_DIR.glob("*"))]
    ),
    encoding="utf-8",
)

team_html = ROOT / "team.html"
if team_html.exists():
    text = team_html.read_text(encoding="utf-8")
    marker = "document.addEventListener('click',"
    intercept = "if (e.target.closest('[data-action=\"recommend\"]')) { location.href='recommend-product.html'; return; }"
    if marker in text and "recommend-product.html" not in text:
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

print("recommend product html:", ROOT / "recommend-product.html")
print("assets:", ASSETS)
print("zip:", zip_path, zip_path.stat().st_size)
