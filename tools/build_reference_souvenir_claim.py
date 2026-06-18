from pathlib import Path
import shutil
import zipfile

import clr

clr.AddReference("System.Drawing")
from System.Drawing import Bitmap, Rectangle  # noqa: E402
from System.Drawing.Imaging import ImageFormat  # noqa: E402


BASE = Path(__file__).resolve().parents[1]
REF = BASE / "outputs/kanzhong-complete-original-design-pngs/12-souvenir-claim.png"
ROOT = BASE / "outputs/kanzhong-standard-mobile-suite"
ASSETS = ROOT / "souvenir-claim-assets"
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

shutil.copy2(REF, ASSETS / "reference-12-souvenir-claim.png")
crop_png(REF, IMG_DIR / "souvenir-hero-art.png", (305, 122, 515, 408))
crop_png(REF, IMG_DIR / "certificate-shield.png", (60, 580, 84, 84))

icons = {
    "back.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 36 36" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 7 11 18l11 11"/></svg>',
    "rule.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="M22 5 36 10v12c0 10-6 16-14 21C14 38 8 32 8 22V10l14-5Z"/><path d="M22 14v10M22 30h.1"/></svg>',
    "gift.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 56 56"><path d="M11 23h34v11H11zM16 34h24v19H16z" fill="#e8952f"/><path d="M25 23h6v30h-6z" fill="#fff3dc"/><path d="M28 22c-8-1-15-6-14-12 1-6 10-4 14 12Zm0 0c8-1 15-6 14-12-1-6-10-4-14 12Z" fill="none" stroke="#d98a25" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "check-green.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42"><circle cx="21" cy="21" r="18" fill="#45af4e"/><path d="m13 21 5 5 11-13" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "shield-small.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42"><path d="M21 5 35 10v11c0 10-6 16-14 21C13 37 7 31 7 21V10l14-5Z" fill="#f5b64d"/><path d="m15 22 4 4 8-10" fill="none" stroke="#fff" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "location.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44"><path d="M22 40S10 27 10 18c0-7 5-12 12-12s12 5 12 12c0 9-12 22-12 22Z" fill="#bdb6b2"/><circle cx="22" cy="18" r="4" fill="#fff"/></svg>',
    "lock.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 36 36" fill="none" stroke="#8d8580" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M10 16h16v14H10z"/><path d="M13 16v-4a5 5 0 0 1 10 0v4"/></svg>',
    "person.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><circle cx="24" cy="16" r="8" fill="#a8a8a8"/><path d="M10 40c2-11 7-17 14-17s12 6 14 17" fill="#a8a8a8"/></svg>',
    "truck.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><path d="M6 14h24v20H6zM30 22h8l5 6v6H30z" fill="#a8a8a8"/><circle cx="16" cy="36" r="4" fill="#777"/><circle cx="36" cy="36" r="4" fill="#777"/></svg>',
    "pen.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><path d="M10 36 12 27 31 8l9 9-19 19-9 2Z"/><path d="m28 11 9 9"/></svg>',
    "bulb.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44" fill="none" stroke="#9c928d" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M16 25c-3-3-5-6-5-10 0-7 5-11 11-11s11 4 11 11c0 4-2 7-5 10-2 2-2 4-2 6h-8c0-2 0-4-2-6Z"/><path d="M18 36h8M19 41h6"/></svg>',
}
for name, text in icons.items():
    (ICON_DIR / name).write_text(text, encoding="utf-8")

html = r'''<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>领取小队纪念品</title>
  <style>
    *{box-sizing:border-box}body{margin:0;background:#fff6ef;color:#2b1510;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",Arial,sans-serif}button,input{font:inherit}button{border:0;background:transparent;cursor:pointer}.phone{width:min(100%,852px);margin:0 auto;min-height:100vh;padding:36px 30px 40px;background:linear-gradient(135deg,#fffaf7 0%,#fff 50%,#fff4eb 100%)}.topbar{display:grid;grid-template-columns:68px 1fr 176px;align-items:center}.back{width:48px;height:48px}.back img{width:48px;height:48px}.topbar h1{margin:0;text-align:center;font-size:34px;font-weight:950}.rule-btn{height:50px;border:1px solid #efcdb7;border-radius:999px;background:#fff8f3;color:#5b2b20;font-size:20px;display:flex;align-items:center;justify-content:center;gap:7px}.rule-btn img{width:25px;height:25px}
    .hero{margin-top:26px;min-height:408px;border-radius:18px;background:linear-gradient(100deg,#fff0dc 0%,#fff5ec 45%,#fff 100%);border:1px solid #f0d7c6;overflow:hidden;position:relative;padding:54px 38px}.hero-art{position:absolute;right:0;top:0;width:515px;height:408px;object-fit:cover;-webkit-mask-image:linear-gradient(90deg,transparent 0%,transparent 20%,rgba(0,0,0,.45) 38%,#000 56%);mask-image:linear-gradient(90deg,transparent 0%,transparent 20%,rgba(0,0,0,.45) 38%,#000 56%)}.hero-copy{position:relative;z-index:2}.kicker{display:flex;align-items:center;gap:12px;color:#8a3b25;font-size:24px;margin-bottom:24px}.kicker img{width:34px;height:34px}.hero h2{margin:0 0 22px;font-size:44px;color:#6e2818;letter-spacing:0}.limit{display:inline-flex;height:48px;align-items:center;border:1px solid #e99b6e;border-radius:999px;color:#ba5b26;background:#fff4ec;padding:0 20px;font-size:24px}.hero p{margin:30px 0 0;font-size:24px;line-height:1.42;color:#6e3c2f}
    .card{margin-top:18px;border-radius:18px;background:rgba(255,255,255,.96);border:1px solid #eee0d7;box-shadow:0 12px 28px rgba(116,55,25,.08);padding:26px}.condition{display:grid;grid-template-columns:1fr 1px 230px;gap:28px;align-items:center}.condition-left{display:grid;grid-template-columns:92px 1fr;gap:18px;align-items:start}.condition-left img.shield{width:84px;height:84px}.condition h2{margin:8px 0 10px;font-size:28px}.condition p{margin:0;color:#5d544f;font-size:19px}.checks{grid-column:1/3;border:1px solid #f0e4dc;border-radius:12px;margin-top:20px;overflow:hidden}.check-row{height:58px;display:grid;grid-template-columns:50px 1fr 90px;align-items:center;padding:0 20px;border-bottom:1px solid #eee7e3;font-size:20px}.check-row:last-child{border-bottom:0}.check-row img{width:28px;height:28px}.check-row span:last-child{color:#38a742}.vline{height:250px;background:#eadfd8}.quota{text-align:center}.quota img{width:64px;height:64px}.quota label{display:block;margin-top:16px;color:#6d625d;font-size:20px}.quota b{display:block;color:#ef4f52;font-size:78px;line-height:1}.quota b span{font-size:24px;color:#3d302b}.quota p{font-size:18px}
    .form h2{display:flex;align-items:center;gap:10px;margin:0 0 22px;font-size:25px}.form h2 span{font-size:18px;color:#79716d;font-weight:400}.form h2 img{width:24px;height:24px}.field{display:grid;grid-template-columns:150px 1fr;gap:16px;align-items:center;margin-bottom:16px}.field label{font-size:21px}.input,.select{height:62px;border:1px solid #ded8d4;border-radius:12px;background:#fff;padding:0 20px;font-size:20px;color:#332a26;outline:0}.input::placeholder{color:#b1aaa6}.select{display:flex;align-items:center;justify-content:space-between;color:#a59e9a}.select img{width:28px;height:28px}.select:after{content:"";width:13px;height:13px;border-right:2px solid #6d625e;border-bottom:2px solid #6d625e;transform:rotate(-45deg)}.privacy{display:flex;align-items:center;gap:10px;color:#7d746f;font-size:18px;margin-top:18px}.privacy img{width:24px;height:24px}
    .progress h2{margin:0 0 26px;font-size:25px}.steps{display:grid;grid-template-columns:repeat(4,1fr);position:relative}.steps:before{content:"";position:absolute;left:10%;right:10%;top:34px;height:3px;background:#d8d2ce}.step{position:relative;text-align:center;z-index:2}.dot{width:68px;height:68px;border-radius:50%;margin:0 auto 12px;display:grid;place-items:center;background:#eee;border:1px solid #ddd}.step.done .dot,.step.active .dot{background:linear-gradient(135deg,#ff5f59,#ef2528);border:0}.dot img{width:34px;height:34px}.step h3{margin:0 0 10px;font-size:19px}.step.done h3,.step.active h3{color:#ef4f52}.step p{margin:0;color:#8e8682;font-size:17px;line-height:1.5}.submit{width:100%;height:90px;margin-top:22px;border-radius:999px;background:linear-gradient(135deg,#ff5f59,#ef2528);color:#fff;font-size:32px;font-weight:950;display:flex;align-items:center;justify-content:center;gap:16px;box-shadow:0 14px 28px rgba(239,79,82,.18)}.submit img{width:42px;height:42px}.tip-bottom{margin-top:18px;display:flex;align-items:center;justify-content:center;gap:10px;color:#8c8581;font-size:19px}.tip-bottom img{width:28px;height:28px}.toast{position:fixed;left:50%;bottom:34px;transform:translateX(-50%) translateY(12px);opacity:0;background:rgba(45,25,18,.88);color:#fff;border-radius:999px;padding:10px 16px;transition:.2s;pointer-events:none}.toast.show{opacity:1;transform:translateX(-50%) translateY(0)}
    @media(max-width:680px){.phone{padding:24px 16px 34px}.topbar{grid-template-columns:44px 1fr 136px}.topbar h1{font-size:25px}.rule-btn{font-size:16px}.hero{min-height:300px;padding:34px 22px}.hero-art{width:360px;height:300px;opacity:.75}.hero h2{font-size:34px}.kicker,.hero p{font-size:18px}.limit{font-size:18px;height:38px}.condition{grid-template-columns:1fr}.vline{display:none}.condition-left{grid-template-columns:70px 1fr}.condition-left img.shield{width:64px;height:64px}.quota b{font-size:56px}.field{grid-template-columns:1fr;gap:8px}.steps{grid-template-columns:repeat(2,1fr);gap:22px}.steps:before{display:none}.submit{height:72px;font-size:24px}}
  </style>
</head>
<body>
  <main class="phone">
    <header class="topbar"><button class="back" data-link="team.html"><img src="souvenir-claim-assets/icons/back.svg" alt=""></button><h1>领取小队纪念品</h1><button class="rule-btn" data-action="rules"><img src="souvenir-claim-assets/icons/rule.svg" alt="">查看领取规则</button></header>
    <section class="hero"><img class="hero-art" src="souvenir-claim-assets/images/souvenir-hero-art.png" alt=""><div class="hero-copy"><div class="kicker"><img src="souvenir-claim-assets/icons/gift.svg" alt="">本月小队纪念品</div><h2>小凤暖心纪念杯</h2><div class="limit">小凤小队 · 限量 30 份</div><p>完成真实反馈，<br>领取专属纪念品</p></div></section>
    <section class="card condition"><div class="condition-left"><img class="shield" src="souvenir-claim-assets/images/certificate-shield.png" alt=""><div><h2>你已满足领取条件</h2><p>恭喜你！可以申请领取本月小队纪念品</p></div><div class="checks"><div class="check-row"><img src="souvenir-claim-assets/icons/check-green.svg" alt=""><span>提交真实反馈</span><span>已完成</span></div><div class="check-row"><img src="souvenir-claim-assets/icons/check-green.svg" alt=""><span>上传产品实拍</span><span>已完成</span></div><div class="check-row"><img src="souvenir-claim-assets/icons/check-green.svg" alt=""><span>队长审核</span><span>已通过</span></div></div></div><i class="vline"></i><div class="quota"><img src="souvenir-claim-assets/icons/gift.svg" alt=""><label>剩余名额</label><b>12 <span>份</span></b><p>手快有，先到先得哦</p></div></section>
    <section class="card form"><h2>填写收件信息 <img src="souvenir-claim-assets/icons/shield-small.svg" alt=""><span>纪念品仅用于寄送，不会用于其他用途</span></h2><div class="field"><label>收件人</label><input class="input" placeholder="请填写收件人姓名"></div><div class="field"><label>手机号</label><input class="input" placeholder="请填写手机号"></div><div class="field"><label>收货地址</label><button class="select" data-action="area"><span><img src="souvenir-claim-assets/icons/location.svg" alt=""> 请选择省市区</span></button></div><div class="field"><label></label><input class="input" placeholder="请填写详细地址（街道、门牌号等）"></div><div class="field"><label>备注 <small>（选填）</small></label><input class="input" placeholder="如有需要，请填写备注信息"></div><div class="privacy"><img src="souvenir-claim-assets/icons/lock.svg" alt="">我们将严格保护你的信息，仅用于纪念品寄送</div></section>
    <section class="card progress"><h2>领取进度</h2><div class="steps"><div class="step done"><div class="dot"><img src="souvenir-claim-assets/icons/check-green.svg" alt=""></div><h3>已获得资格</h3><p>2024.05.26</p></div><div class="step active"><div class="dot"><img src="souvenir-claim-assets/icons/pen.svg" alt=""></div><h3>待填写地址</h3><p>提交申请</p></div><div class="step"><div class="dot"><img src="souvenir-claim-assets/icons/person.svg" alt=""></div><h3>队长确认</h3><p>核对信息</p></div><div class="step"><div class="dot"><img src="souvenir-claim-assets/icons/truck.svg" alt=""></div><h3>安排寄出</h3><p>预计3-5个工作日</p></div></div></section>
    <button class="submit" data-action="submit"><img src="souvenir-claim-assets/icons/gift.svg" alt="">提交领取申请</button>
    <div class="tip-bottom"><img src="souvenir-claim-assets/icons/bulb.svg" alt="">每月更新纪念品，记得持续参与小队活动哦~</div>
  </main>
  <div class="toast" id="toast"></div>
  <script>
    const toast=document.getElementById('toast');function showToast(t){toast.textContent=t;toast.classList.add('show');clearTimeout(window.__t);window.__t=setTimeout(()=>toast.classList.remove('show'),1500)}
    document.addEventListener('click',e=>{const link=e.target.closest('[data-link]');if(link){location.href=link.dataset.link;return}const btn=e.target.closest('[data-action]');if(!btn)return;const map={rules:'查看领取规则',area:'选择收货地区',submit:'已提交领取申请'};showToast(map[btn.dataset.action]||'已点击');});
  </script>
</body>
</html>'''

(ROOT / "souvenir-claim.html").write_text(html, encoding="utf-8")
(ASSETS / "asset-manifest.txt").write_text(
    "\n".join(
        ["reference-12-souvenir-claim.png"]
        + [f"images/{p.name}" for p in sorted(IMG_DIR.glob("*"))]
        + [f"icons/{p.name}" for p in sorted(ICON_DIR.glob("*"))]
    ),
    encoding="utf-8",
)

team_html = ROOT / "team.html"
if team_html.exists():
    text = team_html.read_text(encoding="utf-8")
    marker = "document.addEventListener('click',"
    intercept = "if (e.target.closest('[data-action=\"claim\"]')) { location.href='souvenir-claim.html'; return; }"
    if marker in text and "souvenir-claim.html" not in text:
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

print("souvenir claim html:", ROOT / "souvenir-claim.html")
print("assets:", ASSETS)
print("zip:", zip_path, zip_path.stat().st_size)
