from pathlib import Path
import shutil

import clr

clr.AddReference("System.Drawing")
from System.Drawing import Bitmap, Rectangle  # noqa: E402
from System.Drawing.Imaging import ImageFormat  # noqa: E402


BASE = Path(__file__).resolve().parents[1]
REF = BASE / "outputs/kanzhong-complete-original-design-pngs/28-certificate-settings.png"
ROOT = BASE / "outputs/kanzhong-standard-mobile-suite"
ASSETS = ROOT / "certificate-settings-assets"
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

shutil.copy2(REF, ASSETS / "reference-28-certificate-settings.png")

for name, box in {
    "team-avatar.png": (774, 25, 60, 60),
    "hero-medal.png": (58, 138, 156, 150),
    "hero-certificate.png": (600, 122, 213, 168),
    "cert-real.png": (52, 395, 203, 306),
    "cert-verified.png": (52, 777, 203, 306),
    "cert-star.png": (52, 1139, 203, 306),
}.items():
    crop_png(REF, IMG_DIR / name, box)

icons = {
    "back.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44" fill="none" stroke="#2b100d" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"><path d="M27 9 14 22l13 13"/></svg>',
    "down.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" fill="none" stroke="#f24d46" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="m9 12 7 7 7-7"/></svg>',
    "info.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 38 38" fill="none" stroke="#714437" stroke-width="2.4"><circle cx="19" cy="19" r="13"/><path d="M19 17v9M19 12h.1" stroke-linecap="round"/></svg>',
    "more.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 20"><circle cx="12" cy="10" r="2.8" fill="#5c514d"/><circle cx="24" cy="10" r="2.8" fill="#5c514d"/><circle cx="36" cy="10" r="2.8" fill="#5c514d"/></svg>',
    "edit.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42" fill="none" stroke="#ff443d" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="M28 7l7 7-18 18H10v-7L28 7Z"/><path d="M24 11l7 7"/></svg>',
    "eye.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42" fill="none" stroke="#f19a20" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="M5 21s6-10 16-10 16 10 16 10-6 10-16 10S5 21 5 21Z"/><circle cx="21" cy="21" r="5"/></svg>',
    "calendar.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42" fill="none" stroke="#ee8f22" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><rect x="8" y="11" width="26" height="23" rx="4"/><path d="M14 7v8M28 7v8M8 18h26"/></svg>',
    "shield.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42" fill="none" stroke="#ee8f22" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M21 5 34 11v11c0 9-6 15-13 18C14 37 8 31 8 22V11l13-6Z"/><path d="m15 21 4 4 8-11"/></svg>',
    "clock.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42" fill="none" stroke="#ee8f22" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="21" cy="21" r="13"/><path d="M21 12v10l7 4"/></svg>',
    "user.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42" fill="none" stroke="#ee8f22" stroke-width="2.6" stroke-linecap="round"><circle cx="21" cy="15" r="6"/><path d="M9 35c2-9 7-14 12-14s10 5 12 14"/></svg>',
    "plus.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 70 70"><circle cx="35" cy="35" r="25" fill="#fff" stroke="#ff403b" stroke-width="3"/><path d="M35 22v26M22 35h26" stroke="#ff403b" stroke-width="4" stroke-linecap="round"/></svg>',
    "save.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44"><circle cx="22" cy="22" r="15" fill="#fff"/><path d="m15 22 5 5 10-12" fill="none" stroke="#ff403b" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "chat.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 58 58"><circle cx="29" cy="29" r="24" fill="#75bf52"/><path d="M17 20h24v17H27l-7 6v-6h-3z" fill="#fff"/><circle cx="25" cy="28" r="2" fill="#75bf52"/><circle cx="32" cy="28" r="2" fill="#75bf52"/></svg>',
    "camera.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 58 58"><circle cx="29" cy="29" r="24" fill="#ffa43b"/><path d="M18 23h7l3-4h8l3 4h4v17H18z" fill="#fff"/><circle cx="30" cy="31" r="6" fill="none" stroke="#ffa43b" stroke-width="3"/></svg>',
    "doc.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 58 58"><circle cx="29" cy="29" r="24" fill="#ff7b6d"/><path d="M20 15h14l7 7v21H20z" fill="#fff"/><path d="M34 15v8h7" fill="#ff7b6d"/><path d="M25 29h9M25 35h9" stroke="#ff7b6d" stroke-width="3" stroke-linecap="round"/></svg>',
    "cup.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 58 58"><circle cx="29" cy="29" r="24" fill="#5ca9ed"/><path d="M19 17h20v7c0 8-4 13-10 13s-10-5-10-13z" fill="#fff"/><path d="M39 20h5c0 6-2 9-6 10M19 20h-5c0 6 2 9 6 10M24 42h10M21 46h16" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round"/></svg>',
    "lock.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 38 38" fill="none" stroke="#9b9b9b" stroke-width="2.4" stroke-linecap="round"><path d="M12 17v-4c0-5 3-8 7-8s7 3 7 8v4"/><rect x="9" y="17" width="20" height="16" rx="4"/></svg>',
}

for name, text in icons.items():
    (ICON_DIR / name).write_text(text, encoding="utf-8")


templates = [
    {
        "img": "cert-real.png",
        "badge": "已启用",
        "title": "真实体验官",
        "tone": "gold",
        "desc": "感谢你认真分享真实使用体验",
        "rows": [
            ("calendar.svg", "解锁条件", "完成真实反馈 ≥ 1 条"),
            ("shield.svg", "是否需要购物截图", "选填", "上传后更容易通过认证"),
            ("clock.svg", "是否需要队长审核", "on"),
            ("calendar.svg", "每月发放上限", "30 张"),
        ],
    },
    {
        "img": "cert-verified.png",
        "badge": "已启用",
        "title": "认证真实体验官",
        "tone": "purple",
        "desc": "持续分享真实体验，值得信赖",
        "rows": [
            ("calendar.svg", "解锁条件", "完成真实反馈 ≥ 3 条", "且上传实拍照片 ≥ 1 张"),
            ("shield.svg", "是否需要购物截图", "必填"),
            ("clock.svg", "是否需要队长审核", "on"),
            ("calendar.svg", "每月发放上限", "20 张"),
        ],
    },
    {
        "img": "cert-star.png",
        "badge": "已启用",
        "title": "小队贡献之星",
        "tone": "gray",
        "desc": "为小队贡献突出，榜样力量",
        "rows": [
            ("clock.svg", "解锁条件", "小队总榜排名 前10名"),
            ("shield.svg", "是否需要购物截图", "选填", "上传后更容易通过认证"),
            ("user.svg", "是否需要队长审核", "on"),
            ("calendar.svg", "每月发放上限", "10 张"),
        ],
    },
]


def rows_html(rows):
    out = []
    for row in rows:
        icon, label, value = row[:3]
        sub = row[3] if len(row) > 3 else ""
        value_html = '<button class="switch active" data-action="toggle"><i></i></button>' if value == "on" else f"<strong>{value}</strong>"
        out.append(f"""
          <div class="condition-row">
            <img src="certificate-settings-assets/icons/{icon}" alt="">
            <div><span>{label}</span>{f'<small>{sub}</small>' if sub else ''}</div>
            {value_html}
          </div>""")
    return "".join(out)


def template_html(item):
    return f"""
      <article class="template-card {item['tone']}">
        <div class="cert-side">
          <span>{item['badge']}</span>
          <img src="certificate-settings-assets/images/{item['img']}" alt="">
        </div>
        <div class="template-main">
          <div class="template-head">
            <div><h3>{item['title']} <b>♛</b></h3><p>{item['desc']}</p></div>
            <button data-action="more"><img src="certificate-settings-assets/icons/more.svg" alt=""></button>
          </div>
          <div class="condition-box">{rows_html(item['rows'])}</div>
          <div class="card-actions">
            <button class="edit" data-action="edit"><img src="certificate-settings-assets/icons/edit.svg" alt="">编辑条件</button>
            <button class="preview" data-action="preview"><img src="certificate-settings-assets/icons/eye.svg" alt="">预览证书</button>
          </div>
        </div>
      </article>"""


html = f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
  <title>证书设置 - 看中小队</title>
  <style>
    *{{box-sizing:border-box;min-width:0}}html,body{{margin:0;overflow-x:hidden;background:#fff8f3;color:#2b120e;font-family:-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',Arial,sans-serif}}button{{font:inherit;cursor:pointer}}.phone{{width:100%;max-width:852px;margin:0 auto;min-height:100vh;padding:32px 32px 16px;background:linear-gradient(180deg,#fffaf6 0,#fff 70%,#fff8f1 100%)}}
    .top{{height:56px;display:flex;align-items:center;justify-content:center;position:relative;margin-bottom:24px}}.back{{position:absolute;left:0;width:50px;height:50px;border:0;background:transparent;padding:4px}}.back img{{width:100%;height:100%}}.title{{font-size:34px;font-weight:950}}.team-pill{{position:absolute;right:0;height:52px;border:1px solid #f3b9aa;border-radius:28px;background:#fff8f4;color:#f04434;font-size:22px;font-weight:800;display:flex;align-items:center;gap:5px;padding:0 8px 0 20px}}.team-pill .avatar{{width:58px;height:58px;border-radius:50%;object-fit:cover;border:2px solid #f2bd99}}.team-pill .down{{width:24px;height:24px}}
    .hero{{height:218px;border:1px solid #f0d4c2;border-radius:18px;background:linear-gradient(90deg,#fff3e8,#fffaf4);display:grid;grid-template-columns:182px 1fr 216px;align-items:center;overflow:hidden;margin-bottom:25px}}.hero-medal{{width:156px;height:150px;margin-left:26px;object-fit:contain}}.hero-copy h2{{margin:0 0 9px;font-size:28px}}.hero-copy p{{margin:0 0 24px;color:#6b5b55;font-size:18px}}.hero-stats{{display:grid;grid-template-columns:1fr 1fr 1fr}}.hero-stats div{{border-right:1px solid #ead8cf;text-align:center}}.hero-stats div:last-child{{border-right:0}}.hero-stats span{{display:block;color:#65372a;font-size:17px;margin-bottom:8px}}.hero-stats b{{font-size:31px;color:#3a1712}}.hero-stats strong{{font-size:40px;color:#f33d37}}.hero-art{{width:213px;height:168px;object-fit:cover;align-self:stretch}}
    .section-head{{height:44px;display:flex;align-items:center;margin-bottom:7px;padding:0 12px}}.section-head h2{{margin:0;flex:1;font-size:24px}}.section-head span{{font-size:18px;color:#70645f;font-weight:400}}.section-head a{{color:#5d4238;text-decoration:none;font-size:18px;display:flex;align-items:center;gap:6px}}.section-head img{{width:22px}}
    .template-list{{display:flex;flex-direction:column;gap:12px}}.template-card{{min-height:360px;border:1px solid #eee1d8;border-radius:14px;background:#fff;display:grid;grid-template-columns:224px 1fr;gap:18px;padding:20px;box-shadow:0 6px 20px rgba(67,31,14,.04)}}.cert-side{{position:relative}}.cert-side span{{position:absolute;left:-2px;top:-3px;background:#f1ae4d;color:#fff;border-radius:4px;padding:5px 8px;font-size:18px;font-weight:800;z-index:1}}.purple .cert-side span{{background:#a981e7}}.gray .cert-side span{{background:#aaa}}.cert-side img{{width:203px;height:306px;object-fit:contain;display:block}}.template-main{{padding-top:4px}}.template-head{{display:flex;align-items:flex-start;justify-content:space-between;margin-bottom:12px}}.template-head h3{{margin:0 0 7px;font-size:28px}}.template-head h3 b{{display:inline-flex;align-items:center;justify-content:center;width:24px;height:24px;border-radius:50%;background:#f2ad44;color:#fff;font-size:14px;vertical-align:3px}}.purple .template-head h3 b{{background:#9a77e9}}.gray .template-head h3 b{{background:#aaa}}.template-head p{{margin:0;color:#7a706b;font-size:18px}}.template-head button{{width:40px;height:32px;border:0;background:transparent;padding:0}}.template-head button img{{width:36px}}.condition-box{{border:1px solid #eee1d8;border-radius:13px;overflow:hidden}}.condition-row{{min-height:45px;display:grid;grid-template-columns:32px 1fr auto;align-items:center;gap:10px;padding:7px 14px;border-bottom:1px solid #eee1d8;font-size:17px}}.condition-row:last-child{{border-bottom:0}}.condition-row img{{width:22px;height:22px}}.condition-row small{{display:block;color:#8b807b;margin-top:3px}}.condition-row strong{{font-weight:400;color:#2c211d;text-align:right}}.switch{{width:52px;height:29px;border:0;border-radius:18px;background:#f13d38;position:relative}}.switch i{{position:absolute;right:3px;top:3px;width:23px;height:23px;border-radius:50%;background:#fff}}.card-actions{{display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:12px}}.card-actions button{{height:45px;border-radius:24px;background:#fff;display:flex;align-items:center;justify-content:center;gap:8px;font-size:20px;font-weight:750}}.card-actions img{{width:25px}}.edit{{border:1px solid #ff4a42;color:#ff3d38}}.preview{{border:1px solid #f2a33d;color:#e88b1f}}
    .add-card{{height:85px;border:1px dashed #f1cdb7;border-radius:12px;background:#fffdf9;display:grid;grid-template-columns:86px 1fr 40px;align-items:center;margin:12px 0 14px;padding:0 18px}}.add-card img{{width:64px;height:64px}}.add-card h3{{margin:0 0 5px;font-size:24px}}.add-card p{{margin:0;color:#746965;font-size:17px}}.add-card button{{border:0;background:transparent;color:#622b1c;font-size:34px}}
    .preview-bar{{height:112px;border:1px solid #f1dfd1;border-radius:12px;background:#fff6ec;padding:13px 20px;margin-bottom:14px}}.preview-bar h3{{margin:0 0 10px;font-size:20px}}.preview-bar h3 span{{color:#777;font-size:15px;font-weight:400}}.rule-flow{{display:grid;grid-template-columns:1fr 22px 1fr 22px 1fr 22px 1fr 28px;align-items:center;gap:6px}}.rule-flow img{{width:48px;height:48px}}.rule-flow div{{display:grid;grid-template-columns:50px 1fr;align-items:center;gap:7px;font-size:14px}}.rule-flow b{{font-size:15px}}.rule-flow span{{font-size:22px;color:#7a4b2e;text-align:center}}.save{{width:100%;height:76px;border:0;border-radius:39px;background:linear-gradient(90deg,#ff514a,#f52e2f);color:#fff;font-size:31px;font-weight:950;display:flex;align-items:center;justify-content:center;gap:12px;box-shadow:0 10px 22px rgba(242,48,45,.2)}}.save img{{width:38px}}.safe{{text-align:center;color:#8b8582;margin:14px 0 0;font-size:17px}}.safe img{{width:20px;vertical-align:-4px;margin-right:6px}}.toast{{position:fixed;left:50%;bottom:34px;transform:translateX(-50%) translateY(120%);opacity:0;pointer-events:none;background:rgba(45,18,13,.88);color:#fff;padding:12px 20px;border-radius:28px;font-size:16px;transition:.24s}}.toast.show{{opacity:1;transform:translateX(-50%) translateY(0)}}
    @media(max-width:560px){{.phone{{padding:22px 16px 14px}}.top{{height:48px;margin-bottom:18px}}.title{{font-size:25px}}.back{{width:42px;height:42px}}.team-pill{{height:42px;font-size:16px;padding:0 7px 0 12px}}.team-pill .avatar{{width:40px;height:40px}}.hero{{height:auto;grid-template-columns:96px 1fr;padding:14px}}.hero-medal{{width:88px;height:88px;margin:0}}.hero-copy h2{{font-size:21px}}.hero-copy p{{font-size:14px;margin-bottom:10px}}.hero-stats span{{font-size:13px}}.hero-stats b{{font-size:22px}}.hero-stats strong{{font-size:28px}}.hero-art{{display:none}}.section-head{{padding:0}}.section-head h2{{font-size:20px}}.section-head a,.section-head span{{font-size:14px}}.template-card{{grid-template-columns:120px 1fr;gap:10px;padding:12px;min-height:0}}.cert-side span{{font-size:12px}}.cert-side img{{width:112px;height:168px}}.template-head h3{{font-size:19px}}.template-head p{{font-size:13px}}.condition-row{{grid-template-columns:24px 1fr auto;font-size:13px;padding:6px 8px}}.condition-row img{{width:18px;height:18px}}.switch{{width:42px;height:24px}}.switch i{{width:18px;height:18px}}.card-actions{{gap:8px}}.card-actions button{{height:38px;font-size:14px}}.add-card{{grid-template-columns:56px 1fr 30px;height:72px}}.add-card img{{width:46px;height:46px}}.add-card h3{{font-size:18px}}.add-card p{{font-size:13px}}.preview-bar{{height:auto;padding:10px}}.rule-flow{{grid-template-columns:1fr 12px 1fr;gap:4px}}.rule-flow div{{grid-template-columns:34px 1fr;font-size:12px}}.rule-flow img{{width:32px;height:32px}}.rule-flow span:nth-of-type(n+3),.rule-flow div:nth-of-type(n+4){{display:none}}.save{{height:58px;font-size:23px}}}}
  </style>
</head>
<body>
  <main class="phone">
    <header class="top">
      <button class="back" data-link="captain-dashboard.html" aria-label="返回"><img src="certificate-settings-assets/icons/back.svg" alt=""></button>
      <div class="title">证书设置</div>
      <button class="team-pill" data-link="switch-team.html">小凤小队 <img class="down" src="certificate-settings-assets/icons/down.svg" alt=""><img class="avatar" src="certificate-settings-assets/images/team-avatar.png" alt=""></button>
    </header>
    <section class="hero">
      <img class="hero-medal" src="certificate-settings-assets/images/hero-medal.png" alt="">
      <div class="hero-copy">
        <h2>小凤小队证书管理</h2>
        <p>认证队员真实体验，给予荣誉认可</p>
        <div class="hero-stats"><div><span>已启用证书</span><b><strong>3</strong> 个</b></div><div><span>本月已发放</span><b>42 张</b></div><div><span>待发放证书</span><b>9 张</b></div></div>
      </div>
      <img class="hero-art" src="certificate-settings-assets/images/hero-certificate.png" alt="">
    </section>
    <div class="section-head"><h2>证书模板管理 <span>（可拖拽排序）</span></h2><a href="rules.html"><img src="certificate-settings-assets/icons/info.svg" alt="">证书说明</a></div>
    <section class="template-list">
      {''.join(template_html(item) for item in templates)}
    </section>
    <section class="add-card" data-action="add"><img src="certificate-settings-assets/icons/plus.svg" alt=""><div><h3>新增证书模板</h3><p>自定义解锁条件，创建专属证书</p></div><button>›</button></section>
    <section class="preview-bar">
      <h3>解锁条件编辑预览 <span>ⓘ</span></h3>
      <div class="rule-flow">
        <div><img src="certificate-settings-assets/icons/chat.svg" alt=""><b>完成真实反馈<br>≥ 3 条</b></div><span>+</span>
        <div><img src="certificate-settings-assets/icons/camera.svg" alt=""><b>上传产品实拍<br>≥ 1 张</b></div><span>+</span>
        <div><img src="certificate-settings-assets/icons/doc.svg" alt=""><b>上传购物截图<br>（可选）</b></div><span>+</span>
        <div><img src="certificate-settings-assets/icons/cup.svg" alt=""><b>小队总榜排名<br>前 10 名</b></div><span>›</span>
      </div>
    </section>
    <button class="save" data-action="save"><img src="certificate-settings-assets/icons/save.svg" alt="">保存设置</button>
    <p class="safe"><img src="certificate-settings-assets/icons/lock.svg" alt="">设置仅队长可见，修改后立即生效</p>
  </main>
  <div class="toast" id="toast"></div>
  <script>
    const toast = document.getElementById('toast');
    function showToast(text){{ toast.textContent=text; toast.classList.add('show'); clearTimeout(window.__t); window.__t=setTimeout(()=>toast.classList.remove('show'),1400); }}
    document.addEventListener('click', event => {{
      const link = event.target.closest('[data-link]');
      if(link){{ location.href = link.dataset.link; return; }}
      const action = event.target.closest('[data-action]');
      if(action){{ const map={{toggle:'审核开关已切换',more:'更多证书操作',edit:'打开证书条件编辑',preview:'预览证书效果',add:'新增证书模板',save:'证书设置已保存'}}; showToast(map[action.dataset.action] || '已处理'); }}
    }});
  </script>
</body>
</html>
"""

(ROOT / "certificate-settings.html").write_text(html, encoding="utf-8")
print(ROOT / "certificate-settings.html")
