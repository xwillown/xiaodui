from pathlib import Path
import shutil
import zipfile

import clr

clr.AddReference("System.Drawing")
from System.Drawing import Bitmap, Rectangle  # noqa: E402
from System.Drawing.Imaging import ImageFormat  # noqa: E402


BASE = Path(__file__).resolve().parents[1]
REF = BASE / "outputs/kanzhong-complete-original-design-pngs/19-captain-dashboard.png"
ROOT = BASE / "outputs/kanzhong-standard-mobile-suite"
ASSETS = ROOT / "captain-dashboard-assets"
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
for temp in IMG_DIR.glob("test*.png"):
    temp.unlink()

shutil.copy2(REF, ASSETS / "reference-19-captain-dashboard.png")

image_crops = {
    "captain-avatar.png": (64, 148, 125, 125),
    "hero-gifts.png": (493, 116, 330, 286),
    "crown-badge.png": (160, 263, 55, 55),
}
for name, box in image_crops.items():
    crop_png(REF, IMG_DIR / name, box)

icons = {
    "back.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40" fill="none" stroke="#2b100d" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><path d="M25 8 13 20l12 12"/></svg>',
    "down.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 34 34" fill="none" stroke="#ee3f3d" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="m10 13 7 7 7-7"/></svg>',
    "settings.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42" fill="none" stroke="#2b100d" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="21" cy="21" r="5"/><path d="M21 5v5M21 32v5M7 21H3M39 21h-4M9 9l4 4M29 29l4 4M33 9l-4 4M13 29l-4 4"/></svg>',
    "info.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 34 34" fill="none" stroke="#9f9895" stroke-width="2.2"><circle cx="17" cy="17" r="13"/><path d="M17 15v9" stroke-linecap="round"/><circle cx="17" cy="10" r="1.7" fill="#9f9895"/></svg>',
    "trophy.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><defs><linearGradient id="g" x1="0" x2="1"><stop stop-color="#ffbc42"/><stop offset="1" stop-color="#f08c16"/></linearGradient></defs><path d="M18 11h28v8c0 13-6 22-14 22s-14-9-14-22v-8Z" fill="url(#g)"/><path d="M18 17H8c1 12 5 18 13 18M46 17h10c-1 12-5 18-13 18" fill="none" stroke="#f4a12c" stroke-width="5" stroke-linecap="round"/><path d="M27 42h10v8h10v6H17v-6h10v-8Z" fill="#f3a52b"/></svg>',
    "bag.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect x="14" y="20" width="36" height="34" rx="7" fill="#69bf51"/><path d="M23 22c0-8 4-13 9-13s9 5 9 13" fill="none" stroke="#69bf51" stroke-width="6" stroke-linecap="round"/><path d="m25 36 6 6 11-14" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "doc.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><path d="M17 8h24l10 10v38H17z" fill="#ff8b22"/><path d="M41 8v12h10" fill="#fff2df"/><path d="M24 29h18M24 38h18M24 47h12" stroke="#fff" stroke-width="4" stroke-linecap="round"/></svg>',
    "chat.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><path d="M10 18c0-8 8-13 22-13s22 5 22 17-9 17-22 17h-5l-12 10 3-13c-5-3-8-8-8-18Z" fill="#68a4ff"/><circle cx="24" cy="22" r="3" fill="#fff"/><circle cx="33" cy="22" r="3" fill="#fff"/><circle cx="42" cy="22" r="3" fill="#fff"/></svg>',
    "shield.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><path d="M32 6 51 14v16c0 14-9 22-19 28-10-6-19-14-19-28V14l19-8Z" fill="#8b6af4"/><path d="m24 34 6 6 12-16" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "gift.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect x="12" y="24" width="40" height="30" rx="5" fill="#ff5c64"/><path d="M32 24v30M9 24h46v10H9z" fill="#ff7a82"/><path d="M32 23c-10-3-14-8-11-13 4-5 9 1 11 13Zm0 0c10-3 14-8 11-13-4-5-9 1-11 13Z" fill="none" stroke="#ff5c64" stroke-width="5" stroke-linecap="round"/></svg>',
    "select-product.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 72 72"><defs><linearGradient id="sp" x1="0" x2="1"><stop stop-color="#ff514c"/><stop offset="1" stop-color="#ff806f"/></linearGradient></defs><rect x="12" y="10" width="48" height="48" rx="12" fill="url(#sp)"/><path d="m25 25 11-7 11 7-11 7-11-7Zm0 13 11 7 11-7" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/><path d="M18 55c10 7 25 7 36 0" stroke="#ffb09b" stroke-width="4"/></svg>',
    "review-product.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 72 72"><rect x="14" y="10" width="44" height="50" rx="10" fill="#ff9d22"/><path d="M25 25h22M25 36h22M25 47h12" stroke="#fff" stroke-width="5" stroke-linecap="round"/><circle cx="51" cy="51" r="12" fill="#ffb044"/><path d="m46 51 4 4 8-10" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "review-feedback.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 72 72"><path d="M12 24c0-10 10-16 24-16s24 7 24 21-10 20-24 20h-5L18 60l3-14c-6-4-9-10-9-22Z" fill="#79bd5e"/><circle cx="30" cy="28" r="3" fill="#fff"/><circle cx="40" cy="28" r="3" fill="#fff"/><circle cx="50" cy="28" r="3" fill="#fff"/><path d="m45 50 6 6 12-15" fill="none" stroke="#79bd5e" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "certificate.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 72 72"><path d="M36 7 58 16v19c0 15-10 24-22 30-12-6-22-15-22-30V16l22-9Z" fill="#8b6af4"/><path d="m36 21 4 8 9 1-7 7 2 9-8-4-8 4 2-9-7-7 9-1 4-8Z" fill="#fff"/></svg>',
    "prize.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 72 72"><path d="M19 27h34v29H19z" fill="#f1a12c"/><path d="M36 27v29M16 27h40v9H16z" stroke="#f1a12c" stroke-width="6"/><path d="M23 56h26v6H23z" fill="#f1a12c"/><path d="M36 25c-9-3-13-8-10-12 4-5 8 0 10 12Zm0 0c9-3 13-8 10-12-4-5-8 0-10 12Z" fill="none" stroke="#f1a12c" stroke-width="5"/></svg>',
    "fund.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 72 72"><path d="M16 52h40v8H16zM22 28h8v20h-8zM34 18h8v30h-8zM46 10h8v38h-8z" fill="#f2a12a"/><path d="M18 25c9-9 23-10 36-19" fill="none" stroke="#f2a12a" stroke-width="5" stroke-linecap="round"/><path d="M50 6h7v7" fill="none" stroke="#f2a12a" stroke-width="4" stroke-linecap="round"/></svg>',
    "star-card.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 54 54"><rect x="6" y="6" width="42" height="42" rx="12" fill="#ff5b50"/><path d="m27 15 4 8 9 1-7 7 2 9-8-4-8 4 2-9-7-7 9-1 4-8Z" fill="#fff"/></svg>',
    "message-card.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 54 54"><rect x="6" y="6" width="42" height="42" rx="12" fill="#ff9a1f"/><path d="M16 20h22M16 28h16M16 36h10" stroke="#fff" stroke-width="4" stroke-linecap="round"/></svg>',
    "user-add.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 54 54"><circle cx="22" cy="18" r="9" fill="#68bd50"/><path d="M6 46c2-12 8-19 18-19s16 7 18 19" fill="#68bd50"/><path d="M41 14v16M33 22h16" stroke="#68bd50" stroke-width="5" stroke-linecap="round"/></svg>',
    "flame.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 54 54"><path d="M29 4c3 11-5 13-1 21 4-5 8-8 8-15 8 8 12 16 10 25-2 9-10 15-20 15S8 43 8 33c0-9 7-17 21-29Z" fill="#ff7b28"/></svg>',
    "trend.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 54 54"><path d="M10 42h34" stroke="#8b6af4" stroke-width="5" stroke-linecap="round"/><path d="m13 34 10-10 8 7 13-17" fill="none" stroke="#8b6af4" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/><path d="M38 14h8v8" fill="none" stroke="#8b6af4" stroke-width="4" stroke-linecap="round"/></svg>',
}

for name, text in icons.items():
    (ICON_DIR / name).write_text(text, encoding="utf-8")


stats = [
    ("trophy.svg", "本月总奖金", "¥8,000", "red"),
    ("bag.svg", "活动产品", "8/10", ""),
    ("doc.svg", "待审核推荐", "12", ""),
    ("chat.svg", "待审核推荐", "38", ""),
    ("shield.svg", "待发证书", "9", ""),
    ("gift.svg", "纪念品申请", "6", ""),
]

quick = [
    ("select-product.svg", "选择本月产品", "从产品库中选择", "products-list.html"),
    ("review-product.svg", "审核推荐", "查看队员推荐产品", "#todo-product"),
    ("review-feedback.svg", "审核反馈", "审核队员真实反馈", "#todo-feedback"),
    ("certificate.svg", "设置证书", "配置证书规则", "all-certificates.html"),
    ("prize.svg", "设置纪念品", "设置小队纪念品", "souvenir-claim.html"),
    ("fund.svg", "榜单奖金配置", "配置奖金分配规则", "leaderboard.html"),
]

todos = [
    ("star-card.svg", "审核队员推荐产品", "及时审核，优质产品可纳入产品库", "高优先级", "12", "个待处理"),
    ("message-card.svg", "审核队员真实反馈", "真实反馈是小队活动的核心", "高优先级", "38", "条待处理"),
    ("certificate.svg", "证书审核与发放", "审核通过后可发放证书", "中优先级", "9", "个待发放"),
    ("gift.svg", "纪念品申请审核", "确认条件后安排发放", "中优先级", "6", "份待处理"),
    ("review-product.svg", "本月活动产品调整", "可调整或替换产品（上限10个）", "低优先级", "2", "个可调整"),
]

data_items = [
    ("user-add.svg", "新增队员", "18", "较昨日", "+6", ""),
    ("chat.svg", "新增反馈", "56", "较昨日", "+12", ""),
    ("flame.svg", "产品参与", "236", "较昨日", "+28", ""),
    ("trend.svg", "榜单变化", "↑ 3", "较昨日上升", "", "green"),
]


def stat_html():
    return "\n".join(
        f'<div class="stat"><img src="captain-dashboard-assets/icons/{icon}" alt=""><span>{label}</span><b class="{cls}">{value}</b></div>'
        for icon, label, value, cls in stats
    )


def quick_html():
    return "\n".join(
        f'<button class="quick-item" data-href="{href}"><img src="captain-dashboard-assets/icons/{icon}" alt=""><b>{title}</b><span>{desc}</span></button>'
        for icon, title, desc, href in quick
    )


def todo_html():
    return "\n".join(
        f"""<button class="todo-row" data-action="todo">
          <img src="captain-dashboard-assets/icons/{icon}" alt="">
          <div><h3>{title} <span class="priority">{level}</span></h3><p>{desc}</p></div>
          <strong>{num}</strong><em>{unit}</em><i>›</i>
        </button>"""
        for icon, title, desc, level, num, unit in todos
    )


def data_html():
    return "\n".join(
        f'<div class="data-item"><img src="captain-dashboard-assets/icons/{icon}" alt=""><span>{label}</span><b class="{cls}">{num}</b><p>{sub} <em>{delta}</em></p></div>'
        for icon, label, num, sub, delta, cls in data_items
    )


html = f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>队长工作台 - 看中小队</title>
  <style>
    :root {{
      --red:#ff453f;
      --brown:#35130f;
      --muted:#665b57;
      --line:#efded3;
      --orange:#e98b1d;
      --bg:#fffaf6;
    }}
    * {{ box-sizing:border-box; }}
    body {{
      margin:0;
      min-height:100vh;
      color:var(--brown);
      background:linear-gradient(180deg,#fffaf7 0%,#fffefa 48%,#fff8f1 100%);
      font-family:-apple-system,BlinkMacSystemFont,"PingFang SC","Microsoft YaHei",Arial,sans-serif;
      overflow-x:hidden;
    }}
    button {{ border:0; background:none; padding:0; font:inherit; color:inherit; cursor:pointer; }}
    .phone {{ width:100%; max-width:852px; margin:0 auto; padding:32px 30px 34px; }}
    .topbar {{ display:grid; grid-template-columns:56px 1fr auto; align-items:center; min-height:62px; gap:14px; }}
    .back {{ width:48px; height:48px; display:grid; place-items:center; }}
    .back img {{ width:38px; height:38px; }}
    h1 {{ margin:0; text-align:center; font-size:36px; font-weight:900; letter-spacing:0; }}
    .team-pill {{ height:58px; min-width:170px; border:1px solid #f0cbb6; border-radius:999px; background:#fff6ef; color:#df4337; display:flex; align-items:center; justify-content:center; gap:8px; font-size:24px; font-weight:800; }}
    .team-pill img {{ width:24px; height:24px; }}
    .hero {{
      margin-top:22px;
      border:1px solid #f0d5c3;
      border-radius:22px;
      background:linear-gradient(110deg,#fff4e8 0%,#fffaf4 48%,#fff1df 100%);
      overflow:hidden;
      box-shadow:0 16px 34px rgba(88,46,24,.07);
      position:relative;
    }}
    .hero-top {{ min-height:240px; padding:28px 26px 18px; display:grid; grid-template-columns:170px minmax(0,1fr); align-items:center; gap:20px; position:relative; }}
    .hero-bg {{ position:absolute; right:0; top:0; width:330px; height:286px; object-fit:cover; opacity:.96; -webkit-mask-image:linear-gradient(90deg,transparent 0%,rgba(0,0,0,.35) 15%,#000 34%); mask-image:linear-gradient(90deg,transparent 0%,rgba(0,0,0,.35) 15%,#000 34%); }}
    .avatar-wrap {{ width:166px; height:166px; border-radius:50%; border:5px solid #fff; position:relative; box-shadow:0 4px 18px rgba(104,57,35,.12); z-index:1; }}
    .avatar-wrap > img:not(.crown-badge) {{ width:100%; height:100%; border-radius:50%; object-fit:cover; }}
    .crown-badge {{ position:absolute; right:-8px; bottom:-8px; width:60px; height:60px; }}
    .hero-copy {{ position:relative; z-index:1; max-width:420px; }}
    .hero-copy h2 {{ margin:0 0 18px; font-size:40px; font-weight:900; display:flex; align-items:center; gap:12px; white-space:nowrap; }}
    .leader-tag {{ color:#d88624; font-size:24px; font-weight:600; display:inline-flex; align-items:center; gap:6px; }}
    .leader-tag::before {{ content:""; width:32px; height:32px; background:url("captain-dashboard-assets/images/crown-badge.png") center/contain no-repeat; }}
    .hero-copy p {{ margin:0; color:#5e5551; font-size:25px; line-height:1.4; }}
    .heart {{ color:#ff7b70; font-size:34px; margin-left:12px; display:inline-block; transform:rotate(-18deg); }}
    .settings {{ position:absolute; top:35px; right:28px; z-index:2; height:42px; padding:0 14px; border:1px solid #ead7cb; border-radius:999px; background:rgba(255,255,255,.88); display:flex; align-items:center; gap:8px; font-size:18px; }}
    .settings img {{ width:22px; height:22px; }}
    .overview {{ position:relative; z-index:1; padding:28px 24px 30px; background:linear-gradient(180deg,rgba(255,255,255,.48),rgba(255,255,255,.92)); }}
    .section-title {{ display:flex; align-items:center; gap:8px; margin:0 0 26px; font-size:24px; color:#8d2d1b; font-weight:900; }}
    .section-title img {{ width:22px; height:22px; }}
    .stats {{ display:grid; grid-template-columns:repeat(6,1fr); }}
    .stat {{ min-width:0; min-height:104px; display:flex; flex-direction:column; align-items:center; justify-content:flex-start; gap:8px; border-right:1px solid #e9d8ce; text-align:center; }}
    .stat:last-child {{ border-right:0; }}
    .stat img {{ width:48px; height:48px; object-fit:contain; }}
    .stat span {{ color:#453633; font-size:17px; }}
    .stat b {{ font-size:30px; line-height:1; }}
    .stat b.red {{ color:var(--red); }}
    .card {{ margin-top:18px; border-radius:22px; border:1px solid #f1e2d9; background:rgba(255,255,255,.96); box-shadow:0 14px 32px rgba(88,46,24,.055); padding:24px; }}
    .card-head {{ display:flex; justify-content:space-between; align-items:center; margin-bottom:20px; }}
    .card-head h2 {{ margin:0; font-size:28px; font-weight:900; }}
    .card-head button {{ color:#5f5550; font-size:19px; display:flex; align-items:center; gap:4px; }}
    .card-head button img {{ width:22px; height:22px; }}
    .quick-grid {{ display:grid; grid-template-columns:repeat(3,1fr); border-top:1px solid var(--line); }}
    .quick-item {{ min-height:164px; padding:18px 12px; border-right:1px solid var(--line); border-bottom:1px solid var(--line); display:flex; flex-direction:column; align-items:center; justify-content:center; gap:8px; text-align:center; }}
    .quick-item:nth-child(3n) {{ border-right:0; }}
    .quick-item:nth-last-child(-n+3) {{ border-bottom:0; }}
    .quick-item img {{ width:66px; height:66px; object-fit:contain; }}
    .quick-item b {{ font-size:23px; }}
    .quick-item span {{ color:#756a66; font-size:17px; }}
    .todo-list {{ border:1px solid #f0e1d8; border-radius:18px; overflow:hidden; }}
    .todo-row {{ width:100%; min-height:90px; padding:16px 16px 16px 12px; display:grid; grid-template-columns:58px minmax(0,1fr) auto auto 24px; gap:12px; align-items:center; text-align:left; background:#fff; border-bottom:1px solid #eee0d8; }}
    .todo-row:last-child {{ border-bottom:0; }}
    .todo-row > img {{ width:48px; height:48px; object-fit:contain; }}
    .todo-row h3 {{ margin:0 0 7px; font-size:23px; font-weight:900; }}
    .todo-row p {{ margin:0; color:#716761; font-size:17px; }}
    .priority {{ display:inline-flex; height:27px; padding:0 8px; align-items:center; border-radius:8px; border:1px solid #ffbeb0; color:#f24b43; font-size:16px; font-weight:500; background:#fff5f2; margin-left:6px; vertical-align:2px; }}
    .todo-row strong {{ color:var(--red); font-size:25px; }}
    .todo-row em {{ color:#6d625d; font-style:normal; font-size:18px; white-space:nowrap; }}
    .todo-row i {{ color:#8f7f76; font-size:34px; font-style:normal; }}
    .more {{ margin:18px auto 0; height:42px; min-width:190px; border-radius:999px; background:#fff7f0; color:#9a4c2b; display:flex; align-items:center; justify-content:center; gap:6px; font-size:19px; }}
    .data-grid {{ display:grid; grid-template-columns:repeat(4,1fr); border-top:1px solid transparent; }}
    .data-item {{ min-height:122px; display:flex; flex-direction:column; align-items:center; justify-content:center; gap:7px; text-align:center; border-right:1px solid #eadbd2; }}
    .data-item:last-child {{ border-right:0; }}
    .data-item img {{ width:40px; height:40px; }}
    .data-item span {{ color:#4c423e; font-size:18px; }}
    .data-item b {{ font-size:36px; }}
    .data-item b.green {{ color:#209235; }}
    .data-item p {{ margin:0; color:#8a817d; font-size:17px; }}
    .data-item em {{ color:var(--red); font-style:normal; margin-left:4px; }}
    .toast {{ position:fixed; left:50%; bottom:28px; transform:translateX(-50%) translateY(20px); opacity:0; pointer-events:none; transition:.25s ease; background:rgba(48,21,17,.9); color:#fff; padding:12px 22px; border-radius:999px; font-size:17px; z-index:20; white-space:nowrap; }}
    .toast.show {{ opacity:1; transform:translateX(-50%) translateY(0); }}
    @media (max-width:720px) {{
      .phone {{ width:100vw; max-width:100vw; padding:24px 16px 28px; overflow:hidden; }}
      .topbar {{ grid-template-columns:42px minmax(0,1fr) 108px; }}
      h1 {{ font-size:28px; }}
      .team-pill {{ min-width:0; width:102px; height:44px; font-size:15px; overflow:hidden; }}
      .hero-top {{ grid-template-columns:92px minmax(0,1fr); min-height:170px; padding:20px 18px; overflow:hidden; }}
      .hero-bg {{ width:190px; height:170px; opacity:.42; }}
      .avatar-wrap {{ width:86px; height:86px; border-width:3px; }}
      .crown-badge {{ width:34px; height:34px; }}
      .hero-copy {{ max-width:230px; }}
      .hero-copy h2 {{ font-size:25px; margin-bottom:8px; }}
      .leader-tag {{ font-size:16px; }}
      .leader-tag::before {{ width:24px; height:24px; }}
      .hero-copy p {{ font-size:16px; }}
      .settings {{ top:16px; right:14px; height:34px; font-size:0; padding:0 9px; }}
      .overview {{ padding:20px 14px; }}
      .section-title {{ font-size:20px; margin-bottom:16px; }}
      .stats {{ grid-template-columns:repeat(3,1fr); row-gap:16px; }}
      .stat {{ border-right:0; min-height:92px; }}
      .stat img {{ width:42px; height:42px; }}
      .stat span {{ font-size:14px; }}
      .stat b {{ font-size:24px; }}
      .card {{ padding:18px 14px; }}
      .card-head h2 {{ font-size:23px; }}
      .card-head button {{ font-size:15px; }}
      .quick-grid {{ grid-template-columns:repeat(2,1fr); }}
      .quick-item,.quick-item:nth-child(3n),.quick-item:nth-last-child(-n+3) {{ border-right:1px solid var(--line); border-bottom:1px solid var(--line); }}
      .quick-item:nth-child(2n) {{ border-right:0; }}
      .quick-item:nth-last-child(-n+2) {{ border-bottom:0; }}
      .quick-item {{ min-height:132px; }}
      .quick-item img {{ width:54px; height:54px; }}
      .quick-item b {{ font-size:18px; }}
      .quick-item span {{ font-size:13px; }}
      .todo-row {{ grid-template-columns:46px minmax(0,1fr) auto 18px; gap:9px; padding:13px 10px; }}
      .todo-row > img {{ width:40px; height:40px; }}
      .todo-row h3 {{ font-size:17px; }}
      .todo-row p {{ font-size:13px; }}
      .todo-row em {{ display:none; }}
      .todo-row strong {{ font-size:20px; }}
      .priority {{ font-size:12px; height:22px; }}
      .data-grid {{ grid-template-columns:repeat(2,1fr); row-gap:16px; }}
      .data-item {{ border-right:0; min-height:104px; }}
    }}
  </style>
</head>
<body>
  <main class="phone">
    <header class="topbar">
      <button class="back" data-action="back"><img src="captain-dashboard-assets/icons/back.svg" alt="返回"></button>
      <h1>队长工作台</h1>
      <button class="team-pill" data-action="switch">小凤小队 <img src="captain-dashboard-assets/icons/down.svg" alt=""></button>
    </header>

    <section class="hero">
      <img class="hero-bg" src="captain-dashboard-assets/images/hero-gifts.png" alt="">
      <div class="hero-top">
        <div class="avatar-wrap"><img src="captain-dashboard-assets/images/captain-avatar.png" alt=""><img class="crown-badge" src="captain-dashboard-assets/images/crown-badge.png" alt=""></div>
        <div class="hero-copy">
          <h2>小凤小队 <span class="leader-tag">队长</span></h2>
          <p>一起选好物，认真反馈拿认可 <span class="heart">♡</span></p>
        </div>
        <button class="settings" data-action="settings"><img src="captain-dashboard-assets/icons/settings.svg" alt="">小队设置 〉</button>
      </div>
      <div class="overview">
        <div class="section-title">本月运营概览 <img src="captain-dashboard-assets/icons/info.svg" alt=""></div>
        <div class="stats">
          {stat_html()}
        </div>
      </div>
    </section>

    <section class="card">
      <div class="card-head"><h2>快捷操作</h2></div>
      <div class="quick-grid">
        {quick_html()}
      </div>
    </section>

    <section class="card" id="todo">
      <div class="card-head"><h2>今日待办</h2><button data-action="sort">按优先级排序 <img src="captain-dashboard-assets/icons/down.svg" alt=""></button></div>
      <div class="todo-list">
        {todo_html()}
      </div>
      <button class="more" data-action="all-todo">查看全部待办 <img src="captain-dashboard-assets/icons/down.svg" alt=""></button>
    </section>

    <section class="card">
      <div class="card-head"><h2>小队数据 <small style="font-size:18px;color:#7a716d;font-weight:500;">（更新至今日 12:00）</small></h2><button data-action="more-data">查看更多数据 〉</button></div>
      <div class="data-grid">
        {data_html()}
      </div>
    </section>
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
    document.addEventListener('click', event => {{
      const quick = event.target.closest('[data-href]');
      if (quick) {{
        const href = quick.dataset.href;
        if (href && !href.startsWith('#')) location.href = href;
        else showToast(quick.querySelector('b')?.textContent || '已打开');
        return;
      }}
      if (event.target.closest('[data-action="back"]')) {{ location.href = 'team.html'; return; }}
      if (event.target.closest('[data-action="switch"]')) {{ location.href = 'switch-team.html'; return; }}
      if (event.target.closest('[data-action="settings"]')) {{ showToast('打开小队设置'); return; }}
      if (event.target.closest('[data-action="todo"]')) {{ showToast('进入待办处理'); return; }}
      if (event.target.closest('[data-action="sort"]')) {{ showToast('已按优先级排序'); return; }}
      if (event.target.closest('[data-action="all-todo"]')) {{ showToast('展示全部待办'); return; }}
      if (event.target.closest('[data-action="more-data"]')) {{ showToast('查看更多小队数据'); return; }}
    }});
  </script>
</body>
</html>
"""

(ROOT / "captain-dashboard.html").write_text(html, encoding="utf-8")

team_path = ROOT / "team.html"
if team_path.exists():
    text = team_path.read_text(encoding="utf-8")
    hook = "if (e.target.closest('[data-action=\"settings\"]')) { location.href='captain-dashboard.html'; return; }"
    if hook not in text:
        marker = "    document.addEventListener('click', e => { if (e.target.closest('[data-action=\"manage\"]'))"
        text = text.replace(marker, f"    document.addEventListener('click', e => {{ {hook} }});\n{marker}", 1)
    text = text.replace("settings:'打开小队设置', ", "")
    team_path.write_text(text, encoding="utf-8")

zip_path = BASE / "outputs/kanzhong-standard-mobile-suite.zip"
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
    for path in ROOT.rglob("*"):
        if path.is_file():
            zf.write(path, path.relative_to(ROOT.parent))

print(ROOT / "captain-dashboard.html")
print(ASSETS)
