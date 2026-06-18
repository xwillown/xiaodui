from pathlib import Path
import shutil
import zipfile

import clr

clr.AddReference("System.Drawing")
from System.Drawing import Bitmap, Rectangle  # noqa: E402
from System.Drawing.Imaging import ImageFormat  # noqa: E402


BASE = Path(__file__).resolve().parents[1]
REF = BASE / "outputs/kanzhong-complete-original-design-pngs/13-certificate.png"
ROOT = BASE / "outputs/kanzhong-standard-mobile-suite"
ASSETS = ROOT / "certificate-assets"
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

shutil.copy2(REF, ASSETS / "reference-13-certificate.png")
crop_png(REF, IMG_DIR / "recipient-avatar.png", (371, 344, 112, 112))
crop_png(REF, IMG_DIR / "gold-seal.png", (616, 532, 150, 178))
crop_png(REF, IMG_DIR / "flower-left.png", (34, 378, 178, 310))
crop_png(REF, IMG_DIR / "purple-badge.png", (66, 1144, 112, 112))
crop_png(REF, IMG_DIR / "gold-small-seal.png", (181, 1587, 66, 86))
crop_png(REF, IMG_DIR / "purple-small-seal.png", (401, 1586, 66, 86))

icons = {
    "back.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 36 36" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 7 11 18l11 11"/></svg>',
    "save.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44" fill="none" stroke="currentColor" stroke-width="2.7" stroke-linecap="round" stroke-linejoin="round"><path d="M22 4v24"/><path d="m12 18 10 10 10-10"/><path d="M8 32v6h28v-6"/></svg>',
    "share.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44" fill="none" stroke="currentColor" stroke-width="2.7" stroke-linecap="round" stroke-linejoin="round"><path d="M28 8h8v8"/><path d="M20 24 36 8"/><path d="M34 24v12H8V10h12"/></svg>',
    "crown.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><path d="M12 25l12 10 8-20 8 20 12-10-5 24H17l-5-24Z" fill="#d9952e"/><circle cx="12" cy="25" r="4" fill="#f3ba55"/><circle cx="32" cy="15" r="4" fill="#f3ba55"/><circle cx="52" cy="25" r="4" fill="#f3ba55"/></svg>',
    "check-green.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42"><circle cx="21" cy="21" r="18" fill="#55b963"/><path d="m13 21 5 5 11-13" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "download.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M21 7v20"/><path d="m13 20 8 8 8-8"/><path d="M10 33h22"/></svg>',
    "share-red.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42" fill="none" stroke="#ef4f52" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="21" r="4"/><circle cx="30" cy="11" r="4"/><circle cx="30" cy="31" r="4"/><path d="m16 19 10-6M16 23l10 6"/></svg>',
    "calendar.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 56 56"><rect x="13" y="15" width="30" height="32" rx="5" fill="#a981e4"/><path d="M19 10v10M37 10v10M18 27h20M18 35h14" stroke="#fff" stroke-width="4" stroke-linecap="round"/></svg>',
    "shield.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 56 56"><circle cx="28" cy="28" r="24" fill="#e9a13a"/><path d="M28 9 44 16v13c0 11-7 18-16 23-9-5-16-12-16-23V16l16-7Z" fill="#f0aa3f"/><path d="m20 29 5 5 11-14" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "lock.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 56 56" fill="none" stroke="#999" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><rect x="14" y="25" width="28" height="23" rx="4"/><path d="M20 25v-7a8 8 0 0 1 16 0v7"/></svg>',
}
for name, text in icons.items():
    (ICON_DIR / name).write_text(text, encoding="utf-8")

html = r'''<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>荣誉证书</title>
  <style>
    *{box-sizing:border-box}body{margin:0;background:#fff6ef;color:#2b1510;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",Arial,sans-serif}button{font:inherit;border:0;background:transparent;cursor:pointer}.phone{width:min(100%,852px);margin:0 auto;min-height:100vh;padding:36px 32px 36px;background:linear-gradient(135deg,#fffaf7 0%,#fff 50%,#fff4eb 100%)}.topbar{display:grid;grid-template-columns:68px 1fr 130px;align-items:center}.back{width:48px;height:48px}.back img{width:48px;height:48px}.topbar h1{margin:0;text-align:center;font-size:34px;font-weight:950}.top-actions{display:flex;justify-content:flex-end;gap:24px}.top-actions button{display:grid;place-items:center;color:#2b1510;font-size:16px}.top-actions img{width:34px;height:34px}
    .certificate{margin-top:22px;border:1px solid #f0b66f;border-radius:16px;background:linear-gradient(135deg,#fffdf9,#fff7ed);min-height:580px;position:relative;overflow:hidden;box-shadow:0 12px 28px rgba(116,55,25,.09);padding:34px 44px;text-align:center}.certificate:before{content:"";position:absolute;inset:16px;border:1px solid #e8b66d;border-radius:8px}.flower{position:absolute;left:0;bottom:14px;width:178px;height:310px;object-fit:cover;opacity:.9}.seal{position:absolute;right:50px;bottom:28px;width:150px;height:178px}.cert-content{position:relative;z-index:2}.crown{width:58px;height:58px;margin:0 auto 12px}.cert-title{font-size:52px;color:#87520f;margin:0 0 10px;font-weight:950;letter-spacing:2px}.grant{font-size:24px;color:#7b4b16}.avatar-wrap{width:120px;height:120px;border-radius:50%;margin:14px auto 14px;position:relative}.avatar-wrap:before,.avatar-wrap:after{content:"";position:absolute;top:18px;width:62px;height:90px;border:3px solid #d9a34b;border-color:#d9a34b transparent transparent #d9a34b;border-radius:50%;opacity:.7}.avatar-wrap:before{left:-54px;transform:rotate(-24deg)}.avatar-wrap:after{right:-54px;transform:scaleX(-1) rotate(-24deg)}.avatar{width:120px;height:120px;border-radius:50%;object-fit:cover;border:4px solid #e0aa55}.name{font-size:42px;color:#7a4213;font-weight:950;margin:0}.team{font-size:24px;color:#7a4213;margin:8px 0 20px}.date{font-size:23px;color:#6b3e16;margin-bottom:18px}.thanks{font-size:22px;color:#7a4213}.ornate-line{width:280px;height:1px;background:#d9a34b;margin:0 auto 14px;position:relative}.ornate-line:before,.ornate-line:after{content:"";position:absolute;top:-4px;width:8px;height:8px;background:#d9a34b;border-radius:50%}.ornate-line:before{left:0}.ornate-line:after{right:0}
    .card{margin-top:18px;border-radius:16px;background:rgba(255,255,255,.95);border:1px solid #eee0d7;box-shadow:0 12px 28px rgba(116,55,25,.07);padding:24px 28px}.conditions h2{text-align:center;margin:-4px 0 18px;color:#8a561d;font-size:26px}.condition-row{height:54px;display:grid;grid-template-columns:58px 1fr 100px;align-items:center;border-bottom:1px solid #eee7e3;font-size:21px}.condition-row:last-of-type{border-bottom:0}.condition-row img{width:32px;height:32px}.condition-row span:last-child{color:#2aa046}.action-row{display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:22px}.primary,.secondary{height:68px;border-radius:999px;font-size:24px;font-weight:900;display:flex;align-items:center;justify-content:center;gap:12px}.primary{color:#fff;background:linear-gradient(135deg,#ff5f59,#ef2528)}.secondary{color:#ef4f52;background:#fff;border:1px solid #ef4f52}.primary img,.secondary img{width:32px;height:32px}
    .next{display:grid;grid-template-columns:120px 1fr 230px 28px;gap:20px;align-items:center}.next-badge{width:112px;height:112px}.next h2{margin:0 0 12px;font-size:27px}.progress-text{display:flex;align-items:center;gap:16px;color:#5f36a6;font-size:24px}.bar{width:260px;height:10px;border-radius:999px;background:#e6dfe2;overflow:hidden}.bar i{display:block;width:33%;height:100%;border-radius:999px;background:#7b49c9}.next p{margin:10px 0 0;color:#5f5652;font-size:19px}.next-right{border-left:1px solid #eadfd8;padding-left:28px;color:#6a625d;font-size:20px;line-height:1.5}.next-right b{display:block;color:#2b1510;font-weight:500}.arrow{font-size:40px}.tasks{grid-column:1/5;margin-top:22px;border:1px solid #f0dfd4;border-radius:12px;background:#fff9f4;display:grid;grid-template-columns:126px 1fr 34px 1fr;align-items:center;padding:20px 24px;gap:16px}.tasks h3{font-size:20px;color:#9c5b28}.task{display:flex;align-items:center;gap:12px;font-size:20px}.task img{width:44px;height:44px}.task small{display:block;color:#9c5b28;font-size:16px}.plus{text-align:center;font-size:28px;color:#8a561d}
    .cert-list h2{display:flex;justify-content:space-between;margin:0 0 22px;font-size:26px}.cert-list h2 button{color:#756d68;font-size:19px}.cert-track{display:grid;grid-template-columns:190px 190px 190px 190px;gap:24px;overflow:hidden}.mini-cert{height:254px;border-radius:10px;border:1px solid #e9c58f;background:#fff8ef;position:relative;padding:44px 18px 18px;text-align:center;overflow:hidden}.mini-cert.purple{border-color:#cdbaf0;background:#f8f3ff}.mini-cert.locked{border-color:#d8d8d8;background:#f5f5f5;color:#666}.mini-cert .tag{position:absolute;right:0;top:0;border-radius:0 9px 0 12px;padding:7px 18px;background:#f1cf91;color:#8a561d;font-size:17px}.mini-cert.purple .tag{background:#d8c5f5;color:#6239a2}.mini-cert.locked .tag{background:#ddd;color:#666}.mini-cert h3{font-size:22px;color:#7a4213;margin:10px 0}.mini-cert.purple h3{color:#5d318e}.mini-cert p{font-size:17px;margin:8px 0;color:#4c3d38}.mini-cert img{width:66px;height:86px;object-fit:contain}.mini-cert.locked img{width:56px;height:56px;margin-top:42px}.dots{text-align:center;margin-top:16px}.dots i{display:inline-block;width:12px;height:12px;border-radius:50%;background:#ccc;margin:0 8px}.dots i.active{background:#ef4f52}.safe{margin-top:18px;text-align:center;color:#8e8682;font-size:18px}.safe img{width:22px;height:22px;vertical-align:-5px}.toast{position:fixed;left:50%;bottom:34px;transform:translateX(-50%) translateY(12px);opacity:0;background:rgba(45,25,18,.88);color:#fff;border-radius:999px;padding:10px 16px;transition:.2s;pointer-events:none}.toast.show{opacity:1;transform:translateX(-50%) translateY(0)}
    @media(max-width:680px){.phone{padding:24px 16px 34px}.topbar{grid-template-columns:44px 1fr 104px}.topbar h1{font-size:26px}.top-actions{gap:12px}.top-actions img{width:26px;height:26px}.certificate{min-height:480px;padding:40px 20px}.cert-title{font-size:36px}.seal{width:92px;height:110px;right:18px}.flower{width:120px}.avatar-wrap,.avatar{width:96px;height:96px}.name{font-size:32px}.next{grid-template-columns:78px 1fr 22px}.next-right{display:none}.next-badge{width:72px;height:72px}.bar{width:150px}.tasks{grid-column:1/4;grid-template-columns:1fr;gap:10px}.action-row{grid-template-columns:1fr}.cert-track{grid-template-columns:150px 150px 150px 150px}.mini-cert{height:220px}.primary,.secondary{height:58px;font-size:20px}}
  </style>
</head>
<body>
  <main class="phone">
    <header class="topbar"><button class="back" data-link="team.html"><img src="certificate-assets/icons/back.svg" alt=""></button><h1>荣誉证书</h1><div class="top-actions"><button data-action="save"><img src="certificate-assets/icons/save.svg" alt="">保存</button><button data-action="share"><img src="certificate-assets/icons/share.svg" alt="">分享</button></div></header>
    <section class="certificate"><img class="flower" src="certificate-assets/images/flower-left.png" alt=""><img class="seal" src="certificate-assets/images/gold-seal.png" alt=""><div class="cert-content"><img class="crown" src="certificate-assets/icons/crown.svg" alt=""><h2 class="cert-title">真实体验官证书</h2><div class="grant">授予</div><div class="avatar-wrap"><img class="avatar" src="certificate-assets/images/recipient-avatar.png" alt=""></div><h3 class="name">小美</h3><div class="team">小凤小队</div><div class="ornate-line"></div><div class="date">2024.05.15 获得</div><div class="thanks">感谢你认真分享真实使用体验</div></div></section>
    <section class="card conditions"><h2>获得条件</h2><div class="condition-row"><img src="certificate-assets/icons/check-green.svg" alt=""><span>提交真实反馈</span><span>已完成</span></div><div class="condition-row"><img src="certificate-assets/icons/check-green.svg" alt=""><span>上传产品实拍</span><span>已完成</span></div><div class="condition-row"><img src="certificate-assets/icons/check-green.svg" alt=""><span>队长认可</span><span>已完成</span></div><div class="action-row"><button class="primary" data-action="save"><img src="certificate-assets/icons/download.svg" alt="">保存证书图</button><button class="secondary" data-action="share"><img src="certificate-assets/icons/share-red.svg" alt="">分享给朋友</button></div></section>
    <section class="card next"><img class="next-badge" src="certificate-assets/images/purple-badge.png" alt=""><div><h2>下一步：认证真实体验官</h2><div class="progress-text">1/3 <div class="bar"><i></i></div></div><p>还差 2 条真实反馈</p></div><div class="next-right">达成后可获得<b>认证真实体验官证书</b></div><div class="arrow">›</div><div class="tasks"><h3>达成条件</h3><div class="task"><img src="certificate-assets/icons/calendar.svg" alt=""><div>上传购物截图<small>+1 进度</small></div></div><div class="plus">+</div><div class="task"><img src="certificate-assets/icons/shield.svg" alt=""><div>再完成 2 条<br>真实反馈 <small>+2 进度</small></div></div></div></section>
    <section class="card cert-list"><h2>我的证书 <button data-action="all">全部证书 〉</button></h2><div class="cert-track"><div class="mini-cert"><span class="tag">已获得</span><h3>真实体验官</h3><p>小凤小队</p><img src="certificate-assets/images/gold-small-seal.png" alt=""><p>2024.05.15 获得</p></div><div class="mini-cert purple"><span class="tag">进行中</span><h3>认证真实体验官</h3><p>小凤小队</p><img src="certificate-assets/images/purple-small-seal.png" alt=""><p>进度 1/3</p></div><div class="mini-cert locked"><span class="tag">未解锁</span><h3>小队贡献之星</h3><p>小凤小队</p><img src="certificate-assets/icons/lock.svg" alt=""><p>达成条件后解锁</p></div><div class="mini-cert locked"><span class="tag">未解锁</span><h3>优质分享官</h3><p>小凤小队</p><img src="certificate-assets/icons/lock.svg" alt=""><p>达成条件后解锁</p></div></div><div class="dots"><i class="active"></i><i></i><i></i><i></i></div></section>
    <div class="safe"><img src="certificate-assets/icons/shield.svg" alt="">证书真实有效，仅记录你的真实分享与贡献。</div>
  </main>
  <div class="toast" id="toast"></div>
  <script>
    const toast=document.getElementById('toast');function showToast(t){toast.textContent=t;toast.classList.add('show');clearTimeout(window.__t);window.__t=setTimeout(()=>toast.classList.remove('show'),1500)}
    document.addEventListener('click',e=>{const link=e.target.closest('[data-link]');if(link){location.href=link.dataset.link;return}const btn=e.target.closest('[data-action]');if(!btn)return;const map={save:'已保存证书图',share:'打开分享面板',all:'查看全部证书'};showToast(map[btn.dataset.action]||'已点击');});
  </script>
</body>
</html>'''

(ROOT / "certificate.html").write_text(html, encoding="utf-8")
(ASSETS / "asset-manifest.txt").write_text(
    "\n".join(
        ["reference-13-certificate.png"]
        + [f"images/{p.name}" for p in sorted(IMG_DIR.glob("*"))]
        + [f"icons/{p.name}" for p in sorted(ICON_DIR.glob("*"))]
    ),
    encoding="utf-8",
)

team_html = ROOT / "team.html"
if team_html.exists():
    text = team_html.read_text(encoding="utf-8")
    marker = "document.addEventListener('click',"
    intercept = "if (e.target.closest('[data-action=\"finish\"]')) { location.href='certificate.html'; return; }"
    if marker in text and "certificate.html" not in text:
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

print("certificate html:", ROOT / "certificate.html")
print("assets:", ASSETS)
print("zip:", zip_path, zip_path.stat().st_size)
