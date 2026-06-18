from pathlib import Path
import shutil

import clr

clr.AddReference("System.Drawing")
from System.Drawing import Bitmap, Rectangle  # noqa: E402
from System.Drawing.Imaging import ImageFormat  # noqa: E402


BASE = Path(__file__).resolve().parents[1]
REF = BASE / "outputs/kanzhong-complete-original-design-pngs/25-select-monthly-products.png"
ROOT = BASE / "outputs/kanzhong-standard-mobile-suite"
ASSETS = ROOT / "select-monthly-products-assets"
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

shutil.copy2(REF, ASSETS / "reference-25-select-monthly-products.png")

for name, box in {
    "team-avatar.png": (771, 25, 65, 65),
    "trophy.png": (462, 150, 125, 137),
    "product-shampoo.png": (112, 506, 171, 166),
    "product-kettle.png": (112, 719, 171, 166),
    "product-cream.png": (112, 926, 171, 166),
    "product-handcream.png": (112, 1133, 171, 166),
    "product-bags.png": (112, 1341, 171, 166),
    "product-massage.png": (112, 1519, 171, 113),
}.items():
    crop_png(REF, IMG_DIR / name, box)

icons = {
    "back.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44" fill="none" stroke="#2b100d" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"><path d="M27 9 14 22l13 13"/></svg>',
    "down.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" fill="none" stroke="#f24d46" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="m9 12 7 7 7-7"/></svg>',
    "arrow.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 34 34" fill="none" stroke="#5a514d" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="m13 8 9 9-9 9"/></svg>',
    "search.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44" fill="none" stroke="#8d8d8d" stroke-width="3" stroke-linecap="round"><circle cx="19" cy="19" r="12"/><path d="m29 29 8 8"/></svg>',
    "people.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 38 38" fill="none" stroke="#6b6866" stroke-width="2.4" stroke-linecap="round"><circle cx="15" cy="13" r="5"/><path d="M5 31c2-8 6-12 12-12s10 4 12 12"/><circle cx="27" cy="15" r="3.5"/><path d="M27 21c4 1 6 4 7 10"/></svg>',
    "feedback.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 38 38" fill="none" stroke="#6b6866" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M8 8h22v16H18l-7 6v-6H8z"/><path d="m18 18 8-8M20 10h6v6"/></svg>',
    "clock.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 38 38" fill="none" stroke="#8a8581" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="19" cy="19" r="13"/><path d="M19 11v9l6 4"/></svg>',
    "check.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 54 54"><defs><linearGradient id="g" x1="0" x2="1"><stop stop-color="#ff5d57"/><stop offset="1" stop-color="#f52d2d"/></linearGradient></defs><rect x="8" y="8" width="38" height="38" rx="10" fill="url(#g)"/><path d="m18 27 6 6 13-16" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "empty-check.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 54 54"><rect x="8" y="8" width="38" height="38" rx="10" fill="#fff" stroke="#c9c9c9" stroke-width="2.5"/></svg>',
    "shield.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42" fill="none" stroke="#ce742d" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="M21 5 34 11v11c0 9-6 15-13 18C14 37 8 31 8 22V11l13-6Z"/><path d="m15 21 4 4 8-11"/></svg>',
}
for name, text in icons.items():
    (ICON_DIR / name).write_text(text, encoding="utf-8")


products = [
    ("product-shampoo.png", "氨基酸柔顺洗发水套装", "产品库（老产品）", "想买 128 人", "反馈 42 条", "2024.05", True),
    ("product-kettle.png", "养生壶 1.5L", "产品库（老产品）", "想买 96 人", "反馈 31 条", "2024.04", True),
    ("product-cream.png", "保湿修护面霜", "产品库（老产品）", "想买 82 人", "反馈 28 条", "2024.05", True),
    ("product-handcream.png", "护手霜礼盒（4支装）", "产品库（老产品）", "想买 64 人", "反馈 21 条", "2024.03", True),
    ("product-bags.png", "收纳袋套装（3件套）", "新推荐产品", "想买 45 人", "反馈 18 条", "2024.05", True),
    ("product-massage.png", "筋膜枪迷你版", "新推荐产品", "想买 38 人", "反馈 12 条", "2024.05", False),
]


def rows_html():
    html = []
    for img, name, source, want, feedback, active, selected in products:
        check = "check.svg" if selected else "empty-check.svg"
        tag = '<span class="tag">本月活动</span><img class="row-arrow" src="select-monthly-products-assets/icons/arrow.svg" alt="">' if selected else '<button class="select-btn" data-action="select">选择</button>'
        html.append(f"""
      <article class="product-row {'selected' if selected else ''}">
        <button class="check" data-action="select"><img src="select-monthly-products-assets/icons/{check}" alt=""></button>
        <img class="thumb" src="select-monthly-products-assets/images/{img}" alt="">
        <div class="info">
          <h3>{name}</h3>
          <p>来源：{source}</p>
          <div class="metrics"><span><img src="select-monthly-products-assets/icons/people.svg" alt="">{want}</span><span><img src="select-monthly-products-assets/icons/feedback.svg" alt="">{feedback}</span></div>
          <div class="live"><img src="select-monthly-products-assets/icons/clock.svg" alt="">最近活跃：{active}</div>
        </div>
        <div class="side">{tag}<button class="data-btn" data-action="data">查看数据</button></div>
      </article>""")
    return "\n".join(html)


html = f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
  <title>选择本月活动产品 - 看中小队</title>
  <style>
    *{{box-sizing:border-box;min-width:0}}html,body{{margin:0;overflow-x:hidden;background:#fff8f3;color:#2d130f;font-family:-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',Arial,sans-serif}}button,input{{font:inherit}}button{{cursor:pointer}}
    .phone{{width:100%;max-width:853px;margin:0 auto;min-height:100vh;padding:38px 30px 16px;background:linear-gradient(180deg,#fffaf7 0,#fff 74%,#fff7ef 100%)}}
    .top{{height:58px;display:flex;align-items:center;justify-content:center;position:relative;margin-bottom:28px}}.back{{position:absolute;left:0;width:52px;height:52px;border:0;background:transparent;padding:4px}}.back img{{width:100%;height:100%}}.title{{font-size:34px;font-weight:950}}.team-pill{{position:absolute;right:0;height:56px;border:1px solid #f4bca8;border-radius:30px;background:#fff8f4;color:#df3b25;font-size:25px;font-weight:700;display:flex;align-items:center;gap:5px;padding:0 9px 0 22px}}.team-pill .avatar{{width:58px;height:58px;border-radius:50%;object-fit:cover;border:2px solid #f1b690}}.team-pill img.icon{{width:26px}}
    .summary{{height:209px;border:1px solid #f0d5c4;border-radius:20px;background:linear-gradient(90deg,#fff5ec,#fffdf9);display:grid;grid-template-columns:210px 1px 1fr 250px;align-items:center;margin-bottom:21px;overflow:hidden}}.picked{{height:150px;text-align:center;display:flex;flex-direction:column;align-items:center;justify-content:center}}.picked label,.fund label{{font-size:20px;color:#5f3b30}}.picked b{{font-size:56px;color:#ff3c36;line-height:1}}.picked b span{{font-size:34px;color:#2d130f}}.bar{{width:137px;height:13px;border-radius:8px;background:#d7d8d8;margin:10px 0;overflow:hidden}}.bar i{{display:block;width:80%;height:100%;background:linear-gradient(90deg,#ff5751,#f73635);border-radius:8px}}.picked p{{margin:0;font-size:20px;color:#8a3a23}}.picked p b{{font-size:20px}}.line{{height:126px;background:#eadbd1}}.fund{{display:flex;align-items:center;justify-content:center;gap:18px;overflow:hidden}}.fund b{{font-size:54px;color:#ff3c36}}.fund img{{width:178px;height:132px;object-fit:contain}}.rulebox{{text-align:center;font-size:21px;line-height:1.55;color:#57372e}}.rulebox button{{height:45px;margin-top:14px;padding:0 24px;border:1px solid #c78859;border-radius:24px;background:#fffaf6;color:#814019;font-size:19px}}
    .search{{height:69px;border:1px solid #ddd8d5;border-radius:34px;background:#fff;display:flex;align-items:center;gap:13px;padding:0 23px;margin-bottom:28px}}.search img{{width:34px;height:34px}}.search input{{border:0;outline:0;flex:1;font-size:24px}}.search input::placeholder{{color:#999}}
    .tabs{{height:50px;display:flex;align-items:center;margin-bottom:16px;gap:45px}}.tab{{height:50px;border:0;background:transparent;font-size:24px;color:#2d130f;position:relative}}.tab.active{{color:#ff3834}}.tab.active::after{{content:"";position:absolute;left:0;bottom:-7px;width:46px;height:4px;border-radius:4px;background:#ff3834}}.sort{{margin-left:auto;border:0;background:transparent;color:#333;font-size:21px;display:flex;align-items:center;gap:4px}}.sort img{{width:24px}}
    .list{{display:flex;flex-direction:column;gap:12px;margin-bottom:10px}}.product-row{{position:relative;min-height:199px;border:1px solid #f0e3dc;border-radius:17px;background:#fff;display:grid;grid-template-columns:56px 171px 1fr 132px;gap:25px;align-items:center;padding:15px 18px 15px 17px;box-shadow:0 8px 20px rgba(77,38,18,.035)}}.check{{border:0;background:transparent;padding:0;width:43px;height:43px}}.check img{{width:43px;height:43px}}.thumb{{width:171px;height:166px;object-fit:cover;border-radius:10px}}.info h3{{margin:0 0 14px;font-size:25px;font-weight:850;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}.info p{{margin:0 0 15px;font-size:19px;color:#2d130f}}.metrics{{display:flex;gap:28px;margin-bottom:14px;color:#333;font-size:19px}}.metrics span,.live{{display:flex;align-items:center;gap:6px;white-space:nowrap}}.metrics img,.live img{{width:24px;height:24px}}.live{{color:#777;font-size:19px}}.side{{height:100%;display:flex;flex-direction:column;align-items:flex-end;justify-content:center;gap:35px}}.tag{{height:36px;min-width:95px;border-radius:10px;background:#ffe9e7;color:#ff322e;display:flex;align-items:center;justify-content:center;font-size:20px;white-space:nowrap}}.row-arrow{{position:absolute;right:22px;top:76px;width:24px;height:24px}}.data-btn,.select-btn{{height:45px;min-width:113px;border:1px solid #d1ccc8;border-radius:12px;background:#fff;color:#2b211e;font-size:19px;white-space:nowrap}}.select-btn{{border-color:#ff332f;color:#ff332f;background:#fff}}
    .notice{{height:50px;border:1px solid #f1d8c3;border-radius:18px;background:#fff4e8;display:flex;align-items:center;gap:12px;padding:0 23px;color:#91491f;font-size:20px}}.notice img{{width:31px;height:31px}}.notice span{{flex:1}}.notice a{{color:#7b3a17;text-decoration:none;white-space:nowrap}}.bottom{{position:sticky;bottom:10px;height:96px;margin-top:8px;border:1px solid #f0e7df;border-radius:18px;background:rgba(255,255,255,.94);display:grid;grid-template-columns:270px 1px 1fr;align-items:center;padding:0 18px;box-shadow:0 -6px 20px rgba(56,25,12,.04)}}.bottom-info{{padding-left:16px}}.bottom-info b{{font-size:22px}}.bottom-info strong{{font-size:31px;color:#ff3a35}}.bottom-info p{{margin:4px 0 0;color:#777;font-size:19px}}.bottom .split{{height:54px;background:#eee2da}}.confirm{{justify-self:end;width:396px;height:70px;border:0;border-radius:36px;background:linear-gradient(90deg,#ff504a,#f52b2c);color:#fff;font-size:31px;font-weight:900}}.toast{{position:fixed;left:50%;bottom:34px;transform:translateX(-50%) translateY(120%);opacity:0;pointer-events:none;background:rgba(45,18,13,.88);color:#fff;padding:12px 20px;border-radius:28px;font-size:16px;transition:.24s}}.toast.show{{opacity:1;transform:translateX(-50%) translateY(0)}}
    @media(max-width:560px){{.phone{{padding:22px 16px 14px}}.top{{height:48px;margin-bottom:18px}}.title{{font-size:25px}}.back{{width:42px;height:42px}}.team-pill{{height:42px;font-size:16px;padding:0 7px 0 12px}}.team-pill .avatar{{width:40px;height:40px}}.summary{{height:auto;grid-template-columns:1fr;gap:0;padding:14px}}.line{{display:none}}.picked{{height:auto;padding:10px}}.fund{{gap:8px}}.fund img{{width:120px;height:86px}}.fund b{{font-size:38px}}.rulebox{{font-size:17px;padding-bottom:8px}}.search{{height:56px;margin-bottom:18px}}.tabs{{gap:18px;overflow-x:auto}}.tab{{font-size:18px;white-space:nowrap}}.sort{{font-size:17px;white-space:nowrap}}.product-row{{grid-template-columns:38px 92px 1fr;gap:10px;min-height:150px;padding:12px}}.check,.check img{{width:34px;height:34px}}.thumb{{width:92px;height:92px}}.info h3{{font-size:19px;margin-bottom:8px}}.info p,.metrics,.live{{font-size:14px}}.metrics{{gap:8px;flex-wrap:wrap;margin-bottom:6px}}.metrics img,.live img{{width:18px;height:18px}}.side{{grid-column:1/4;flex-direction:row;justify-content:space-between;align-items:center;gap:8px}}.row-arrow{{display:none}}.tag{{height:30px;font-size:16px;min-width:78px}}.data-btn,.select-btn{{height:36px;min-width:84px;font-size:16px}}.notice{{height:auto;min-height:46px;font-size:15px;padding:8px 12px}}.bottom{{grid-template-columns:1fr;gap:8px;height:auto;padding:12px;position:sticky}}.bottom .split{{display:none}}.confirm{{width:100%;height:56px;font-size:23px}}.bottom-info{{padding:0}}}}
  </style>
</head>
<body>
  <main class="phone">
    <header class="top">
      <button class="back" data-link="captain-dashboard.html" aria-label="返回"><img src="select-monthly-products-assets/icons/back.svg" alt=""></button>
      <div class="title">选择本月活动产品</div>
      <button class="team-pill" data-link="switch-team.html">小凤小队 <img class="icon" src="select-monthly-products-assets/icons/down.svg" alt=""><img class="avatar" src="select-monthly-products-assets/images/team-avatar.png" alt=""></button>
    </header>
    <section class="summary">
      <div class="picked"><label>已选择</label><b>8<span>/10</span></b><div class="bar"><i></i></div><p>还可选择 <b>2</b> 个</p></div>
      <i class="line"></i>
      <div class="fund"><div><label>本月总奖金</label><b>¥8,000</b></div><img src="select-monthly-products-assets/images/trophy.png" alt=""></div>
      <div class="rulebox">可从产品库选择<br>老产品或新推荐产品<br><button data-link="rules.html">查看规则 〉</button></div>
    </section>
    <label class="search"><img src="select-monthly-products-assets/icons/search.svg" alt=""><input placeholder="搜索产品名称或关键词"></label>
    <nav class="tabs"><button class="tab active">全部</button><button class="tab">产品库（老产品）</button><button class="tab">新推荐产品</button><button class="sort" data-action="sort">最近活跃 <img src="select-monthly-products-assets/icons/down.svg" alt=""></button></nav>
    <section class="list">
      {rows_html()}
    </section>
    <div class="notice"><img src="select-monthly-products-assets/icons/shield.svg" alt=""><span>同一产品不能重复归属其他小队，请确认后再加入本队活动。</span><a href="rules.html">了解详情 〉</a></div>
    <section class="bottom"><div class="bottom-info"><b>已选择 <strong>8</strong> 个产品</b><p>还可选择 <strong>2</strong> 个产品</p></div><i class="split"></i><button class="confirm" data-action="confirm">确认本月产品</button></section>
  </main>
  <div class="toast" id="toast">已操作</div>
  <script>
    const toast=document.getElementById('toast');
    function showToast(text){{toast.textContent=text;toast.classList.add('show');clearTimeout(window.__t);window.__t=setTimeout(()=>toast.classList.remove('show'),1500)}}
    document.addEventListener('click',event=>{{
      const link=event.target.closest('[data-link]'); if(link){{location.href=link.dataset.link;return;}}
      const tab=event.target.closest('.tab'); if(tab){{document.querySelectorAll('.tab').forEach(t=>t.classList.remove('active'));tab.classList.add('active');showToast('已切换产品范围');return;}}
      const rowAction=event.target.closest('[data-action="select"]'); if(rowAction){{const row=rowAction.closest('.product-row'); row.classList.toggle('selected'); const img=row.querySelector('.check img'); img.src=row.classList.contains('selected')?'select-monthly-products-assets/icons/check.svg':'select-monthly-products-assets/icons/empty-check.svg'; showToast(row.classList.contains('selected')?'已选择产品':'已取消选择'); return;}}
      const action=event.target.closest('[data-action]'); if(!action)return;
      const map={{data:'查看产品数据',sort:'已按最近活跃排序',confirm:'已确认本月产品'}};
      showToast(map[action.dataset.action]||'已点击');
    }});
  </script>
</body>
</html>
"""

(ROOT / "select-monthly-products.html").write_text(html, encoding="utf-8")

