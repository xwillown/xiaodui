from pathlib import Path
import shutil

import clr

clr.AddReference("System.Drawing")
from System.Drawing import Bitmap, Rectangle  # noqa: E402
from System.Drawing.Imaging import ImageFormat  # noqa: E402


BASE = Path(__file__).resolve().parents[1]
REF = BASE / "outputs/kanzhong-complete-original-design-pngs/26-review-recommendations.png"
ROOT = BASE / "outputs/kanzhong-standard-mobile-suite"
ASSETS = ROOT / "review-recommendations-assets"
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

shutil.copy2(REF, ASSETS / "reference-26-review-recommendations.png")

for name, box in {
    "team-avatar.png": (777, 26, 58, 58),
    "summary-clipboard.png": (78, 116, 160, 142),
    "member-xiaoyudi.png": (126, 452, 70, 70),
    "member-yangguang.png": (126, 903, 70, 70),
    "member-meihao.png": (126, 1355, 70, 70),
    "product-kettle.png": (66, 555, 190, 173),
    "product-cream.png": (66, 1006, 190, 173),
    "product-shampoo.png": (66, 1456, 190, 173),
}.items():
    crop_png(REF, IMG_DIR / name, box)

icons = {
    "back.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44" fill="none" stroke="#2b100d" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"><path d="M27 9 14 22l13 13"/></svg>',
    "down.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" fill="none" stroke="#f24d46" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="m9 12 7 7 7-7"/></svg>',
    "filter.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44" fill="none" stroke="#6e625e" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="M8 11h28L25 24v9l-6 3V24L8 11Z"/></svg>',
    "sort.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" fill="none" stroke="#5f514c" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="m9 12 7 7 7-7"/></svg>',
    "circle.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 46 46"><circle cx="23" cy="23" r="15" fill="#fff" stroke="#a9a9a9" stroke-width="2.4"/></svg>',
    "clock.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 38 38" fill="none" stroke="#8a8581" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="19" cy="19" r="13"/><path d="M19 11v9l6 4"/></svg>',
    "ok-green.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 38 38"><circle cx="19" cy="19" r="12" fill="#53b95b"/><path d="m13 19 4 4 9-10" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "ok-white.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44"><circle cx="22" cy="22" r="15" fill="#fff"/><path d="m15 22 5 5 10-12" fill="none" stroke="#ff4a42" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "x.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44" fill="none" stroke="#3e312d" stroke-width="3" stroke-linecap="round"><path d="M15 15l14 14M29 15 15 29"/></svg>',
    "alert.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44"><path d="M22 6 40 36H4L22 6Z" fill="#ff443d"/><path d="M22 17v9" stroke="#fff" stroke-width="4" stroke-linecap="round"/><circle cx="22" cy="32" r="2.4" fill="#fff"/></svg>',
    "shield.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42" fill="none" stroke="#b56c31" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M21 5 34 11v11c0 9-6 15-13 18C14 37 8 31 8 22V11l13-6Z"/><path d="m15 21 4 4 8-11"/></svg>',
}

for name, text in icons.items():
    (ICON_DIR / name).write_text(text, encoding="utf-8")


items = [
    {
        "avatar": "member-xiaoyudi.png",
        "member": "小雨滴",
        "time": "今天 10:25",
        "product": "product-kettle.png",
        "title": "养生壶 1.5L",
        "cat": "家居日用",
        "desc": "智能恒温，多功能煮养一体壶",
        "reason": "家里人都喜欢喝花茶，这款容量够大，功能齐全，恒温也很方便，性价比很高，推荐给小队姐妹们～",
        "used": "我用过",
        "submit": "2024.05.26 10:25",
        "blocked": False,
    },
    {
        "avatar": "member-yangguang.png",
        "member": "阳光小妹",
        "time": "今天 09:48",
        "product": "product-cream.png",
        "title": "保湿修护面霜",
        "cat": "护肤美妆",
        "desc": "深层补水修护，敏感肌可用",
        "reason": "换季皮肤容易干，这款面霜很滋润不油腻，修护效果不错，已经回购好几次了。",
        "used": "我用过",
        "submit": "2024.05.26 09:48",
        "blocked": False,
    },
    {
        "avatar": "member-meihao.png",
        "member": "美好生活",
        "time": "今天 09:20",
        "product": "product-shampoo.png",
        "title": "氨基酸柔顺洗发水套装",
        "cat": "个护清洁",
        "desc": "温和清洁，柔顺蓬松不毛躁",
        "reason": "味道好闻，用完头发柔顺不打结，控油效果也不错，会继续回购。",
        "used": "我用过",
        "submit": "",
        "blocked": True,
    },
]


def card_html(item):
    blocked = item["blocked"]
    disabled = " disabled" if blocked else ""
    warning = """
        <div class="warning"><img src="review-recommendations-assets/icons/alert.svg" alt=""><b>该产品已由娜姐小队录入，不能通过</b><a>查看详情</a></div>
    """ if blocked else ""
    meta = f"""
        <div class="checkline"><img src="review-recommendations-assets/icons/clock.svg" alt="">提交时间：{item['submit']}<i></i><img src="review-recommendations-assets/icons/ok-green.svg" alt="">重复检查：<b>通过，可入库</b></div>
    """ if not blocked else ""
    return f"""
      <article class="review-card{' blocked' if blocked else ''}">
        <div class="member-line">
          <button class="select"><img src="review-recommendations-assets/icons/circle.svg" alt=""></button>
          <img class="avatar" src="review-recommendations-assets/images/{item['avatar']}" alt="">
          <div><h3>{item['member']} <span>小队成员</span></h3><p>提交时间： {item['time']}</p></div>
          <em>待审核</em>
        </div>
        <div class="product-line">
          <img class="product" src="review-recommendations-assets/images/{item['product']}" alt="">
          <div class="product-info">
            <h4>{item['title']} <span>{item['cat']}</span></h4>
            <p class="desc">{item['desc']}</p>
            <p class="reason"><b>推荐理由：</b>{item['reason']}</p>
            <p class="used">是否用过： <b>{item['used']}</b></p>
          </div>
        </div>
        {meta}
        {warning}
        <div class="actions">
          <button class="pass{disabled}" data-action="pass" {'disabled' if blocked else ''}><img src="review-recommendations-assets/icons/ok-white.svg" alt="">通过入库</button>
          <button class="reject" data-action="reject"><img src="review-recommendations-assets/icons/x.svg" alt="">拒绝</button>
          <button class="detail" data-action="detail">查看详情</button>
        </div>
      </article>"""


html = f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
  <title>审核推荐 - 看中小队</title>
  <style>
    *{{box-sizing:border-box;min-width:0}}html,body{{margin:0;overflow-x:hidden;background:#fff8f3;color:#2b120e;font-family:-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',Arial,sans-serif}}button{{font:inherit;cursor:pointer}}.phone{{width:100%;max-width:852px;margin:0 auto;min-height:100vh;padding:34px 34px 0;background:linear-gradient(180deg,#fffaf6 0,#fff 68%,#fff8f1 100%)}}
    .top{{height:56px;display:flex;align-items:center;justify-content:center;position:relative;margin-bottom:24px}}.back{{position:absolute;left:0;width:50px;height:50px;border:0;background:transparent;padding:4px}}.back img{{width:100%;height:100%}}.title{{font-size:34px;font-weight:950}}.team-pill{{position:absolute;right:0;height:52px;border:0;border-radius:28px;background:#ffe8d9;color:#f04434;font-size:22px;font-weight:800;display:flex;align-items:center;gap:5px;padding:0 8px 0 20px}}.team-pill .avatar{{width:58px;height:58px;border-radius:50%;object-fit:cover;border:2px solid #f2bd99}}.team-pill .down{{width:24px;height:24px}}
    .summary{{height:183px;border:1px solid #f0d5c4;border-radius:20px;background:linear-gradient(90deg,#fff6eb,#fffdf9);display:grid;grid-template-columns:210px repeat(4,1fr);align-items:center;overflow:hidden;margin-bottom:25px}}.summary-art{{height:100%;display:flex;align-items:center;justify-content:center}}.summary-art img{{width:155px;height:137px;object-fit:contain}}.stat{{height:86px;border-left:1px solid #ead8cf;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px}}.stat span{{font-size:22px;color:#4d342d}}.stat b{{font-size:40px;color:#2d1a16;line-height:1}}.stat.hot b{{color:#f33d37}}.tip{{grid-column:2/6;text-align:center;color:#934f2b;font-size:18px;margin-top:-24px}}.tip img{{width:22px;vertical-align:-5px;margin-right:6px}}
    .tabs{{height:60px;display:grid;grid-template-columns:1fr 1fr 1fr;border-radius:22px 22px 0 0;overflow:hidden;background:#f7f3ef;margin-bottom:0}}.tab{{border:0;border-right:1px solid #e5d9d1;background:transparent;color:#6c625e;font-size:22px}}.tab:last-child{{border-right:0}}.tab.active{{background:linear-gradient(90deg,#ff4841,#f52d2e);color:#fff;font-weight:850}}
    .panel{{background:#fff;border-radius:0 0 20px 20px;padding:22px 16px 0;box-shadow:0 8px 26px rgba(55,24,12,.06)}}.toolbar{{height:42px;display:flex;align-items:center;justify-content:space-between;padding:0 16px;margin-bottom:18px;color:#554943;font-size:19px}}.toolbar button{{border:0;background:transparent;color:#4c3b35;display:flex;align-items:center;gap:7px;font-size:20px}}.toolbar img{{width:28px;height:28px}}
    .review-card{{border-radius:18px;background:#fff;box-shadow:0 4px 18px rgba(70,31,14,.08);padding:22px 18px 18px;margin-bottom:18px}}.member-line{{display:grid;grid-template-columns:42px 70px 1fr 92px;gap:13px;align-items:center;margin-bottom:16px}}.select{{width:42px;height:42px;border:0;background:transparent;padding:0}}.select img{{width:42px;height:42px}}.avatar{{width:70px;height:70px;border-radius:50%;object-fit:cover}}.member-line h3{{margin:0 0 5px;font-size:24px}}.member-line h3 span{{display:inline-flex;margin-left:6px;padding:2px 8px;border-radius:8px;background:#fff0e5;color:#aa6332;font-size:17px;font-weight:500}}.member-line p{{margin:0;color:#7f7772;font-size:17px}}.member-line em{{justify-self:end;font-style:normal;background:#fff1df;color:#ff8b12;border-radius:10px;padding:8px 12px;font-size:22px;font-weight:800;white-space:nowrap}}
    .product-line{{display:grid;grid-template-columns:190px 1fr;gap:28px;align-items:start}}.product{{width:190px;height:173px;border-radius:10px;object-fit:cover}}.product-info h4{{margin:6px 0 10px;font-size:27px;font-weight:850}}.product-info h4 span{{display:inline-block;margin-left:9px;padding:3px 10px;border-radius:8px;background:#fff0e4;color:#9d5d2e;font-size:17px;font-weight:500;vertical-align:4px}}.desc{{margin:0 0 16px;color:#51423d;font-size:22px}}.reason{{margin:0 0 10px;color:#4a3b35;font-size:18px;line-height:1.6;text-align:left}}.used{{margin:0;font-size:18px}}.used b{{color:#179a3b;background:#eaf8ec;border-radius:5px;padding:2px 8px}}
    .checkline{{height:48px;margin-top:12px;border-top:1px solid #eee2da;display:flex;align-items:center;gap:8px;color:#786d68;font-size:18px}}.checkline img{{width:24px;height:24px}}.checkline i{{height:18px;width:1px;background:#e0d5cf;margin:0 8px}}.checkline b{{color:#209e36}}.warning{{margin-top:12px;height:48px;border-radius:10px;background:linear-gradient(90deg,#fff0f0,#ffe7e5);display:flex;align-items:center;gap:10px;padding:0 16px;color:#f03431;font-size:19px}}.warning img{{width:28px;height:28px}}.warning b{{font-weight:850;flex:1}}.warning a{{color:#f03431;white-space:nowrap}}
    .actions{{display:grid;grid-template-columns:1.15fr 1fr 1fr;gap:18px;margin-top:13px}}.actions button{{height:54px;border-radius:27px;font-size:23px;display:flex;align-items:center;justify-content:center;gap:8px}}.actions img{{width:30px;height:30px}}.pass{{border:0;background:linear-gradient(90deg,#ff5049,#f52e2f);color:#fff;font-weight:850}}.pass.disabled{{background:#eee;color:#c4c4c4}}.reject,.detail{{border:1px solid #d4cbc7;background:#fff;color:#322622}}.reject{{color:#3e312d}}.bulk{{position:sticky;bottom:0;height:87px;margin:0 -16px;background:rgba(255,255,255,.96);display:grid;grid-template-columns:1fr 1fr 260px;align-items:center;padding:0 18px;border-top:1px solid #eee5df}}.bulk label{{font-size:22px;display:flex;align-items:center;gap:12px}}.bulk label img{{width:42px;height:42px}}.bulk span{{text-align:center;color:#666;font-size:19px}}.bulk button{{height:60px;border:0;border-radius:31px;background:linear-gradient(90deg,#ff514a,#f52e2f);color:#fff;font-size:25px;font-weight:850}}
    .toast{{position:fixed;left:50%;bottom:34px;transform:translateX(-50%) translateY(120%);opacity:0;pointer-events:none;background:rgba(45,18,13,.88);color:#fff;padding:12px 20px;border-radius:28px;font-size:16px;transition:.24s}}.toast.show{{opacity:1;transform:translateX(-50%) translateY(0)}}
    @media(max-width:560px){{.phone{{padding:22px 16px 0}}.top{{height:48px;margin-bottom:18px}}.title{{font-size:25px}}.back{{width:42px;height:42px}}.team-pill{{height:42px;font-size:16px;padding:0 7px 0 12px}}.team-pill .avatar{{width:40px;height:40px}}.summary{{height:auto;grid-template-columns:1fr 1fr;gap:0}}.summary-art{{grid-column:1/3;height:110px}}.summary-art img{{width:124px;height:100px}}.stat{{height:78px}}.stat span{{font-size:16px}}.stat b{{font-size:31px}}.tip{{grid-column:1/3;margin:6px 0 14px;font-size:14px}}.tab{{font-size:17px}}.panel{{padding:14px 10px 0}}.toolbar{{font-size:16px;padding:0 4px}}.review-card{{padding:14px 12px;margin-bottom:14px}}.member-line{{grid-template-columns:32px 54px 1fr 74px;gap:8px}}.select,.select img{{width:32px;height:32px}}.avatar{{width:54px;height:54px}}.member-line h3{{font-size:19px}}.member-line h3 span{{font-size:13px}}.member-line p{{font-size:13px}}.member-line em{{font-size:16px;padding:6px 9px}}.product-line{{grid-template-columns:100px 1fr;gap:12px}}.product{{width:100px;height:100px}}.product-info h4{{font-size:19px;margin-top:0}}.product-info h4 span{{font-size:12px}}.desc{{font-size:15px;margin-bottom:8px}}.reason,.used,.checkline{{font-size:13px}}.checkline{{height:auto;min-height:38px;flex-wrap:wrap}}.warning{{height:auto;min-height:42px;font-size:14px;padding:8px}}.actions{{gap:8px}}.actions button{{height:42px;font-size:16px}}.actions img{{width:22px;height:22px}}.bulk{{grid-template-columns:1fr 1fr 140px;height:70px;padding:0 10px;margin:0 -10px}}.bulk label{{font-size:16px}}.bulk label img{{width:32px;height:32px}}.bulk span{{font-size:14px}}.bulk button{{height:48px;font-size:18px}}}}
  </style>
</head>
<body>
  <main class="phone">
    <header class="top">
      <button class="back" data-link="captain-dashboard.html" aria-label="返回"><img src="review-recommendations-assets/icons/back.svg" alt=""></button>
      <div class="title">审核推荐</div>
      <button class="team-pill" data-link="switch-team.html">小凤小队 <img class="down" src="review-recommendations-assets/icons/down.svg" alt=""><img class="avatar" src="review-recommendations-assets/images/team-avatar.png" alt=""></button>
    </header>
    <section class="summary">
      <div class="summary-art"><img src="review-recommendations-assets/images/summary-clipboard.png" alt=""></div>
      <div class="stat hot"><span>待审核</span><b>12<small>个</small></b></div>
      <div class="stat"><span>今日新增</span><b>5<small>个</small></b></div>
      <div class="stat"><span>已通过</span><b>28<small>个</small></b></div>
      <div class="stat"><span>已拒绝</span><b>3<small>个</small></b></div>
      <div class="tip"><img src="review-recommendations-assets/icons/shield.svg" alt="">队长确认后可进入产品库，供小队成员参与活动</div>
    </section>
    <nav class="tabs">
      <button class="tab active" data-tab="pending">待审核（12）</button>
      <button class="tab" data-tab="passed">已通过（28）</button>
      <button class="tab" data-tab="rejected">已拒绝（3）</button>
    </nav>
    <section class="panel">
      <div class="toolbar"><button data-action="sort">按提交时间 <img src="review-recommendations-assets/icons/sort.svg" alt=""></button><button data-action="filter"><img src="review-recommendations-assets/icons/filter.svg" alt="">筛选</button></div>
      {''.join(card_html(item) for item in items)}
      <div class="bulk"><label><img src="review-recommendations-assets/icons/circle.svg" alt="">全选</label><span>已选 0 项</span><button data-action="bulk">批量通过</button></div>
    </section>
  </main>
  <div class="toast" id="toast"></div>
  <script>
    const toast = document.getElementById('toast');
    function showToast(text){{ toast.textContent=text; toast.classList.add('show'); clearTimeout(window.__t); window.__t=setTimeout(()=>toast.classList.remove('show'),1400); }}
    document.addEventListener('click', event => {{
      const link = event.target.closest('[data-link]');
      if(link){{ location.href = link.dataset.link; return; }}
      const tab = event.target.closest('.tab');
      if(tab){{ document.querySelectorAll('.tab').forEach(t=>t.classList.remove('active')); tab.classList.add('active'); showToast(tab.textContent.trim()); return; }}
      const action = event.target.closest('[data-action]');
      if(!action) return;
      const map = {{sort:'已按提交时间排序',filter:'筛选条件已打开',pass:'已通过并入库',reject:'已拒绝该推荐',detail:'查看推荐详情',bulk:'请选择推荐后批量通过'}};
      showToast(map[action.dataset.action] || '已处理');
    }});
  </script>
</body>
</html>
"""

(ROOT / "review-recommendations.html").write_text(html, encoding="utf-8")
print(ROOT / "review-recommendations.html")
