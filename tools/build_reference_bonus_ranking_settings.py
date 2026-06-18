from pathlib import Path
import shutil

import clr

clr.AddReference("System.Drawing")
from System.Drawing import Bitmap, Rectangle  # noqa: E402
from System.Drawing.Imaging import ImageFormat  # noqa: E402


BASE = Path(__file__).resolve().parents[1]
REF = BASE / "outputs/kanzhong-complete-original-design-pngs/30-bonus-ranking-settings.png"
ROOT = BASE / "outputs/kanzhong-standard-mobile-suite"
ASSETS = ROOT / "bonus-ranking-settings-assets"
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

shutil.copy2(REF, ASSETS / "reference-30-bonus-ranking-settings.png")

for name, box in {
    "team-avatar.png": (775, 27, 58, 58),
    "hero-trophy.png": (480, 128, 312, 208),
    "rank-shampoo.png": (115, 620, 64, 64),
    "rank-kettle.png": (115, 706, 64, 64),
    "rank-cream.png": (115, 794, 64, 64),
    "rank-handcream.png": (115, 882, 64, 64),
}.items():
    crop_png(REF, IMG_DIR / name, box)

icons = {
    "back.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44" fill="none" stroke="#2b100d" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"><path d="M27 9 14 22l13 13"/></svg>',
    "down.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" fill="none" stroke="#f24d46" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="m9 12 7 7 7-7"/></svg>',
    "info.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 38 38" fill="none" stroke="#777" stroke-width="2.4"><circle cx="19" cy="19" r="13"/><path d="M19 17v9M19 12h.1" stroke-linecap="round"/></svg>',
    "shield.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42" fill="none" stroke="#c86f2c" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M21 5 34 11v11c0 9-6 15-13 18C14 37 8 31 8 22V11l13-6Z"/><path d="m15 21 4 4 8-11"/></svg>',
    "drag.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44" fill="none" stroke="#ff403b" stroke-width="3" stroke-linecap="round"><path d="M12 14h20M12 22h20M12 30h20"/></svg>',
    "crown.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 78 78"><defs><linearGradient id="g" x1="0" x2="1"><stop stop-color="#ffd27a"/><stop offset="1" stop-color="#f3a62c"/></linearGradient></defs><circle cx="39" cy="39" r="34" fill="url(#g)"/><path d="m20 45 4-19 11 11 8-16 9 16 11-11 4 19H20Z" fill="#fff5d7"/><path d="M23 50h32" stroke="#fff" stroke-width="5" stroke-linecap="round"/></svg>',
    "other.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 78 78"><defs><linearGradient id="g" x1="0" x2="1"><stop stop-color="#958cff"/><stop offset="1" stop-color="#6568ee"/></linearGradient></defs><rect x="10" y="10" width="58" height="58" rx="14" fill="url(#g)"/><circle cx="29" cy="29" r="7" fill="#fff"/><circle cx="49" cy="29" r="7" fill="#fff"/><circle cx="29" cy="49" r="7" fill="#fff"/><circle cx="49" cy="49" r="7" fill="#fff"/></svg>',
    "plus.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42" fill="none" stroke="#ff403b" stroke-width="2.8" stroke-linecap="round"><circle cx="21" cy="21" r="13" stroke-dasharray="5 4"/><path d="M21 14v14M14 21h14"/></svg>',
    "radio-on.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42"><circle cx="21" cy="21" r="14" fill="#ff4a42"/><path d="m15 21 4 4 8-10" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "radio-off.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42"><circle cx="21" cy="21" r="13" fill="#fff" stroke="#aaa" stroke-width="2.4"/></svg>',
    "trophy-gold.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 46 46"><path d="M13 9h20v7c0 8-4 13-10 13s-10-5-10-13z" fill="#f5a51f"/><path d="M33 12h7c0 7-3 10-8 11M13 12H6c0 7 3 10 8 11" fill="none" stroke="#f5a51f" stroke-width="3"/><path d="M20 29h6v8h8v4H12v-4h8z" fill="#f5a51f"/></svg>',
    "trophy-silver.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 46 46"><path d="M13 9h20v7c0 8-4 13-10 13s-10-5-10-13z" fill="#aeb4ba"/><path d="M20 29h6v8h8v4H12v-4h8z" fill="#aeb4ba"/></svg>',
    "medal.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 46 46"><circle cx="23" cy="20" r="12" fill="#e89539"/><path d="m17 31-4 10 8-4 8 4-4-10" fill="#e89539"/><path d="m23 13 2.2 4.4 4.8.7-3.5 3.4.8 4.8-4.3-2.3-4.3 2.3.8-4.8-3.5-3.4 4.8-.7L23 13Z" fill="#fff5d5"/></svg>',
    "people.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 46 46"><circle cx="17" cy="18" r="7" fill="#eaa15a"/><circle cx="31" cy="19" r="6" fill="#eaa15a"/><path d="M5 39c3-10 8-15 14-15s11 5 14 15" fill="#eaa15a"/><path d="M28 25c6 1 10 6 12 14" fill="#eaa15a"/></svg>',
    "save.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44"><rect x="10" y="8" width="25" height="28" rx="4" fill="#fff"/><path d="M15 15h14M15 22h14M15 29h10" stroke="#ff403b" stroke-width="3" stroke-linecap="round"/></svg>',
    "bulb.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 38 38" fill="none" stroke="#999" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 17a7 7 0 1 1 14 0c0 4-4 6-4 10h-6c0-4-4-6-4-10Z"/><path d="M16 31h6M17 35h4"/></svg>',
}
for name, text in icons.items():
    (ICON_DIR / name).write_text(text, encoding="utf-8")


ranks = [
    ("crown.svg", "小队总榜", "1 个总榜", "1,500", "18.75%"),
    ("rank-shampoo.png", "洗发水产品榜", "产品榜第 1 名", "1,000", "12.50%"),
    ("rank-kettle.png", "养生壶产品榜", "产品榜第 2 名", "800", "10.00%"),
    ("rank-cream.png", "面霜产品榜", "产品榜第 3 名", "600", "7.50%"),
    ("rank-handcream.png", "护手霜产品榜", "产品榜第 4 名", "500", "6.25%"),
    ("other.svg", "其他产品榜", "共 6 个产品榜", "2,600", "32.50%"),
]


def rank_rows():
    out = []
    for icon, name, sub, money, percent in ranks:
        src = f"bonus-ranking-settings-assets/images/{icon}" if icon.endswith(".png") else f"bonus-ranking-settings-assets/icons/{icon}"
        out.append(f"""
          <div class="rank-row">
            <img class="drag" src="bonus-ranking-settings-assets/icons/drag.svg" alt="">
            <img class="rank-icon" src="{src}" alt="">
            <div class="rank-name"><b>{name}</b><span>{sub}</span></div>
            <div class="money"><small>￥</small><input value="{money}"></div>
            <span class="percent">{percent}</span>
            <button class="switch" data-action="toggle"><i></i></button>
          </div>""")
    return "".join(out)


preview_rows = [
    ("trophy-gold.svg", "第 1 名", "排名第 1 名", "20%"),
    ("trophy-silver.svg", "第 2 - 3 名", "并列第 2 - 3 名，各获得", "10%"),
    ("medal.svg", "第 4 - 10 名", "名次 4 - 10 名，平分", "30%"),
    ("people.svg", "其他名次", "第 11 名及以后，按贡献值排名分配", "40%"),
]


def preview_html():
    return "".join(
        f"""<div class="preview-row"><img src="bonus-ranking-settings-assets/icons/{icon}" alt=""><b>{title}</b><span>{desc}</span><strong>{pct}</strong></div>"""
        for icon, title, desc, pct in preview_rows
    )


html = f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
  <title>榜单奖金配置 - 看中小队</title>
  <style>
    *{{box-sizing:border-box;min-width:0}}html,body{{margin:0;overflow-x:hidden;background:#fff8f3;color:#2b120e;font-family:-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',Arial,sans-serif}}button,input{{font:inherit}}button{{cursor:pointer}}.phone{{width:100%;max-width:852px;margin:0 auto;min-height:100vh;padding:32px 32px 18px;background:linear-gradient(180deg,#fffaf6 0,#fff 70%,#fff8f1 100%)}}
    .top{{height:56px;display:flex;align-items:center;justify-content:center;position:relative;margin-bottom:24px}}.back{{position:absolute;left:0;width:50px;height:50px;border:0;background:transparent;padding:4px}}.back img{{width:100%;height:100%}}.title{{font-size:34px;font-weight:950}}.team-pill{{position:absolute;right:0;height:52px;border:1px solid #f3b9aa;border-radius:28px;background:#fff8f4;color:#f04434;font-size:22px;font-weight:800;display:flex;align-items:center;gap:5px;padding:0 8px 0 20px}}.team-pill .avatar{{width:58px;height:58px;border-radius:50%;object-fit:cover;border:2px solid #f2bd99}}.team-pill .down{{width:24px;height:24px}}
    .hero{{height:263px;border:1px solid #f0d4c2;border-radius:18px;background:linear-gradient(90deg,#fff4e8,#fffaf5);position:relative;overflow:hidden;margin-bottom:24px}}.hero-art{{position:absolute;right:18px;top:19px;width:312px;height:208px;object-fit:contain}}.hero-copy{{position:relative;z-index:1;padding:36px 0 0 34px;width:470px}}.hero-copy h2{{margin:0 0 8px;font-size:24px;font-weight:650;display:flex;align-items:center;gap:8px}}.hero-copy h2 img{{width:22px}}.hero-copy strong{{display:block;color:#ff3c36;font-size:70px;line-height:1.05;letter-spacing:1px}}.hero-copy strong small{{font-size:32px;margin-right:4px}}.hero-copy p{{margin:12px 0 22px;color:#321b17;font-size:23px}}.hero-tip{{display:flex;align-items:center;gap:10px;color:#7b3d20;font-size:20px}}.hero-tip img{{width:27px}}
    .card{{border:1px solid #f1e4dd;border-radius:18px;background:#fff;box-shadow:0 6px 22px rgba(70,31,14,.05);padding:21px 22px;margin-bottom:18px}}.section-title{{height:43px;display:flex;align-items:center;border-bottom:1px solid #eee5df;margin-bottom:6px}}.section-title h2{{margin:0;flex:1;font-size:25px}}.section-title h2 span{{font-size:18px;color:#777;font-weight:400}}.section-title b{{font-size:20px;color:#777;font-weight:400}}.rank-head,.rank-row{{display:grid;grid-template-columns:50px 78px 1fr 185px 115px 82px;align-items:center}}.rank-head{{height:48px;color:#8a7f7a;font-size:18px;text-align:center}}.rank-head span:nth-child(1){{grid-column:2/4}}.rank-row{{min-height:87px;border-bottom:1px solid #eee5df}}.rank-row:first-of-type{{background:linear-gradient(90deg,#fff2e4,#fff);border-radius:15px;border-bottom:0;margin-bottom:2px}}.rank-row:last-of-type{{border-bottom:0}}.drag{{width:32px;height:32px}}.rank-icon{{width:64px;height:64px;border-radius:9px;object-fit:cover}}.rank-name b{{display:block;font-size:22px;margin-bottom:4px}}.rank-name span{{color:#6e625e;font-size:17px}}.money{{height:58px;border:1px solid #ded9d6;border-radius:12px;display:flex;align-items:center;padding:0 15px;background:#fff}}.money small{{font-size:21px;color:#777;margin-right:12px}}.money input{{border:0;outline:0;width:100%;font-size:24px;font-weight:750;color:#211512;background:transparent}}.percent{{text-align:center;color:#777;font-size:23px}}.switch{{width:58px;height:34px;border:0;border-radius:20px;background:#f23d38;position:relative}}.switch i{{position:absolute;right:4px;top:4px;width:26px;height:26px;background:#fff;border-radius:50%}}.add-rank{{height:58px;border:0;background:transparent;color:#ff3e38;font-size:25px;font-weight:750;display:flex;align-items:center;justify-content:center;gap:8px;width:100%;border-top:1px solid #eee5df}}.add-rank img{{width:30px}}
    .method-title{{font-size:25px;font-weight:850;margin-bottom:16px;display:flex;gap:8px;align-items:center}}.method-title img{{width:22px}}.method-options{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:16px;margin-bottom:22px}}.method{{height:92px;border:1px solid #eaded7;border-radius:13px;background:#fff;display:grid;grid-template-columns:38px 1fr;align-items:center;padding:0 14px;text-align:left}}.method.active{{border-color:#ff3e38;background:#fffdfb}}.method img{{width:32px;height:32px;grid-row:1/3}}.method b{{font-size:20px;color:#2b120e}}.method span{{color:#777;font-size:16px}}.preview-title{{font-size:18px;color:#6d625d;margin-bottom:12px}}.preview-box{{border:1px solid #f0dfd2;border-radius:13px;overflow:hidden;margin-bottom:21px;background:#fffdfb}}.preview-row{{height:67px;display:grid;grid-template-columns:50px 145px 1fr 78px;align-items:center;border-bottom:1px solid #eee4dc;padding:0 18px}}.preview-row:last-child{{border-bottom:0}}.preview-row img{{width:36px;height:36px}}.preview-row b{{font-size:21px}}.preview-row span{{color:#746966;font-size:18px}}.preview-row strong{{color:#ff3c36;font-size:24px;text-align:right}}.notice{{height:55px;border-radius:12px;background:#fff3e4;display:flex;align-items:center;gap:12px;padding:0 25px;color:#8d4a26;font-size:18px}}.notice img{{width:31px}}
    .save{{margin-top:22px;width:100%;height:76px;border:0;border-radius:39px;background:linear-gradient(90deg,#ff514a,#f52e2f);color:#fff;font-size:31px;font-weight:950;display:flex;align-items:center;justify-content:center;gap:12px;box-shadow:0 10px 22px rgba(242,48,45,.2)}}.save img{{width:38px}}.safe{{text-align:center;color:#8b8582;margin:14px 0 0;font-size:17px}}.safe img{{width:21px;vertical-align:-4px;margin-right:6px}}.toast{{position:fixed;left:50%;bottom:34px;transform:translateX(-50%) translateY(120%);opacity:0;pointer-events:none;background:rgba(45,18,13,.88);color:#fff;padding:12px 20px;border-radius:28px;font-size:16px;transition:.24s}}.toast.show{{opacity:1;transform:translateX(-50%) translateY(0)}}
    @media(max-width:560px){{.phone{{padding:22px 16px 14px}}.top{{height:48px;margin-bottom:18px}}.title{{font-size:25px}}.back{{width:42px;height:42px}}.team-pill{{height:42px;font-size:16px;padding:0 7px 0 12px}}.team-pill .avatar{{width:40px;height:40px}}.hero{{height:220px}}.hero-art{{width:190px;height:140px;right:6px;top:38px;opacity:.9}}.hero-copy{{padding:24px 0 0 18px;width:74%}}.hero-copy h2{{font-size:19px}}.hero-copy strong{{font-size:46px}}.hero-copy p{{font-size:16px}}.hero-tip{{font-size:14px}}.card{{padding:14px 12px}}.section-title h2,.method-title{{font-size:20px}}.section-title b{{font-size:14px}}.rank-head{{display:none}}.rank-row{{grid-template-columns:34px 50px 1fr 92px 58px 52px;min-height:76px;gap:6px}}.rank-icon{{width:46px;height:46px}}.rank-name b{{font-size:16px}}.rank-name span{{font-size:12px}}.money{{height:42px;padding:0 7px}}.money small{{font-size:14px;margin-right:4px}}.money input{{font-size:16px}}.percent{{font-size:15px}}.switch{{width:44px;height:26px}}.switch i{{width:20px;height:20px;right:3px;top:3px}}.method-options{{grid-template-columns:1fr;gap:9px}}.method{{height:66px}}.preview-row{{grid-template-columns:38px 92px 1fr 48px;height:auto;min-height:58px;padding:8px}}.preview-row b{{font-size:15px}}.preview-row span{{font-size:12px}}.preview-row strong{{font-size:17px}}.notice{{height:auto;min-height:48px;font-size:14px;padding:8px 12px}}.save{{height:58px;font-size:23px}}}}
  </style>
</head>
<body>
  <main class="phone">
    <header class="top">
      <button class="back" data-link="captain-dashboard.html" aria-label="返回"><img src="bonus-ranking-settings-assets/icons/back.svg" alt=""></button>
      <div class="title">榜单奖金配置</div>
      <button class="team-pill" data-link="switch-team.html">小凤小队 <img class="down" src="bonus-ranking-settings-assets/icons/down.svg" alt=""><img class="avatar" src="bonus-ranking-settings-assets/images/team-avatar.png" alt=""></button>
    </header>
    <section class="hero">
      <img class="hero-art" src="bonus-ranking-settings-assets/images/hero-trophy.png" alt="">
      <div class="hero-copy">
        <h2>本月小队总奖金 <img src="bonus-ranking-settings-assets/icons/info.svg" alt=""></h2>
        <strong><small>¥</small>8,000</strong>
        <p>由 10 个产品榜 + 1 个小队总榜组成</p>
        <div class="hero-tip"><img src="bonus-ranking-settings-assets/icons/shield.svg" alt="">奖金将按本配置分配给各榜单</div>
      </div>
    </section>
    <section class="card">
      <div class="section-title"><h2>榜单奖金分配 <span>（可拖拽调整顺序）</span></h2><b>已分配 100%（¥8,000）</b></div>
      <div class="rank-head"><span>榜单名称</span><span>奖金金额</span><span>占比</span><span>是否启用</span></div>
      {rank_rows()}
      <button class="add-rank" data-action="add"><img src="bonus-ranking-settings-assets/icons/plus.svg" alt="">添加产品榜</button>
    </section>
    <section class="card">
      <div class="method-title">分配方式 <img src="bonus-ranking-settings-assets/icons/info.svg" alt=""></div>
      <div class="method-options">
        <button class="method active" data-action="method"><img src="bonus-ranking-settings-assets/icons/radio-on.svg" alt=""><b>按排名分配</b><span>按名次设置比例</span></button>
        <button class="method" data-action="method"><img src="bonus-ranking-settings-assets/icons/radio-off.svg" alt=""><b>按贡献比例</b><span>按贡献值占比分配</span></button>
        <button class="method" data-action="method"><img src="bonus-ranking-settings-assets/icons/radio-off.svg" alt=""><b>自定义</b><span>自定义名次区间与比例</span></button>
      </div>
      <div class="preview-title">分配预览（以小队总榜为例）</div>
      <div class="preview-box">{preview_html()}</div>
      <div class="notice"><img src="bonus-ranking-settings-assets/icons/shield.svg" alt="">修改后仅影响本月未结算的榜单，已结算的榜单不受影响。</div>
    </section>
    <button class="save" data-action="save"><img src="bonus-ranking-settings-assets/icons/save.svg" alt="">保存配置</button>
    <p class="safe"><img src="bonus-ranking-settings-assets/icons/bulb.svg" alt="">奖金将在次月自动结算并公示榜单</p>
  </main>
  <div class="toast" id="toast"></div>
  <script>
    const toast = document.getElementById('toast');
    function showToast(text){{ toast.textContent=text; toast.classList.add('show'); clearTimeout(window.__t); window.__t=setTimeout(()=>toast.classList.remove('show'),1400); }}
    document.addEventListener('click', event => {{
      const link = event.target.closest('[data-link]');
      if(link){{ location.href = link.dataset.link; return; }}
      const method = event.target.closest('.method');
      if(method){{ document.querySelectorAll('.method').forEach(m=>m.classList.remove('active')); method.classList.add('active'); showToast('已切换分配方式'); return; }}
      const action = event.target.closest('[data-action]');
      if(action){{ const map={{toggle:'榜单启用状态已切换',add:'添加产品榜',save:'榜单奖金配置已保存'}}; showToast(map[action.dataset.action] || '已处理'); }}
    }});
  </script>
</body>
</html>
"""

(ROOT / "bonus-ranking-settings.html").write_text(html, encoding="utf-8")
print(ROOT / "bonus-ranking-settings.html")
