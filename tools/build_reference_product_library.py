from pathlib import Path
import shutil

import clr

clr.AddReference("System.Drawing")
from System.Drawing import Bitmap, Rectangle  # noqa: E402
from System.Drawing.Imaging import ImageFormat  # noqa: E402


BASE = Path(__file__).resolve().parents[1]
REF = BASE / "outputs/kanzhong-complete-original-design-pngs/24-product-library.png"
ROOT = BASE / "outputs/kanzhong-standard-mobile-suite"
ASSETS = ROOT / "product-library-assets"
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

shutil.copy2(REF, ASSETS / "reference-24-product-library.png")

for name, box in {
    "team-avatar.png": (774, 31, 60, 60),
    "product-shampoo.png": (47, 492, 171, 156),
    "product-kettle.png": (47, 682, 171, 156),
    "product-cream.png": (47, 873, 171, 156),
    "product-handcream.png": (47, 1063, 171, 156),
    "product-bags.png": (47, 1253, 171, 156),
    "product-eye.png": (47, 1433, 171, 156),
    "product-neck.png": (47, 1606, 171, 120),
}.items():
    crop_png(REF, IMG_DIR / name, box)

icons = {
    "back.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44" fill="none" stroke="#2b100d" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"><path d="M27 9 14 22l13 13"/></svg>',
    "down.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" fill="none" stroke="#f24d46" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="m9 12 7 7 7-7"/></svg>',
    "search.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44" fill="none" stroke="#9b9b9b" stroke-width="3" stroke-linecap="round"><circle cx="19" cy="19" r="12"/><path d="m29 29 8 8"/></svg>',
    "filter.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44" fill="none" stroke="#8d3d22" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="M8 11h28L25 24v9l-6 3V24L8 11Z"/></svg>',
    "plus.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44"><circle cx="22" cy="22" r="14" fill="#fff"/><path d="M22 14v16M14 22h16" stroke="#ff3b37" stroke-width="4" stroke-linecap="round"/></svg>',
    "rule.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40" fill="none" stroke="#bf692c" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M20 5 33 11v11c0 9-6 15-13 18C13 37 7 31 7 22V11l13-6Z"/><path d="m14 21 4 4 8-11"/></svg>',
    "heart.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 36 36" fill="none" stroke="#777" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M18 30S6 23 6 14c0-7 8-9 12-3 4-6 12-4 12 3 0 9-12 16-12 16Z"/></svg>',
    "chat.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 36 36" fill="none" stroke="#777" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M7 9h22v16H16l-6 5v-5H7z"/><path d="M13 17h.1M18 17h.1M23 17h.1"/></svg>',
    "person.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 36 36" fill="none" stroke="#9d582e" stroke-width="2.4" stroke-linecap="round"><circle cx="18" cy="12" r="5"/><path d="M8 30c1.8-8 6-12 10-12s8.2 4 10 12"/></svg>',
    "stat-lib.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 70 70"><defs><linearGradient id="g" x1="0" x2="1"><stop stop-color="#ff645c"/><stop offset="1" stop-color="#ef2f30"/></linearGradient></defs><rect x="13" y="12" width="44" height="46" rx="12" fill="url(#g)"/><path d="M24 25h22M24 35h22M24 45h14" stroke="#fff" stroke-width="5" stroke-linecap="round"/></svg>',
    "stat-star.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 70 70"><defs><linearGradient id="g" x1="0" x2="1"><stop stop-color="#ffc14e"/><stop offset="1" stop-color="#f39b2a"/></linearGradient></defs><rect x="13" y="12" width="44" height="46" rx="12" fill="url(#g)"/><path d="m35 20 4.5 9 10 1.4-7.2 7 1.7 10-9-4.8-9 4.8 1.7-10-7.2-7 10-1.4L35 20Z" fill="#fff"/></svg>',
    "stat-person.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 70 70"><defs><linearGradient id="g" x1="0" x2="1"><stop stop-color="#91d36c"/><stop offset="1" stop-color="#5daf4e"/></linearGradient></defs><rect x="13" y="12" width="44" height="46" rx="12" fill="url(#g)"/><circle cx="35" cy="29" r="8" fill="#fff"/><path d="M22 50c3-9 23-9 26 0" fill="#fff"/></svg>',
    "stat-lock.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 70 70"><defs><linearGradient id="g" x1="0" x2="1"><stop stop-color="#a483ff"/><stop offset="1" stop-color="#7358dd"/></linearGradient></defs><rect x="13" y="12" width="44" height="46" rx="12" fill="url(#g)"/><path d="M26 33v-6c0-6 4-10 9-10s9 4 9 10v6" fill="none" stroke="#fff" stroke-width="4"/><rect x="24" y="31" width="22" height="17" rx="4" fill="#fff"/></svg>',
}
for name, text in icons.items():
    (ICON_DIR / name).write_text(text, encoding="utf-8")


products = [
    ("product-shampoo.png", "氨基酸柔顺洗发水套装", "队长录入", "2024.05.18", "想买 128 人", "反馈 42 条", "已入库", "set"),
    ("product-kettle.png", "养生壶 1.5L", "成员推荐 · 小美", "2024.05.17", "想买 96 人", "反馈 28 条", "本月活动", ""),
    ("product-cream.png", "保湿修护面霜", "成员推荐 · 阳光", "2024.05.16", "想买 82 人", "反馈 31 条", "本月活动", ""),
    ("product-handcream.png", "护手霜礼盒（4支装）", "队长录入", "2024.05.15", "想买 64 人", "反馈 18 条", "待确认", "set"),
    ("product-bags.png", "收纳袋套装（3件套）", "成员推荐 · 婷婷", "2024.05.14", "想买 45 人", "反馈 12 条", "已被其他小队录入", "disabled"),
    ("product-eye.png", "眼部按摩仪", "成员推荐 · 果果", "2024.05.13", "想买 38 人", "反馈 9 条", "待确认", "set"),
    ("product-neck.png", "颈椎按摩仪", "成员推荐 · 玲玲", "2024.05.12", "想买 32 人", "反馈 7 条", "待确认", "set"),
]


def product_rows():
    rows = []
    for img, title, source, date, want, fb, status, mode in products:
        cls = "status green" if status == "已入库" else "status orange" if status == "本月活动" else "status blue" if status == "待确认" else "status purple"
        set_btn = '<button class="outline red" data-action="set">设为活动</button>' if mode == "set" else ""
        remove_btn = '<button class="outline danger" data-action="remove">移除</button>' if mode != "disabled" else '<button class="outline disabled">移除</button>'
        rows.append(f"""
      <article class="product-card">
        <img class="thumb" src="product-library-assets/images/{img}" alt="">
        <div class="product-info">
          <h3>{title}</h3>
          <div class="meta"><span><img src="product-library-assets/icons/person.svg" alt="">{source}</span><span>{date}</span></div>
          <div class="meta bottom"><span><img src="product-library-assets/icons/heart.svg" alt="">{want}</span><span><img src="product-library-assets/icons/chat.svg" alt="">{fb}</span></div>
        </div>
        <div class="actions">
          <span class="{cls}">{status}</span>
          <div>{set_btn}<button class="outline" data-link="product.html">查看</button>{remove_btn}</div>
        </div>
      </article>""")
    return "\n".join(rows)


html = f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
  <title>产品库 - 看中小队</title>
  <style>
    *{{box-sizing:border-box;min-width:0}}html,body{{margin:0;overflow-x:hidden;background:#fff8f3;color:#2c130f;font-family:-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',Arial,sans-serif}}button,input{{font:inherit}}button{{cursor:pointer}}
    .phone{{width:100%;max-width:853px;margin:0 auto;min-height:100vh;padding:38px 30px 14px;background:linear-gradient(180deg,#fffaf7 0,#fff 72%,#fff7ef 100%)}}
    .top{{height:58px;position:relative;display:flex;align-items:center;justify-content:center;margin-bottom:14px}}.back{{position:absolute;left:0;width:52px;height:52px;border:0;background:transparent;padding:4px}}.back img{{width:100%;height:100%}}.title{{font-size:34px;font-weight:950}}.team-pill{{position:absolute;right:0;height:56px;border:1px solid #f5bda9;border-radius:30px;background:#fff8f4;color:#a83822;font-size:25px;font-weight:700;display:flex;align-items:center;gap:6px;padding:0 10px 0 22px}}.team-pill .avatar{{width:55px;height:55px;border-radius:50%;object-fit:cover;border:2px solid #f1b690}}.team-pill img.icon{{width:26px}}
    .stats{{height:194px;margin-top:29px;border:1px solid #efd7c8;border-radius:19px;background:rgba(255,255,255,.95);display:grid;grid-template-columns:repeat(4,1fr);align-items:center;box-shadow:0 10px 24px rgba(93,43,18,.04)}}.stat{{height:118px;display:flex;flex-direction:column;align-items:center;justify-content:flex-start;border-right:1px solid #eaded7}}.stat:last-child{{border-right:0}}.stat img{{width:54px;height:54px;margin-bottom:12px}}.stat label{{font-size:24px}}.stat b{{margin-top:8px;font-size:34px}}.stat b.red{{color:#ff3d39}}.stat b small{{font-size:21px;font-weight:500;color:#2c130f}}
    .search{{height:64px;margin:22px 0;border:1px solid #ddd7d3;border-radius:28px;background:#fff;display:flex;align-items:center;padding:0 22px;gap:12px}}.search img{{width:32px;height:32px}}.search input{{border:0;outline:0;font-size:24px;flex:1;color:#2c130f}}.search input::placeholder{{color:#aaa}}
    .tabs{{display:flex;align-items:center;gap:21px;margin-bottom:20px}}.tab{{height:48px;min-width:125px;border:0;border-radius:25px;background:#f6f0ec;color:#2c130f;font-size:21px;padding:0 27px}}.tab.active{{background:linear-gradient(90deg,#ff5954,#f62a2a);color:#fff}}.filter{{margin-left:auto;height:48px;border:1px solid #ead2c1;border-radius:25px;background:#fffdfb;color:#74402b;font-size:21px;display:flex;align-items:center;gap:8px;padding:0 23px}}.filter img{{width:24px}}
    .product-list{{display:flex;flex-direction:column;gap:10px}}.product-card{{min-height:177px;border:1px solid #eee4dd;border-radius:17px;background:#fff;box-shadow:0 8px 20px rgba(81,42,18,.04);display:grid;grid-template-columns:171px 1fr 274px;gap:26px;align-items:center;padding:14px 18px 14px 17px}}.thumb{{width:171px;height:156px;border-radius:10px;object-fit:cover}}.product-info h3{{font-size:27px;line-height:1.25;margin:0 0 24px;font-weight:850;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}.meta{{display:flex;align-items:center;gap:20px;color:#777;font-size:18px;margin-bottom:22px}}.meta span{{display:flex;align-items:center;gap:5px;white-space:nowrap}}.meta img{{width:21px;height:21px}}.meta span:first-child{{color:#9d542c}}.meta.bottom{{margin-bottom:0;color:#565656}}
    .actions{{height:100%;display:flex;flex-direction:column;align-items:flex-end;justify-content:center;gap:28px}}.status{{min-width:96px;height:38px;border-radius:12px;display:inline-flex;align-items:center;justify-content:center;font-size:21px;padding:0 14px;white-space:nowrap}}.green{{background:#e6f7e7;color:#24922f}}.orange{{background:#fff1df;color:#ef8419}}.blue{{background:#eaf1ff;color:#3178ee}}.purple{{background:#efe4ff;color:#8152df}}.actions>div{{display:flex;gap:9px;align-items:center;flex-wrap:nowrap}}.outline{{height:48px;min-width:66px;border:1px solid #dcd5d1;border-radius:14px;background:#fff;color:#2c130f;font-size:21px;padding:0 14px;white-space:nowrap;word-break:keep-all;display:inline-flex;align-items:center;justify-content:center;line-height:1;flex:0 0 auto}}.outline.red{{min-width:104px}}.outline.red,.outline.danger{{border-color:#ffb3ad;color:#fb3d38}}.outline.disabled{{border-color:#eee;background:#f4f2f1;color:#b8b3b0}}
    .rule{{height:49px;margin:15px 0 9px;border-radius:19px;background:#fff4e8;color:#9b4b22;display:flex;align-items:center;padding:0 22px;gap:12px;font-size:21px}}.rule img{{width:31px;height:31px}}.rule b{{font-weight:500;flex:1}}.rule a{{color:#874116;text-decoration:none;white-space:nowrap}}
    .add{{position:sticky;bottom:12px;width:100%;height:57px;border:0;border-radius:30px;background:linear-gradient(90deg,#ff4f49,#f52627);color:#fff;font-size:28px;font-weight:850;display:flex;align-items:center;justify-content:center;gap:10px;box-shadow:0 12px 24px rgba(242,48,43,.2)}}.add img{{width:30px;height:30px}}.toast{{position:fixed;left:50%;bottom:34px;transform:translateX(-50%) translateY(120%);opacity:0;pointer-events:none;background:rgba(45,18,13,.88);color:#fff;padding:12px 20px;border-radius:28px;font-size:16px;transition:.24s}}.toast.show{{opacity:1;transform:translateX(-50%) translateY(0)}}
    @media(max-width:560px){{.phone{{padding:22px 16px 14px}}.top{{height:48px}}.title{{font-size:27px}}.back{{width:42px;height:42px}}.team-pill{{height:42px;font-size:16px;padding:0 7px 0 12px}}.team-pill .avatar{{width:40px;height:40px}}.stats{{height:auto;grid-template-columns:repeat(2,1fr);padding:14px 0}}.stat{{height:104px}}.stat:nth-child(2){{border-right:0}}.stat img{{width:45px;height:45px}}.stat label{{font-size:19px}}.stat b{{font-size:28px}}.search{{height:54px}}.search input{{font-size:20px}}.tabs{{gap:10px;overflow-x:auto;padding-bottom:4px}}.tab{{min-width:88px;height:42px;font-size:18px;padding:0 16px}}.filter{{min-width:88px;height:42px;font-size:18px;padding:0 14px}}.product-card{{grid-template-columns:112px 1fr;gap:14px;padding:12px;align-items:start}}.thumb{{width:112px;height:112px}}.product-info h3{{font-size:21px;margin-bottom:10px}}.meta{{font-size:14px;gap:10px;margin-bottom:8px;flex-wrap:wrap}}.meta img{{width:18px;height:18px}}.actions{{grid-column:1/3;flex-direction:row;align-items:center;justify-content:space-between;gap:8px}}.actions>div{{gap:8px}}.status{{height:32px;font-size:16px;min-width:80px}}.outline{{height:38px;min-width:56px;font-size:16px;padding:0 10px}}.rule{{font-size:16px;height:auto;min-height:46px;padding:8px 12px}}.add{{height:52px;font-size:22px}}}}
  </style>
</head>
<body>
  <main class="phone">
    <header class="top">
      <button class="back" data-link="captain-dashboard.html" aria-label="返回"><img src="product-library-assets/icons/back.svg" alt=""></button>
      <div class="title">产品库</div>
      <button class="team-pill" data-link="switch-team.html">小凤小队 <img class="icon" src="product-library-assets/icons/down.svg" alt=""><img class="avatar" src="product-library-assets/images/team-avatar.png" alt=""></button>
    </header>
    <section class="stats">
      <div class="stat"><img src="product-library-assets/icons/stat-lib.svg" alt=""><label>产品库</label><b class="red">36 <small>个</small></b></div>
      <div class="stat"><img src="product-library-assets/icons/stat-star.svg" alt=""><label>本月活动</label><b>8<small>/10</small></b></div>
      <div class="stat"><img src="product-library-assets/icons/stat-person.svg" alt=""><label>成员推荐</label><b>12 <small>个</small></b></div>
      <div class="stat"><img src="product-library-assets/icons/stat-lock.svg" alt=""><label>已被占用</label><b>3 <small>个</small></b></div>
    </section>
    <label class="search"><img src="product-library-assets/icons/search.svg" alt=""><input placeholder="搜索产品名称"></label>
    <div class="tabs">
      <button class="tab active" data-filter="all">全部</button><button class="tab" data-filter="month">本月活动</button><button class="tab" data-filter="pending">待确认</button><button class="tab" data-filter="used">已被占用</button>
      <button class="filter" data-action="filter"><img src="product-library-assets/icons/filter.svg" alt="">筛选</button>
    </div>
    <section class="product-list">
      {product_rows()}
    </section>
    <div class="rule"><img src="product-library-assets/icons/rule.svg" alt=""><b>同一产品只能由一个小队录入，不能重复参与。</b><a href="rules.html">查看规则说明 〉</a></div>
    <button class="add" data-link="recommend-product.html"><img src="product-library-assets/icons/plus.svg" alt="">新增产品</button>
  </main>
  <div id="toast" class="toast">已操作</div>
  <script>
    const toast=document.getElementById('toast');
    function showToast(text){{toast.textContent=text;toast.classList.add('show');clearTimeout(window.__t);window.__t=setTimeout(()=>toast.classList.remove('show'),1500)}}
    document.addEventListener('click',event=>{{
      const link=event.target.closest('[data-link]'); if(link){{location.href=link.dataset.link; return;}}
      const tab=event.target.closest('.tab'); if(tab){{document.querySelectorAll('.tab').forEach(t=>t.classList.remove('active'));tab.classList.add('active');showToast('已切换筛选');return;}}
      const action=event.target.closest('[data-action]'); if(!action)return;
      const map={{set:'已设为本月活动',remove:'已移除产品',filter:'打开筛选条件'}};
      showToast(map[action.dataset.action]||'已点击');
    }});
  </script>
</body>
</html>
"""

(ROOT / "product-library.html").write_text(html, encoding="utf-8")
