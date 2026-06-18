from pathlib import Path
import shutil
import zipfile

import clr

clr.AddReference("System.Drawing")
from System.Drawing import Bitmap, Rectangle  # noqa: E402
from System.Drawing.Imaging import ImageFormat  # noqa: E402


BASE = Path(__file__).resolve().parents[1]
REF = BASE / "outputs/kanzhong-complete-original-design-pngs/14-rules.png"
ROOT = BASE / "outputs/kanzhong-standard-mobile-suite"
ASSETS = ROOT / "rules-assets"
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

shutil.copy2(REF, ASSETS / "reference-14-rules.png")
crop_png(REF, IMG_DIR / "top-gift.png", (615, 0, 236, 166))
crop_png(REF, IMG_DIR / "privacy-clipboard.png", (640, 1548, 160, 130))

icons = {
    "back.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 36 36" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 7 11 18l11 11"/></svg>',
    "heart.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 28 28"><path d="M14 23S5 18 5 11c0-4 3-6 6-6 2 0 3 1 3 3 1-2 2-3 4-3 4 0 6 2 6 6 0 7-10 12-10 12Z" fill="#f49a86"/></svg>',
    "team.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 56 56"><circle cx="20" cy="18" r="8" fill="#ff5b55"/><circle cx="36" cy="18" r="8" fill="#ff7b69"/><path d="M8 44c3-12 9-18 20-18s17 6 20 18" fill="#ff5b55"/></svg>',
    "shield.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 56 56"><path d="M28 7 46 14v15c0 13-8 21-18 27C18 50 10 42 10 29V14l18-7Z" fill="#e89b2f"/><path d="m20 29 6 6 12-16" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "calendar.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 56 56" fill="none" stroke="#ff5b55" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><rect x="12" y="13" width="32" height="34" rx="5"/><path d="M19 8v10M37 8v10M12 23h32"/><path d="m21 34 5 5 10-12"/></svg>',
    "chart.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 56 56"><rect x="12" y="30" width="7" height="16" rx="2" fill="#e8952f"/><rect x="25" y="22" width="7" height="24" rx="2" fill="#f0aa3f"/><rect x="38" y="12" width="7" height="34" rx="2" fill="#d88926"/></svg>',
    "trophy.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 56 56"><path d="M18 12h20v10c0 8-4 14-10 14s-10-6-10-14V12Z" fill="#ef593e"/><path d="M18 16H9c0 8 4 13 11 13M38 16h9c0 8-4 13-11 13" fill="none" stroke="#ef593e" stroke-width="5"/><path d="M25 36h6v8h9v6H16v-6h9z" fill="#ef593e"/></svg>',
    "medal.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 56 56"><circle cx="28" cy="24" r="16" fill="#e8952f"/><path d="m21 38-5 14 12-6 12 6-5-14" fill="#d88926"/><path d="m28 14 4 7 8 1-6 5 2 8-8-4-8 4 2-8-6-5 8-1 4-7Z" fill="#fff7dc"/></svg>',
    "star.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><circle cx="24" cy="24" r="18" fill="#f0a037"/><path d="m24 12 4 8 9 1-7 6 2 9-8-4-8 4 2-9-7-6 9-1 4-8Z" fill="#fff"/></svg>',
    "pencil.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 56 56" fill="none"><circle cx="28" cy="28" r="24" fill="#ff9f3d"/><path d="M18 37 20 28 35 13l8 8-15 15-10 1Z" fill="#fff"/><path d="m32 16 8 8" stroke="#ff9f3d" stroke-width="3"/></svg>',
    "camera.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 56 56"><circle cx="28" cy="28" r="24" fill="#f4b23c"/><rect x="16" y="22" width="24" height="18" rx="4" fill="#fff"/><path d="M22 22h12l-3-5h-6l-3 5Z" fill="#fff"/><circle cx="28" cy="31" r="6" fill="none" stroke="#f4b23c" stroke-width="3"/></svg>',
    "receipt.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 56 56"><circle cx="28" cy="28" r="24" fill="#63aef2"/><path d="M18 13h20v30l-4-3-4 3-4-3-4 3-4-3V13Z" fill="#fff"/><path d="M23 23h10M23 31h10" stroke="#63aef2" stroke-width="3" stroke-linecap="round"/></svg>',
    "privacy-lock.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 56 56"><circle cx="28" cy="28" r="24" fill="#ffe0d2"/><rect x="18" y="25" width="20" height="18" rx="4" fill="#d66b3e"/><path d="M22 25v-6a6 6 0 0 1 12 0v6" fill="none" stroke="#d66b3e" stroke-width="4"/></svg>',
    "check.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42"><circle cx="21" cy="21" r="18" fill="#ff5b55"/><path d="m13 21 5 5 11-13" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "bulb.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42" fill="none" stroke="#f0a037" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M15 24c-3-3-4-6-4-10 0-6 4-10 10-10s10 4 10 10c0 4-1 7-4 10-2 2-2 4-2 6h-8c0-2 0-4-2-6Z"/><path d="M17 35h8M18 40h6"/></svg>',
}
for name, text in icons.items():
    (ICON_DIR / name).write_text(text, encoding="utf-8")

rules = [
    ("team.svg", "可以加入多个小队", "你可以同时加入多个小队，贡献和排名按小队分别计算。"),
    ("shield.svg", "同一产品只能由一个小队录入", "同一产品只能由一个小队录入，不能重复参与。"),
    ("calendar.svg", "每队每月最多选择10个活动产品", "队长每月从产品库中选择不超过10个产品作为活动产品。"),
    ("chart.svg", "每个活动产品都有产品榜", "每个活动产品根据你的参与和贡献进行排名。"),
    ("trophy.svg", "10个产品榜 + 1个小队总榜 = 本月小队总奖金", "本月总奖金会在10个产品榜和1个小队总榜中分配。"),
    ("medal.svg", "真实反馈可解锁证书和纪念品", "认真参与活动，提交真实反馈，即可解锁荣誉证书和小队纪念品。"),
]
rule_html = "\n".join(
    f'''<button class="rule-row" data-action="rule"><span class="num">{i}</span><span class="round"><img src="rules-assets/icons/{icon}" alt=""></span><span><b>{title}</b><small>{desc}</small></span><i>›</i></button>'''
    for i, (icon, title, desc) in enumerate(rules, 1)
)

contrib = [
    ("heart.svg", "我想买", "表达对产品的想买意向", "+2 贡献值"),
    ("pencil.svg", "写真反馈", "分享真实的使用感受和体验", "+20 贡献值"),
    ("camera.svg", "上传产品实拍", "上传正在使用的产品照片", "+10 贡献值"),
    ("receipt.svg", "购物截图（选填）", "上传购物截图，帮助队长确认真实使用", "+10 贡献值"),
]
contrib_html = "\n".join(
    f'''<div class="contrib-row"><img src="rules-assets/icons/{icon}" alt=""><div><b>{title}</b><small>{desc}</small></div><strong>{score}</strong></div>'''
    for icon, title, desc, score in contrib
)

html = f'''<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>规则说明</title>
  <style>
    *{{box-sizing:border-box}}body{{margin:0;background:#fff6ef;color:#2b1510;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",Arial,sans-serif}}button{{font:inherit;border:0;background:transparent;cursor:pointer}}.phone{{width:min(100%,851px);margin:0 auto;min-height:100vh;padding:32px 26px 30px;background:linear-gradient(135deg,#fffaf7 0%,#fff 48%,#fff4eb 100%);position:relative;overflow:hidden}}.gift-bg{{position:absolute;right:0;top:0;width:236px;height:166px;object-fit:cover;opacity:.9;-webkit-mask-image:linear-gradient(90deg,transparent 0%,#000 45%);mask-image:linear-gradient(90deg,transparent 0%,#000 45%)}}.topbar{{position:relative;z-index:2;display:grid;grid-template-columns:64px 1fr 64px;align-items:center}}.back{{width:48px;height:48px}}.back img{{width:48px;height:48px}}.topbar h1{{margin:0;text-align:center;font-size:36px;font-weight:950}}.subtitle{{position:relative;z-index:2;margin:16px 0 26px;text-align:center;color:#7b3f2f;font-size:20px;display:flex;align-items:center;justify-content:center;gap:10px}}.subtitle img{{width:18px;height:18px}}.card{{position:relative;z-index:2;border-radius:18px;background:rgba(255,255,255,.96);border:1px solid #eee0d7;box-shadow:0 12px 30px rgba(116,55,25,.08);padding:24px;margin-top:20px}}.section-title{{display:flex;align-items:center;gap:14px;margin:0 0 22px;font-size:27px;font-weight:950}}.section-title img{{width:42px;height:42px}}
    .rule-list{{border:1px solid #f0e2da;border-radius:16px;overflow:hidden;background:#fff}}.rule-row{{width:100%;min-height:103px;display:grid;grid-template-columns:48px 84px 1fr 28px;align-items:center;gap:16px;padding:18px 20px;border-bottom:1px solid #eee7e3;text-align:left}}.rule-row:last-child{{border-bottom:0}}.num{{width:36px;height:36px;border-radius:50%;display:grid;place-items:center;color:#fff;background:#ff514c;font-weight:900;font-size:20px}}.round{{width:74px;height:74px;border-radius:50%;background:#fff5ef;border:1px solid #f3dfd2;display:grid;place-items:center}}.round img{{width:44px;height:44px}}.rule-row b{{display:block;font-size:23px;margin-bottom:8px}}.rule-row small{{display:block;color:#68615d;font-size:18px;line-height:1.35}}.rule-row i{{font-style:normal;color:#9d9692;font-size:42px}}
    .contrib-title{{display:flex;align-items:baseline;gap:16px;margin:0 0 22px;font-size:28px}}.contrib-title img{{width:38px;height:38px;vertical-align:-9px}}.contrib-title span{{font-size:17px;color:#a4612a;font-weight:400}}.contrib-list{{border:1px solid #f0e2da;border-radius:16px;background:#fff;overflow:hidden}}.contrib-row{{min-height:112px;display:grid;grid-template-columns:76px 1fr 150px;gap:20px;align-items:center;padding:18px 24px;border-bottom:1px solid #eee7e3}}.contrib-row:last-child{{border-bottom:0}}.contrib-row img{{width:64px;height:64px}}.contrib-row b{{font-size:23px}}.contrib-row small{{display:block;margin-top:8px;color:#68615d;font-size:18px}}.contrib-row strong{{justify-self:end;color:#ef4f52;font-size:24px}}.note{{display:flex;align-items:center;gap:10px;color:#c0792d;font-size:18px;margin:20px 8px 0}}.note img{{width:28px;height:28px}}
    .privacy h2{{display:flex;gap:14px;align-items:center;margin:0 0 22px;font-size:27px}}.privacy h2 img{{width:40px;height:40px}}.privacy-box{{min-height:144px;border:1px solid #f0e2da;border-radius:14px;background:linear-gradient(100deg,#fff8ef,#fff);display:grid;grid-template-columns:74px 1fr 170px;gap:18px;align-items:center;padding:20px 28px;overflow:hidden}}.privacy-box .lock{{width:62px;height:62px}}.privacy-box b{{font-size:21px}}.privacy-box p{{margin:8px 0 0;color:#5f5652;font-size:18px;line-height:1.6}}.privacy-art{{width:160px;height:130px;object-fit:cover}}.ok{{width:100%;height:82px;margin-top:22px;border-radius:999px;background:linear-gradient(135deg,#ff5f59,#ef2528);color:#fff;font-size:32px;font-weight:950;display:flex;align-items:center;justify-content:center;gap:14px;box-shadow:0 14px 28px rgba(239,79,82,.18)}}.ok img{{width:40px;height:40px}}.bottom-text{{text-align:center;margin-top:16px;color:#b77555;font-size:18px}}.toast{{position:fixed;left:50%;bottom:34px;transform:translateX(-50%) translateY(12px);opacity:0;background:rgba(45,25,18,.88);color:#fff;border-radius:999px;padding:10px 16px;transition:.2s;pointer-events:none}}.toast.show{{opacity:1;transform:translateX(-50%) translateY(0)}}
    @media(max-width:680px){{.phone{{padding:24px 16px 28px}}.topbar{{grid-template-columns:44px 1fr 44px}}.topbar h1{{font-size:28px}}.gift-bg{{width:180px}}.rule-row{{grid-template-columns:38px 60px 1fr 20px;gap:10px;padding:14px 12px}}.round{{width:54px;height:54px}}.round img{{width:34px;height:34px}}.rule-row b{{font-size:18px}}.rule-row small{{font-size:14px}}.contrib-row{{grid-template-columns:58px 1fr 100px;padding:14px 12px}}.contrib-row img{{width:52px;height:52px}}.contrib-row b{{font-size:18px}}.contrib-row small{{font-size:14px}}.contrib-row strong{{font-size:18px}}.privacy-box{{grid-template-columns:58px 1fr;padding:16px}}.privacy-art{{display:none}}.ok{{height:70px;font-size:24px}}}}
  </style>
</head>
<body>
  <main class="phone">
    <img class="gift-bg" src="rules-assets/images/top-gift.png" alt="">
    <header class="topbar"><button class="back" data-action="back"><img src="rules-assets/icons/back.svg" alt=""></button><h1>规则说明</h1><span></span></header>
    <div class="subtitle"><img src="rules-assets/icons/heart.svg" alt="">一起选好物，一起被看见<img src="rules-assets/icons/heart.svg" alt=""></div>
    <section class="card"><h2 class="section-title"><img src="rules-assets/icons/team.svg" alt="">小队参与规则</h2><div class="rule-list">{rule_html}</div></section>
    <section class="card"><h2 class="contrib-title"><img src="rules-assets/icons/star.svg" alt="">贡献怎么来 <span>你的每一次参与都有记录</span></h2><div class="contrib-list">{contrib_html}</div><div class="note"><img src="rules-assets/icons/bulb.svg" alt="">具体贡献规则以活动页说明为准</div></section>
    <section class="card privacy"><h2><img src="rules-assets/icons/shield.svg" alt="">隐私说明</h2><div class="privacy-box"><img class="lock" src="rules-assets/icons/privacy-lock.svg" alt=""><div><b>你的隐私我们会严格保护</b><p>购物截图可遮挡姓名、手机号、地址等隐私信息，<br>仅用于小队活动和证书审核，不会外泄。</p></div><img class="privacy-art" src="rules-assets/images/privacy-clipboard.png" alt=""></div></section>
    <button class="ok" data-action="ok"><img src="rules-assets/icons/check.svg" alt="">我知道了</button>
    <div class="bottom-text">如有疑问，可联系队长或查看活动页说明</div>
  </main>
  <div class="toast" id="toast"></div>
  <script>
    const toast=document.getElementById('toast');function showToast(t){{toast.textContent=t;toast.classList.add('show');clearTimeout(window.__t);window.__t=setTimeout(()=>toast.classList.remove('show'),1500)}}
    document.addEventListener('click',e=>{{const btn=e.target.closest('[data-action]');if(!btn)return;if(btn.dataset.action==='back'){{history.length>1?history.back():location.href='team.html';return}}if(btn.dataset.action==='ok'){{showToast('已了解规则');setTimeout(()=>{{history.length>1?history.back():location.href='team.html'}},500);return}}showToast('查看规则详情');}});
  </script>
</body>
</html>'''

(ROOT / "rules.html").write_text(html, encoding="utf-8")
(ASSETS / "asset-manifest.txt").write_text(
    "\n".join(
        ["reference-14-rules.png"]
        + [f"images/{p.name}" for p in sorted(IMG_DIR.glob("*"))]
        + [f"icons/{p.name}" for p in sorted(ICON_DIR.glob("*"))]
    ),
    encoding="utf-8",
)

for html_file in ROOT.glob("*.html"):
    if html_file.name == "rules.html":
        continue
    text = html_file.read_text(encoding="utf-8")
    if "rules.html" in text:
        continue
    if ('data-action="rules"' in text) or ("规则说明" in text) or ("查看领取规则" in text):
        marker = "document.addEventListener('click',"
        intercept = "if (e.target.closest('[data-action=\"rules\"]') || /规则/.test(e.target.closest('button,a')?.textContent || '')) { location.href='rules.html'; return; }"
        if marker in text:
            text = text.replace(
                marker,
                f"document.addEventListener('click', e => {{ {intercept} }});\n    " + marker,
                1,
            )
            html_file.write_text(text, encoding="utf-8")

zip_path = BASE / "outputs/kanzhong-standard-mobile-suite.zip"
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
    for path in ROOT.rglob("*"):
        if path.is_file():
            zf.write(path, path.relative_to(ROOT.parent))

print("rules html:", ROOT / "rules.html")
print("assets:", ASSETS)
print("zip:", zip_path, zip_path.stat().st_size)
