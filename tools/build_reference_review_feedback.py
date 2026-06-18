from pathlib import Path
import shutil

import clr

clr.AddReference("System.Drawing")
from System.Drawing import Bitmap, Rectangle  # noqa: E402
from System.Drawing.Imaging import ImageFormat  # noqa: E402


BASE = Path(__file__).resolve().parents[1]
REF = BASE / "outputs/kanzhong-complete-original-design-pngs/27-review-feedback.png"
ROOT = BASE / "outputs/kanzhong-standard-mobile-suite"
ASSETS = ROOT / "review-feedback-assets"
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

shutil.copy2(REF, ASSETS / "reference-27-review-feedback.png")

for name, box in {
    "team-avatar.png": (777, 23, 58, 58),
    "summary-clipboard.png": (66, 115, 169, 116),
    "member-xiaomei.png": (65, 431, 70, 70),
    "member-yangguang.png": (65, 926, 70, 70),
    "member-huahua.png": (65, 1420, 70, 70),
    "product-shampoo.png": (61, 526, 130, 118),
    "product-kettle.png": (61, 1048, 130, 118),
    "product-cream.png": (61, 1542, 130, 101),
    "proof-shampoo.png": (560, 540, 228, 104),
    "proof-kettle.png": (560, 1057, 228, 104),
    "proof-cream.png": (560, 1541, 228, 104),
    "receipt-shampoo.png": (560, 690, 225, 84),
    "receipt-kettle.png": (560, 1200, 225, 72),
}.items():
    crop_png(REF, IMG_DIR / name, box)

icons = {
    "back.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44" fill="none" stroke="#2b100d" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"><path d="M27 9 14 22l13 13"/></svg>',
    "down.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" fill="none" stroke="#f24d46" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="m9 12 7 7 7-7"/></svg>',
    "filter.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44" fill="none" stroke="#6e625e" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="M8 11h28L25 24v9l-6 3V24L8 11Z"/></svg>',
    "sort.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" fill="none" stroke="#5f514c" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="m9 12 7 7 7-7"/></svg>',
    "shield.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42" fill="none" stroke="#b56c31" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M21 5 34 11v11c0 9-6 15-13 18C14 37 8 31 8 22V11l13-6Z"/><path d="m15 21 4 4 8-11"/></svg>',
    "pen.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 46 46" fill="none" stroke="#5bbb4e" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M30 8 38 16 17 37H9v-8L30 8Z"/><path d="M25 13l8 8"/></svg>',
    "badge.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 54 54"><defs><linearGradient id="g" x1="0" x2="1"><stop stop-color="#bfa2ff"/><stop offset="1" stop-color="#7f63e8"/></linearGradient></defs><path d="M27 4 43 11v14c0 12-8 20-16 24C19 45 11 37 11 25V11L27 4Z" fill="url(#g)"/><path d="m21 26 4 4 9-12" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "note.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44" fill="none" stroke="#403631" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 8h17l4 4v24H12z"/><path d="M29 8v6h6M18 20h10M18 27h12"/></svg>',
    "camera.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 54 54"><rect x="8" y="15" width="38" height="28" rx="8" fill="#ff4a42"/><path d="M18 15l4-6h10l4 6" fill="#ff4a42"/><circle cx="27" cy="29" r="8" fill="none" stroke="#fff" stroke-width="4"/></svg>',
    "ok-white.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44"><circle cx="22" cy="22" r="15" fill="#fff"/><path d="m15 22 5 5 10-12" fill="none" stroke="#ff4a42" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "chat-white.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44"><circle cx="22" cy="22" r="16" fill="#fff"/><path d="M14 16h16v12H20l-5 4v-4h-1z" fill="#ff9b2f"/><circle cx="19" cy="22" r="1.4" fill="#fff"/><circle cx="24" cy="22" r="1.4" fill="#fff"/></svg>',
    "x.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44" fill="none" stroke="#625854" stroke-width="3" stroke-linecap="round"><path d="M15 15l14 14M29 15 15 29"/></svg>',
    "upload-empty.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 150 54"><rect x="1" y="1" width="148" height="52" rx="8" fill="#fff8f4" stroke="#ffb9a7" stroke-width="2" stroke-dasharray="6 5"/><path d="M72 15h6l3 4h8v17H61V19h8l3-4Z" fill="#ff4942"/><circle cx="75" cy="27" r="5" fill="none" stroke="#fff" stroke-width="3"/><text x="75" y="46" text-anchor="middle" fill="#ff3e38" font-size="13" font-family="Arial">未上传</text></svg>',
}

for name, text in icons.items():
    (ICON_DIR / name).write_text(text, encoding="utf-8")


items = [
    {
        "avatar": "member-xiaomei.png",
        "name": "小美",
        "time": "今天 10:25",
        "product": "product-shampoo.png",
        "proof": "proof-shampoo.png",
        "receipt": "receipt-shampoo.png",
        "title": "氨基酸柔顺洗发水套装",
        "cat": "个护清洁",
        "want": "想买 128 人",
        "fb": "反馈 42 条",
        "used": "1个月",
        "like": "洗完很柔顺，头发不打结，香味清新好闻",
        "bad": "价格有点小贵，希望有活动更划算",
        "note": "无",
        "empty": False,
    },
    {
        "avatar": "member-yangguang.png",
        "name": "阳光小妹",
        "time": "今天 09:48",
        "product": "product-kettle.png",
        "proof": "proof-kettle.png",
        "receipt": "receipt-kettle.png",
        "title": "养生壶 1.5L",
        "cat": "家居日用",
        "want": "想买 96 人",
        "fb": "反馈 28 条",
        "used": "2周",
        "like": "玻璃材质干净卫生，功能齐全，煮茶很方便",
        "bad": "壶身有点重，倒水时需要注意",
        "note": "无",
        "empty": False,
    },
    {
        "avatar": "member-huahua.png",
        "name": "花花",
        "time": "昨天 21:15",
        "product": "product-cream.png",
        "proof": "proof-cream.png",
        "receipt": None,
        "title": "保湿修护面霜",
        "cat": "护肤美妆",
        "want": "想买 82 人",
        "fb": "反馈 31 条",
        "used": "3周",
        "like": "保湿效果很好，吸收快，不油腻",
        "bad": "暂时没有",
        "note": "皮肤：干敏肌",
        "empty": True,
    },
]


def card_html(item):
    receipt = (
        f'<img class="receipt" src="review-feedback-assets/images/{item["receipt"]}" alt="">'
        if item["receipt"]
        else '<img class="receipt empty" src="review-feedback-assets/icons/upload-empty.svg" alt="">'
    )
    return f"""
      <article class="feedback-card">
        <div class="member-head">
          <img class="avatar" src="review-feedback-assets/images/{item['avatar']}" alt="">
          <div><h3>{item['name']} <span>小队成员</span></h3><p>提交时间： {item['time']}</p></div>
          <em>待审核</em>
        </div>
        <div class="feedback-body">
          <div class="left">
            <div class="product-box">
              <img class="product" src="review-feedback-assets/images/{item['product']}" alt="">
              <div>
                <h4>{item['title']} <span>{item['cat']}</span></h4>
                <p class="meta">{item['want']} <i></i> {item['fb']}</p>
                <p><b>用了多久：</b>{item['used']}</p>
                <p><b>喜欢哪里：</b>{item['like']}</p>
                <p><b>不满意哪里：</b>{item['bad']}</p>
              </div>
            </div>
            <div class="scoreline">
              <div><img src="review-feedback-assets/icons/pen.svg" alt=""><span>贡献值</span><b>+20 <small>分</small></b></div>
              <div><img src="review-feedback-assets/icons/badge.svg" alt=""><span>证书资格</span><p>可获得真实体验官证书</p></div>
            </div>
          </div>
          <div class="right">
            <h5>产品实拍（必传）</h5>
            <img class="proof" src="review-feedback-assets/images/{item['proof']}" alt="">
            <h5>购物截图（选填）</h5>
            {receipt}
            <div class="remark"><img src="review-feedback-assets/icons/note.svg" alt=""><span>成员备注</span><b>{item['note']}</b></div>
          </div>
        </div>
        <div class="actions">
          <button class="pass" data-action="pass"><img src="review-feedback-assets/icons/ok-white.svg" alt="">通过</button>
          <button class="supplement" data-action="supplement"><img src="review-feedback-assets/icons/chat-white.svg" alt="">要求补充</button>
          <button class="reject" data-action="reject"><img src="review-feedback-assets/icons/x.svg" alt="">驳回</button>
        </div>
      </article>"""


html = f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
  <title>审核反馈 - 看中小队</title>
  <style>
    *{{box-sizing:border-box;min-width:0}}html,body{{margin:0;overflow-x:hidden;background:#fff8f3;color:#2b120e;font-family:-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',Arial,sans-serif}}button{{font:inherit;cursor:pointer}}.phone{{width:100%;max-width:852px;margin:0 auto;min-height:100vh;padding:32px 34px 0;background:linear-gradient(180deg,#fffaf6 0,#fff 70%,#fff8f1 100%)}}
    .top{{height:56px;display:flex;align-items:center;justify-content:center;position:relative;margin-bottom:18px}}.back{{position:absolute;left:0;width:50px;height:50px;border:0;background:transparent;padding:4px}}.back img{{width:100%;height:100%}}.title{{font-size:34px;font-weight:950}}.team-pill{{position:absolute;right:0;height:52px;border:0;border-radius:28px;background:#ffe8d9;color:#f04434;font-size:22px;font-weight:800;display:flex;align-items:center;gap:5px;padding:0 8px 0 20px}}.team-pill .avatar{{width:58px;height:58px;border-radius:50%;object-fit:cover;border:2px solid #f2bd99}}.team-pill .down{{width:24px;height:24px}}
    .summary{{height:179px;border:1px solid #f0d5c4;border-radius:18px;background:linear-gradient(90deg,#fff6eb,#fffdf9);display:grid;grid-template-columns:205px repeat(4,1fr);align-items:center;overflow:hidden;margin-bottom:26px}}.summary-art{{height:100%;display:flex;align-items:center;justify-content:center}}.summary-art img{{width:166px;height:120px;object-fit:contain}}.stat{{height:82px;border-left:1px solid #ead8cf;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px}}.stat span{{font-size:20px;color:#4d342d}}.stat b{{font-size:38px;color:#2d1a16;line-height:1}}.stat.hot b{{color:#f33d37}}.stat small{{font-size:20px;font-weight:500;margin-left:3px}}.tip{{grid-column:2/5;text-align:center;color:#a75a29;font-size:18px;margin-top:-20px}}.tip img{{width:22px;vertical-align:-5px;margin-right:6px}}.rule-link{{grid-column:5/6;align-self:start;justify-self:center;margin-top:-24px;color:#a75a29;font-size:18px;text-decoration:none}}
    .tabs{{height:58px;display:grid;grid-template-columns:1fr 1fr 1fr;border-radius:18px 18px 0 0;overflow:hidden;background:#f7f3ef}}.tab{{border:0;border-right:1px solid #e5d9d1;background:transparent;color:#6c625e;font-size:22px}}.tab:last-child{{border-right:0}}.tab.active{{background:linear-gradient(90deg,#ff4841,#f52d2e);color:#fff;font-weight:850}}
    .panel{{background:#fff;border-radius:0 0 20px 20px;padding:20px 20px 0;box-shadow:0 8px 26px rgba(55,24,12,.06)}}.toolbar{{height:43px;display:flex;align-items:center;justify-content:space-between;padding:0 4px 14px;border-bottom:1px solid #eee5df;color:#554943;font-size:19px}}.toolbar button{{border:0;background:transparent;color:#4c3b35;display:flex;align-items:center;gap:7px;font-size:20px}}.toolbar img{{width:28px;height:28px}}
    .feedback-card{{background:#fff;border-radius:18px;box-shadow:0 4px 18px rgba(70,31,14,.08);padding:20px 20px 16px;margin-bottom:18px}}.member-head{{display:grid;grid-template-columns:70px 1fr 92px;gap:18px;align-items:center;margin-bottom:14px}}.avatar{{width:70px;height:70px;border-radius:50%;object-fit:cover}}.member-head h3{{margin:0 0 5px;font-size:25px}}.member-head h3 span{{display:inline-flex;margin-left:8px;padding:3px 9px;border-radius:8px;background:#fff0e5;color:#aa6332;font-size:17px;font-weight:500}}.member-head p{{margin:0;color:#6f6763;font-size:18px}}.member-head em{{justify-self:end;font-style:normal;background:#fff1df;color:#ff8b12;border-radius:10px;padding:8px 12px;font-size:20px;font-weight:800}}
    .feedback-body{{display:grid;grid-template-columns:1fr 250px;gap:26px}}.product-box{{border:1px solid #eee4dd;border-radius:12px;padding:12px;display:grid;grid-template-columns:130px 1fr;gap:18px}}.product{{width:130px;height:118px;object-fit:cover;border-radius:10px}}.product-box h4{{margin:0 0 8px;font-size:21px;font-weight:850}}.product-box h4 span{{display:inline-block;margin-left:8px;padding:3px 9px;border-radius:8px;background:#fff1e6;color:#a15c2f;font-size:15px;font-weight:500;vertical-align:3px}}.product-box p{{margin:0 0 8px;color:#4d403b;font-size:17px;line-height:1.42}}.product-box .meta{{color:#777}}.product-box .meta i{{display:inline-block;width:1px;height:16px;background:#e1d6cf;margin:0 13px;vertical-align:-3px}}.scoreline{{height:92px;display:grid;grid-template-columns:1fr 1.25fr;border-top:1px solid #eee4dd;margin-top:10px}}.scoreline>div{{display:grid;grid-template-columns:44px 1fr;align-items:center;padding:12px 10px;border-right:1px solid #eee4dd}}.scoreline>div:last-child{{border-right:0}}.scoreline img{{width:38px;height:38px;grid-row:1/3}}.scoreline span{{font-size:17px}}.scoreline b{{color:#ff3d37;font-size:21px}}.scoreline p{{margin:2px 0 0;color:#776e69;font-size:15px}}.right h5{{margin:0 0 8px;font-size:15px;color:#7a3e25}}.proof{{width:228px;height:104px;object-fit:cover;border-radius:9px;margin-bottom:13px}}.receipt{{width:225px;height:84px;object-fit:cover;border-radius:8px;border:1px solid #eee2db;margin-bottom:14px}}.receipt.empty{{height:54px;border:0}}.remark{{display:grid;grid-template-columns:34px 1fr;align-items:center;color:#3d342f;font-size:16px}}.remark img{{width:28px;height:28px;grid-row:1/3}}.remark b{{font-weight:400;color:#5f5753;margin-top:4px}}
    .actions{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:14px;margin-top:10px}}.actions button{{height:52px;border-radius:27px;font-size:23px;font-weight:850;display:flex;align-items:center;justify-content:center;gap:7px}}.actions img{{width:28px;height:28px}}.pass{{border:0;background:linear-gradient(90deg,#ff5049,#f52e2f);color:#fff}}.supplement{{border:0;background:linear-gradient(90deg,#ffa843,#f69425);color:#fff}}.reject{{border:1px solid #d4cbc7;background:#fff;color:#665d59}}
    .privacy{{height:50px;border:1px solid #f1d8c3;border-radius:12px;background:#fff4e8;display:flex;align-items:center;gap:11px;padding:0 25px;color:#a65d30;font-size:17px;margin-top:-8px}}.privacy img{{width:26px}}.privacy span{{flex:1}}.privacy a{{color:#a65d30;text-decoration:none;white-space:nowrap}}.toast{{position:fixed;left:50%;bottom:34px;transform:translateX(-50%) translateY(120%);opacity:0;pointer-events:none;background:rgba(45,18,13,.88);color:#fff;padding:12px 20px;border-radius:28px;font-size:16px;transition:.24s}}.toast.show{{opacity:1;transform:translateX(-50%) translateY(0)}}
    @media(max-width:560px){{.phone{{padding:22px 16px 0}}.top{{height:48px}}.title{{font-size:25px}}.back{{width:42px;height:42px}}.team-pill{{height:42px;font-size:16px;padding:0 7px 0 12px}}.team-pill .avatar{{width:40px;height:40px}}.summary{{height:auto;grid-template-columns:1fr 1fr;gap:0}}.summary-art{{grid-column:1/3;height:100px}}.summary-art img{{width:134px;height:92px}}.stat{{height:72px}}.stat span{{font-size:15px}}.stat b{{font-size:30px}}.tip{{grid-column:1/3;margin:6px 0 10px;font-size:14px}}.rule-link{{grid-column:1/3;margin:0 0 12px;font-size:14px}}.tab{{font-size:16px}}.panel{{padding:14px 10px 0}}.toolbar{{font-size:16px}}.feedback-card{{padding:14px 12px}}.member-head{{grid-template-columns:54px 1fr 74px;gap:10px}}.avatar{{width:54px;height:54px}}.member-head h3{{font-size:19px}}.member-head h3 span{{font-size:13px}}.member-head p{{font-size:13px}}.member-head em{{font-size:15px;padding:6px 9px}}.feedback-body{{grid-template-columns:1fr;gap:12px}}.product-box{{grid-template-columns:96px 1fr;gap:10px}}.product{{width:96px;height:96px}}.product-box h4{{font-size:17px}}.product-box h4 span{{font-size:12px}}.product-box p{{font-size:13px}}.scoreline{{height:auto;grid-template-columns:1fr;gap:0}}.scoreline>div{{border-right:0;border-bottom:1px solid #eee4dd}}.right{{display:grid;grid-template-columns:1fr 1fr;gap:8px;align-items:start}}.right h5{{grid-column:auto;font-size:13px;margin:0}}.proof,.receipt{{width:100%;height:74px}}.receipt.empty{{height:54px}}.remark{{grid-column:1/3;font-size:14px}}.actions{{gap:8px}}.actions button{{height:42px;font-size:15px}}.actions img{{width:22px;height:22px}}.privacy{{height:auto;min-height:46px;font-size:13px;padding:8px 12px}}}}
  </style>
</head>
<body>
  <main class="phone">
    <header class="top">
      <button class="back" data-link="captain-dashboard.html" aria-label="返回"><img src="review-feedback-assets/icons/back.svg" alt=""></button>
      <div class="title">审核反馈</div>
      <button class="team-pill" data-link="switch-team.html">小凤小队 <img class="down" src="review-feedback-assets/icons/down.svg" alt=""><img class="avatar" src="review-feedback-assets/images/team-avatar.png" alt=""></button>
    </header>
    <section class="summary">
      <div class="summary-art"><img src="review-feedback-assets/images/summary-clipboard.png" alt=""></div>
      <div class="stat hot"><span>待审核</span><b>38<small>条</small></b></div>
      <div class="stat"><span>今日新增</span><b>16<small>条</small></b></div>
      <div class="stat"><span>已通过</span><b>203<small>条</small></b></div>
      <div class="stat"><span>需补充</span><b>7<small>条</small></b></div>
      <div class="tip"><img src="review-feedback-assets/icons/shield.svg" alt="">认真审核反馈，才能解锁证书和纪念品</div>
      <a class="rule-link" href="rules.html">审核规则 〉</a>
    </section>
    <nav class="tabs">
      <button class="tab active" data-tab="pending">待审核（38）</button>
      <button class="tab" data-tab="passed">已通过（203）</button>
      <button class="tab" data-tab="supplement">需补充（7）</button>
    </nav>
    <section class="panel">
      <div class="toolbar"><button data-action="sort">按提交时间 <img src="review-feedback-assets/icons/sort.svg" alt=""></button><button data-action="filter"><img src="review-feedback-assets/icons/filter.svg" alt="">筛选</button></div>
      {''.join(card_html(item) for item in items)}
      <div class="privacy"><img src="review-feedback-assets/icons/shield.svg" alt=""><span>购物截图仅用于确认真实使用，我们会严格保护你的隐私信息</span><a href="rules.html">查看隐私说明 〉</a></div>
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
      const map = {{sort:'已按提交时间排序',filter:'筛选条件已打开',pass:'反馈已通过',supplement:'已要求成员补充',reject:'反馈已驳回'}};
      showToast(map[action.dataset.action] || '已处理');
    }});
  </script>
</body>
</html>
"""

(ROOT / "review-feedback.html").write_text(html, encoding="utf-8")
print(ROOT / "review-feedback.html")
