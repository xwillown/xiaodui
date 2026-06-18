from pathlib import Path
import shutil
import zipfile

import clr

clr.AddReference("System.Drawing")
from System.Drawing import Bitmap, Rectangle  # noqa: E402
from System.Drawing.Imaging import ImageFormat  # noqa: E402


BASE = Path(__file__).resolve().parents[1]
REF = BASE / "outputs/kanzhong-complete-original-design-pngs/17-all-certificates.png"
ROOT = BASE / "outputs/kanzhong-standard-mobile-suite"
ASSETS = ROOT / "all-certificates-assets"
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

shutil.copy2(REF, ASSETS / "reference-17-all-certificates.png")

crop_png(REF, IMG_DIR / "hero-medal.png", (78, 145, 145, 128))
crop_png(REF, IMG_DIR / "hero-gift.png", (690, 245, 150, 108))
crop_png(REF, IMG_DIR / "gold-seal.png", (312, 806, 86, 115))
crop_png(REF, IMG_DIR / "purple-seal.png", (723, 806, 86, 115))

icons = {
    "back.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40" fill="none" stroke="#2b100d" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><path d="M25 8 13 20l12 12"/></svg>',
    "down.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 30 30" fill="none" stroke="#2b100d" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="m9 12 6 6 6-6"/></svg>',
    "download.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 36 36" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M18 6v16"/><path d="m11 16 7 7 7-7"/><path d="M8 28h20"/></svg>',
    "share.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 36 36" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="18" r="3.5"/><circle cx="25" cy="9" r="3.5"/><circle cx="25" cy="27" r="3.5"/><path d="m14 16 8-5M14 20l8 5"/></svg>',
    "lock.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 54 54"><rect x="14" y="24" width="26" height="22" rx="5" fill="#999"/><path d="M19 24v-7a8 8 0 0 1 16 0v7" fill="none" stroke="#999" stroke-width="6" stroke-linecap="round"/><circle cx="27" cy="34" r="3" fill="#fff"/><path d="M27 36v5" stroke="#fff" stroke-width="3" stroke-linecap="round"/></svg>',
    "bulb.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42" fill="none" stroke="#f0a23a" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M14 24c-3-3-4-6-4-10 0-6 5-10 11-10s11 4 11 10c0 4-2 7-5 10-2 2-2 4-2 6h-8c0-2 0-4-3-6Z"/><path d="M17 35h8M18 40h6"/></svg>',
    "heart-line.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 72 42" fill="none" stroke="#ffad9e" stroke-width="3" stroke-linecap="round"><path d="M5 34c20 2 39-5 53-21"/><path d="M58 14c-7-10-20 0 0 17 20-17 7-27 0-17Z"/></svg>',
    "seal-gold.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 96 120"><path d="m31 75-11 39 27-16 27 16-10-39z" fill="#e14c38"/><circle cx="48" cy="50" r="39" fill="#f4bd4b"/><circle cx="48" cy="50" r="29" fill="#f8cf67" stroke="#b87516" stroke-width="2"/><path d="m48 31 6 12 13 2-9 9 2 13-12-6-12 6 2-13-9-9 13-2 6-12Z" fill="none" stroke="#b87516" stroke-width="4" stroke-linejoin="round"/></svg>',
    "seal-purple.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 96 120"><path d="m31 75-11 39 27-16 27 16-10-39z" fill="#7440c9"/><circle cx="48" cy="50" r="39" fill="#b99af2"/><circle cx="48" cy="50" r="29" fill="#cdb7fb" stroke="#8055d8" stroke-width="2"/><path d="m48 31 6 12 13 2-9 9 2 13-12-6-12 6 2-13-9-9 13-2 6-12Z" fill="none" stroke="#8055d8" stroke-width="4" stroke-linejoin="round"/></svg>',
}
for name, text in icons.items():
    (ICON_DIR / name).write_text(text, encoding="utf-8")

certs = [
    {
        "state": "已获得",
        "title": "真实体验官",
        "team": "小凤小队",
        "desc": "感谢你认真分享<br>真实使用体验",
        "date": "2024.05.15 获得",
        "tone": "gold",
        "seal": "seal-gold.svg",
        "actions": True,
    },
    {
        "state": "已获得",
        "title": "认证真实体验官",
        "team": "娜姐小队",
        "desc": "持续分享真实体验<br>值得信赖",
        "date": "2024.05.20 获得",
        "tone": "purple",
        "seal": "seal-purple.svg",
        "actions": True,
    },
    {
        "state": "未解锁",
        "title": "小队贡献之星",
        "team": "红姐小队",
        "desc": "达成条件后解锁<br>完成条件：本月贡献值排名前10",
        "date": "",
        "tone": "locked",
        "seal": "",
        "actions": False,
    },
    {
        "state": "未解锁",
        "title": "金牌买手",
        "team": "小凤小队",
        "desc": "达成条件后解锁<br>完成条件：累计邀请3位好友加入",
        "date": "",
        "tone": "locked",
        "seal": "",
        "actions": False,
    },
    {
        "state": "未解锁",
        "title": "月度认真反馈官",
        "team": "小凤小队",
        "desc": "达成条件后解锁<br>完成条件：本月提交≥5条真实反馈",
        "date": "",
        "tone": "locked",
        "seal": "",
        "actions": False,
    },
]

card_html = "\n".join(
    f"""      <article class="cert {item['tone']}" data-state="{'unlocked' if item['actions'] else 'locked'}">
        <span class="state">{item['state']}</span>
        <div class="corner tl"></div><div class="corner tr"></div><div class="corner bl"></div><div class="corner br"></div>
        <h2>{item['title']}</h2>
        <p class="team">{item['team']}</p>
        <div class="laurel">‹  ›</div>
        <p class="desc">{item['desc']}</p>
        {'<p class="date">' + item['date'] + '</p><img class="seal" src="all-certificates-assets/icons/' + item['seal'] + '" alt="">' if item['actions'] else '<img class="lock" src="all-certificates-assets/icons/lock.svg" alt=""><p class="date muted">达成条件后解锁</p>'}
        {('<div class="cert-actions"><button data-action="save"><img src="all-certificates-assets/icons/download.svg" alt="">保存证书</button><button data-action="share"><img src="all-certificates-assets/icons/share.svg" alt="">分享证书</button></div>') if item['actions'] else ''}
      </article>"""
    for item in certs
)

html = f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>我的荣誉证书 - 看中小队</title>
  <style>
    :root {{
      --red:#ff4d49;
      --brown:#32130f;
      --muted:#807672;
      --line:#f0ded4;
      --bg:#fffaf6;
    }}
    * {{ box-sizing:border-box; }}
    body {{
      margin:0;
      min-height:100vh;
      overflow-x:hidden;
      font-family:-apple-system,BlinkMacSystemFont,"PingFang SC","Microsoft YaHei",Arial,sans-serif;
      color:var(--brown);
      background:linear-gradient(180deg,#fffaf6 0%,#fffefd 50%,#fff8f3 100%);
    }}
    button {{ border:0; background:none; font:inherit; color:inherit; cursor:pointer; }}
    .phone {{
      width:100%;
      max-width:853px;
      margin:0 auto;
      padding:33px clamp(26px,4vw,34px) 25px;
    }}
    .topbar {{
      min-height:58px;
      display:grid;
      grid-template-columns:58px 1fr auto;
      align-items:center;
      gap:12px;
    }}
    .back {{ width:48px; height:48px; display:grid; place-items:center; }}
    .back img {{ width:38px; height:38px; }}
    .title {{ margin:0; text-align:center; font-size:34px; font-weight:900; letter-spacing:0; }}
    .filter {{
      height:56px;
      min-width:122px;
      border:1px solid #ead9d1;
      border-radius:999px;
      background:#fffdfb;
      display:flex;
      align-items:center;
      justify-content:center;
      gap:8px;
      font-size:24px;
      white-space:nowrap;
    }}
    .filter img {{ width:24px; height:24px; }}
    .hero {{
      margin-top:26px;
      min-height:244px;
      border:1px solid #f0d8c7;
      border-radius:20px;
      background:linear-gradient(96deg,#fff5ec 0%,#fffdfa 55%,#fff1e6 100%);
      position:relative;
      overflow:hidden;
      padding:28px 32px;
      display:grid;
      grid-template-columns:150px .88fr .88fr 1.35fr;
      align-items:center;
      box-shadow:0 14px 32px rgba(88,49,29,.055);
    }}
    .hero-medal {{ width:150px; height:132px; object-fit:contain; }}
    .hero-stat {{
      position:relative;
      z-index:1;
      min-height:94px;
      border-left:1px solid #e6cfc0;
      padding-left:44px;
      display:flex;
      flex-direction:column;
      justify-content:center;
      gap:12px;
      font-size:24px;
    }}
    .hero-stat b {{ display:flex; align-items:baseline; gap:4px; white-space:nowrap; font-size:54px; color:var(--red); line-height:.9; }}
    .hero-stat b small {{ font-size:24px; font-weight:700; color:inherit; white-space:nowrap; }}
    .hero-stat b.gray {{ color:#696867; }}
    .hero-copy {{
      position:absolute;
      z-index:1;
      left:32px;
      bottom:26px;
      font-size:22px;
      color:#9a6e58;
      letter-spacing:0;
    }}
    .hero-heart {{ position:absolute; left:450px; bottom:23px; width:72px; height:42px; }}
    .hero-gift {{ position:absolute; z-index:0; right:8px; bottom:0; width:128px; height:auto; opacity:.62; }}
    .tabs {{
      margin-top:30px;
      height:72px;
      border-bottom:1px solid #efe6e2;
      display:grid;
      grid-template-columns:repeat(3,1fr);
      align-items:center;
      text-align:center;
    }}
    .tab {{
      height:72px;
      color:#706c69;
      font-size:27px;
      position:relative;
    }}
    .tab.active {{ color:var(--red); font-weight:800; }}
    .tab.active::after {{
      content:"";
      position:absolute;
      left:50%;
      bottom:-1px;
      width:50px;
      height:4px;
      border-radius:8px;
      background:var(--red);
      transform:translateX(-50%);
    }}
    .grid {{
      display:grid;
      grid-template-columns:1fr 1fr;
      gap:22px;
      padding-top:24px;
    }}
    .cert {{
      min-height:526px;
      border-radius:16px;
      position:relative;
      overflow:hidden;
      text-align:center;
      padding:70px 22px 0;
      border:1px solid #eed7bd;
      background:linear-gradient(145deg,#fffdf8,#fff6e8);
      box-shadow:0 10px 26px rgba(84,53,29,.055);
    }}
    .cert.purple {{ border-color:#d9cdf5; background:linear-gradient(145deg,#fffdff,#f6efff); }}
    .cert.locked {{ border-color:#dedede; background:linear-gradient(145deg,#fff,#f3f3f3); color:#555; filter:grayscale(.2); }}
    .state {{
      position:absolute;
      top:0;
      left:50%;
      transform:translateX(-50%);
      min-width:88px;
      height:40px;
      padding:0 16px;
      border-radius:0 0 12px 12px;
      display:flex;
      align-items:center;
      justify-content:center;
      font-size:19px;
      background:#f8c46e;
      color:#7a3b0d;
      z-index:2;
      white-space:nowrap;
    }}
    .purple .state {{ background:#c7a6ed; color:#54258e; }}
    .locked .state {{ background:#ddd; color:#565656; }}
    .cert h2 {{
      margin:0 0 34px;
      font-size:36px;
      line-height:1.15;
      color:#7a351b;
      font-family:"STSong","SimSun",serif;
      font-weight:900;
      letter-spacing:1px;
    }}
    .purple h2 {{ color:#54258e; }}
    .locked h2 {{ color:#555; }}
    .team {{ margin:0 0 48px; font-size:25px; }}
    .laurel {{
      position:absolute;
      left:60px;
      right:60px;
      top:178px;
      height:120px;
      color:rgba(231,168,83,.22);
      font-size:96px;
      letter-spacing:104px;
      line-height:1;
      pointer-events:none;
    }}
    .purple .laurel {{ color:rgba(142,99,220,.18); }}
    .locked .laurel {{ color:rgba(145,145,145,.18); }}
    .desc {{
      min-height:78px;
      margin:0 auto 26px;
      font-size:21px;
      color:#7f5a47;
      line-height:1.55;
    }}
    .locked .desc {{ margin-top:110px; color:#555; font-size:18px; }}
    .date {{ margin:0; font-size:22px; color:#7a351b; }}
    .purple .date {{ color:#5c3c9d; }}
    .date.muted {{ color:#555; }}
    .seal {{ position:absolute; right:34px; bottom:78px; width:82px; height:102px; object-fit:contain; }}
    .lock {{ width:66px; height:66px; margin:18px auto 18px; display:block; }}
    .corner {{
      position:absolute;
      width:72px;
      height:72px;
      color:#efbd72;
      opacity:.85;
    }}
    .purple .corner {{ color:#cdb5f5; }}
    .locked .corner {{ color:#cfcfcf; }}
    .corner.tl {{ top:14px; left:14px; border-top:2px solid currentColor; border-left:2px solid currentColor; border-radius:10px 0 0 0; }}
    .corner.tr {{ top:14px; right:14px; border-top:2px solid currentColor; border-right:2px solid currentColor; border-radius:0 10px 0 0; }}
    .corner.bl {{ bottom:78px; left:14px; border-bottom:2px solid currentColor; border-left:2px solid currentColor; border-radius:0 0 0 10px; }}
    .corner.br {{ bottom:78px; right:14px; border-bottom:2px solid currentColor; border-right:2px solid currentColor; border-radius:0 0 10px 0; }}
    .cert-actions {{
      position:absolute;
      left:12px;
      right:12px;
      bottom:12px;
      display:grid;
      grid-template-columns:1fr 1fr;
      gap:12px;
    }}
    .cert-actions button {{
      height:48px;
      border-radius:18px;
      border:1px solid #efd4b9;
      background:#fffefc;
      display:flex;
      align-items:center;
      justify-content:center;
      gap:8px;
      color:#783817;
      font-size:19px;
      white-space:nowrap;
    }}
    .purple .cert-actions button {{ color:#2d253a; border-color:#dfd5f3; }}
    .cert-actions img {{ width:24px; height:24px; }}
    .tip {{
      margin-top:22px;
      min-height:62px;
      border-radius:18px;
      border:1px solid #f2dcc4;
      background:linear-gradient(90deg,#fff8ec,#fffaf5);
      display:flex;
      align-items:center;
      gap:16px;
      padding:12px 28px;
      color:#9b735f;
      font-size:22px;
      position:relative;
      overflow:hidden;
    }}
    .tip img.bulb {{ width:38px; height:38px; flex:none; }}
    .tip img.heart {{ position:absolute; right:28px; bottom:4px; width:56px; opacity:.8; }}
    .toast {{
      position:fixed;
      left:50%;
      bottom:28px;
      transform:translateX(-50%) translateY(20px);
      opacity:0;
      pointer-events:none;
      transition:.25s ease;
      background:rgba(48,21,17,.9);
      color:#fff;
      padding:12px 22px;
      border-radius:999px;
      font-size:17px;
      z-index:20;
      white-space:nowrap;
    }}
    .toast.show {{ opacity:1; transform:translateX(-50%) translateY(0); }}
    @media (max-width:700px) {{
      .phone {{ padding-left:18px; padding-right:18px; }}
      .topbar {{ grid-template-columns:42px 1fr 76px; }}
      .title {{ font-size:27px; }}
      .filter {{ min-width:76px; height:42px; font-size:17px; }}
      .hero {{
        min-height:214px;
        grid-template-columns:92px repeat(3,1fr);
        padding:18px 14px;
      }}
      .hero-medal {{ width:86px; height:86px; }}
      .hero-stat {{ padding-left:14px; min-height:70px; font-size:15px; }}
      .hero-stat b {{ font-size:34px; }}
      .hero-copy {{ left:18px; bottom:18px; font-size:15px; }}
      .hero-heart {{ display:none; }}
      .hero-gift {{ width:126px; opacity:.75; }}
      .tabs {{ margin-top:20px; height:58px; }}
      .tab {{ height:58px; font-size:20px; }}
      .grid {{ grid-template-columns:1fr; gap:18px; }}
      .cert {{ min-height:500px; }}
      .cert h2 {{ font-size:32px; }}
      .tip {{ font-size:15px; padding-right:62px; }}
    }}
  </style>
</head>
<body>
  <main class="phone">
    <header class="topbar">
      <button class="back" data-action="back"><img src="all-certificates-assets/icons/back.svg" alt="返回"></button>
      <h1 class="title">我的荣誉证书</h1>
      <button class="filter" data-action="filter">全部 <img src="all-certificates-assets/icons/down.svg" alt=""></button>
    </header>

    <section class="hero">
      <img class="hero-medal" src="all-certificates-assets/images/hero-medal.png" alt="">
      <div class="hero-stat"><span>已获得</span><b>2<small> 个</small></b></div>
      <div class="hero-stat"><span>待解锁</span><b class="gray">3<small> 个</small></b></div>
      <div class="hero-stat"><span>来自</span><b class="gray">3<small> 个小队</small></b></div>
      <div class="hero-copy">认真参与小队活动，解锁更多荣誉证书</div>
      <img class="hero-heart" src="all-certificates-assets/icons/heart-line.svg" alt="">
      <img class="hero-gift" src="all-certificates-assets/images/hero-gift.png" alt="">
    </section>

    <nav class="tabs" aria-label="证书筛选">
      <button class="tab active" data-filter="unlocked">已获得</button>
      <button class="tab" data-filter="locked">待解锁</button>
      <button class="tab" data-filter="all">全部</button>
    </nav>

    <section class="grid">
{card_html}
    </section>

    <div class="tip"><img class="bulb" src="all-certificates-assets/icons/bulb.svg" alt="">完成真实反馈和上传实拍，可以解锁更多证书哦～<img class="heart" src="all-certificates-assets/icons/heart-line.svg" alt=""></div>
  </main>
  <div class="toast" id="toast">已更新</div>

  <script>
    const toast = document.getElementById('toast');
    function showToast(text) {{
      toast.textContent = text;
      toast.classList.add('show');
      clearTimeout(window.__toastTimer);
      window.__toastTimer = setTimeout(() => toast.classList.remove('show'), 1400);
    }}
    function applyFilter(filter) {{
      document.querySelectorAll('.cert').forEach(card => {{
        card.style.display = filter === 'all' || card.dataset.state === filter ? 'block' : 'none';
      }});
    }}
    document.addEventListener('click', event => {{
      if (event.target.closest('[data-action="back"]')) {{ location.href = 'certificate.html'; return; }}
      if (event.target.closest('[data-action="filter"]')) {{ showToast('可按全部/已获得/待解锁筛选'); return; }}
      const tab = event.target.closest('.tab');
      if (tab) {{
        document.querySelectorAll('.tab').forEach(item => item.classList.remove('active'));
        tab.classList.add('active');
        applyFilter(tab.dataset.filter);
        return;
      }}
      if (event.target.closest('[data-action="save"]')) {{ showToast('证书图已保存'); return; }}
      if (event.target.closest('[data-action="share"]')) {{ showToast('已打开分享证书'); return; }}
    }});
  </script>
</body>
</html>
"""

(ROOT / "all-certificates.html").write_text(html, encoding="utf-8")

certificate_path = ROOT / "certificate.html"
if certificate_path.exists():
    text = certificate_path.read_text(encoding="utf-8")
    hook = "if(action==='all'){location.href='all-certificates.html';return;}"
    if hook not in text:
        text = text.replace("const action=btn.dataset.action;", f"const action=btn.dataset.action;{hook}", 1)
    certificate_path.write_text(text, encoding="utf-8")

zip_path = BASE / "outputs/kanzhong-standard-mobile-suite.zip"
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
    for path in ROOT.rglob("*"):
        if path.is_file():
            zf.write(path, path.relative_to(ROOT.parent))

print(ROOT / "all-certificates.html")
print(ASSETS)
