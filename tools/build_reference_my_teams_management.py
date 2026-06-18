from pathlib import Path
import shutil
import zipfile

import clr

clr.AddReference("System.Drawing")
from System.Drawing import Bitmap, Rectangle  # noqa: E402
from System.Drawing.Imaging import ImageFormat  # noqa: E402


BASE = Path(__file__).resolve().parents[1]
REF = BASE / "outputs/kanzhong-complete-original-design-pngs/18-my-teams-management.png"
ROOT = BASE / "outputs/kanzhong-standard-mobile-suite"
ASSETS = ROOT / "my-teams-assets"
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

shutil.copy2(REF, ASSETS / "reference-18-my-teams-management.png")

avatar_crops = {
    "avatar-xiaofeng.png": (58, 522, 122, 122),
    "avatar-najie.png": (58, 815, 122, 122),
    "avatar-hongjie.png": (58, 1108, 122, 122),
    "avatar-jinge.png": (68, 1452, 104, 104),
    "avatar-pangayi.png": (68, 1592, 104, 104),
}
for name, box in avatar_crops.items():
    crop_png(REF, IMG_DIR / name, box)

icons = {
    "back.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40" fill="none" stroke="#2b100d" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><path d="M25 8 13 20l12 12"/></svg>',
    "settings.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42" fill="none" stroke="#2b100d" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="21" cy="21" r="5"/><path d="M21 4v5M21 33v5M7 21H3M39 21h-4M9 9l4 4M29 29l4 4M33 9l-4 4M13 29l-4 4"/></svg>',
    "team.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><circle cx="23" cy="24" r="10" fill="#ff5a55"/><circle cx="42" cy="26" r="8" fill="#ff7b69"/><path d="M8 54c3-14 10-22 24-22s21 8 24 22" fill="#ff5a55"/></svg>',
    "star.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 54 54"><path d="m27 6 6 13 14 2-10 10 3 14-13-7-13 7 3-14L7 21l14-2 6-13Z" fill="#f5b447"/></svg>',
    "gift.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 54 54"><rect x="10" y="22" width="34" height="25" rx="4" fill="#ff5a55"/><path d="M27 22v25M8 22h38v9H8z" fill="#ff756c"/><path d="M27 21c-9-2-12-7-10-10 3-4 8 0 10 10Zm0 0c9-2 12-7 10-10-3-4-8 0-10 10Z" fill="none" stroke="#ff5a55" stroke-width="4" stroke-linecap="round"/></svg>',
    "search.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42" fill="none" stroke="#8b8582" stroke-width="2.8" stroke-linecap="round"><circle cx="18" cy="18" r="12"/><path d="m28 28 8 8"/></svg>',
    "down.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 28 28" fill="none" stroke="#5b514d" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="m8 11 6 6 6-6"/></svg>',
    "crown.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42"><path d="M8 15l8 7 5-12 5 12 8-7-3 18H11L8 15Z" fill="#e8952f"/><path d="M12 36h18" stroke="#d88926" stroke-width="3" stroke-linecap="round"/></svg>',
    "pin.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 34 34" fill="none" stroke="#b86b2d" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M12 4h10M15 4v10l-5 6h14l-5-6V4M17 20v10"/></svg>',
    "clock.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 34 34" fill="none" stroke="#8f8b88" stroke-width="2.2" stroke-linecap="round"><circle cx="17" cy="17" r="12"/><path d="M17 10v8l6 4"/></svg>',
    "shield.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 54 54"><path d="M27 5 44 12v14c0 12-8 19-17 24C18 45 10 38 10 26V12l17-7Z" fill="#fff3dc" stroke="#e8952f" stroke-width="3"/><path d="m19 27 5 5 11-14" fill="none" stroke="#e8952f" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "flower.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 110 110"><g fill="#ffe3bd" opacity=".8"><path d="M55 55C37 38 43 18 55 18s18 20 0 37Z"/><path d="M55 55c17-18 37-12 37 0S72 73 55 55Z"/><path d="M55 55c18 17 12 37 0 37s-18-20 0-37Z"/><path d="M55 55C38 73 18 67 18 55s20-18 37 0Z"/></g></svg>',
}
for name, text in icons.items():
    (ICON_DIR / name).write_text(text, encoding="utf-8")

joined = [
    ("avatar-xiaofeng.png", "小凤小队", "一起推荐好物，认真反馈拿认可", "¥5,000", "128", "12", "6/10", "最近活跃：今天 10:30", True),
    ("avatar-najie.png", "娜姐小队", "分享真实体验，选出值得买的好物", "¥3,000", "86", "18", "6/10", "最近活跃：昨天 21:15", False),
    ("avatar-hongjie.png", "红姐小队", "用心推荐，用真实反馈帮助大家", "¥2,500", "72", "25", "5/10", "最近活跃：2天前 18:40", False),
]

recs = [
    ("avatar-jinge.png", "金哥小队", "擅长美妆个护，认真分享不踩雷", "¥4,500", "96", "6/10"),
    ("avatar-pangayi.png", "胖阿姨小队", "注重生活好物，实用主义分享家", "¥3,800", "110", "6/10"),
]

joined_html = "\n".join(
    f"""      <article class="team-card {'pinned' if pinned else ''}">
        {'<span class="pin-label"><img src="my-teams-assets/icons/pin.svg" alt="">已置顶</span>' if pinned else ''}
        <div class="team-main">
          <img class="avatar" src="my-teams-assets/images/{avatar}" alt="">
          <div class="copy">
            <h3>{name} <span><img src="my-teams-assets/icons/crown.svg" alt="">队长</span></h3>
            <p>{desc}</p>
          </div>
          <button class="enter" data-action="enter">进入小队</button>
        </div>
        <div class="metrics">
          <div><span>本月总奖金</span><b class="red">{bonus}</b></div>
          <div><span>我的贡献</span><b>{score}<small> 分</small></b></div>
          <div><span>我的排名</span><b>{rank}<small> 名</small></b></div>
          <div><span>活动产品</span><b>{products}</b></div>
        </div>
        <div class="team-foot"><span><img src="my-teams-assets/icons/clock.svg" alt="">{active}</span><div><button data-action="pin">置顶</button><button data-action="exit">退出</button></div></div>
      </article>"""
    for avatar, name, desc, bonus, score, rank, products, active, pinned in joined
)

recs_html = "\n".join(
    f"""      <article class="recommend-card">
        <img class="avatar" src="my-teams-assets/images/{avatar}" alt="">
        <div class="copy">
          <h3>{name} <span><img src="my-teams-assets/icons/crown.svg" alt="">队长</span></h3>
          <p>{desc}</p>
          <div class="rec-metrics"><span>本月总奖金 <b>{bonus}</b></span><span>队员人数 <b>{members}人</b></span><span>活动产品 <b>{products}</b></span></div>
        </div>
        <button class="join" data-action="join">加入小队</button>
        <small>加入后可一起参与活动</small>
      </article>"""
    for avatar, name, desc, bonus, members, products in recs
)

html = f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>我的小队 - 看中小队</title>
  <style>
    :root {{
      --red:#ff4d49;
      --brown:#32130f;
      --muted:#746a66;
      --line:#efddd3;
      --bg:#fffaf6;
    }}
    * {{ box-sizing:border-box; }}
    body {{
      margin:0;
      min-height:100vh;
      font-family:-apple-system,BlinkMacSystemFont,"PingFang SC","Microsoft YaHei",Arial,sans-serif;
      color:var(--brown);
      background:linear-gradient(180deg,#fffaf6 0%,#fffefd 50%,#fff8f3 100%);
      overflow-x:hidden;
    }}
    button,input {{ font:inherit; color:inherit; }}
    button {{ border:0; background:none; cursor:pointer; }}
    .phone {{ width:100%; max-width:853px; margin:0 auto; padding:34px 30px 24px; }}
    .topbar {{ display:grid; grid-template-columns:58px 1fr auto; align-items:center; min-height:58px; gap:12px; }}
    .back {{ width:48px; height:48px; display:grid; place-items:center; }}
    .back img {{ width:38px; height:38px; }}
    .title {{ margin:0; text-align:center; font-size:36px; font-weight:900; }}
    .manage {{ height:54px; min-width:118px; border:1px solid #ecd9cf; border-radius:999px; background:#fffaf7; display:flex; align-items:center; justify-content:center; gap:8px; font-size:22px; }}
    .manage img {{ width:28px; height:28px; }}
    .summary {{
      margin-top:26px;
      min-height:210px;
      border:1px solid #f0cfb6;
      border-radius:20px;
      background:linear-gradient(104deg,#fff7ef 0%,#fffdfb 65%,#fff2df 100%);
      display:grid;
      grid-template-columns:1.15fr .9fr .9fr;
      padding:34px 24px 26px;
      position:relative;
      overflow:hidden;
      box-shadow:0 14px 30px rgba(90,48,25,.055);
    }}
    .summary::after {{ content:""; position:absolute; right:-8px; bottom:-6px; width:112px; height:112px; background:url("my-teams-assets/icons/flower.svg") center/contain no-repeat; opacity:.75; }}
    .summary-item {{ border-right:1px solid #ead4c5; padding:0 24px; position:relative; z-index:1; }}
    .summary-item:last-child {{ border-right:0; }}
    .summary-title {{ display:flex; align-items:center; gap:12px; font-size:24px; white-space:nowrap; }}
    .summary-title img {{ width:48px; height:48px; }}
    .summary-title b {{ font-size:34px; color:#1f100d; }}
    .summary-copy {{ margin:26px 0 0; color:#615954; font-size:22px; line-height:1.45; }}
    .summary-number {{ margin-top:20px; font-size:54px; color:var(--red); font-weight:900; line-height:1; }}
    .summary-number small {{ font-size:23px; color:var(--brown); font-weight:500; }}
    .claim-link {{ margin-top:20px; color:#894c2e; font-size:20px; text-align:right; }}
    .search {{
      margin-top:28px;
      height:62px;
      border:1px solid #e4d8d0;
      border-radius:999px;
      background:#fff;
      display:flex;
      align-items:center;
      gap:14px;
      padding:0 24px;
      box-shadow:0 8px 22px rgba(88,48,26,.04);
    }}
    .search img {{ width:32px; height:32px; }}
    .search input {{ border:0; outline:0; width:100%; background:transparent; font-size:24px; }}
    .search input::placeholder {{ color:#aaa19d; }}
    .section-head {{ margin:38px 6px 18px; display:flex; align-items:center; justify-content:space-between; }}
    .section-head h2 {{ margin:0; font-size:31px; font-weight:900; }}
    .sort,.all-leaders {{ color:#5f5652; font-size:20px; display:flex; align-items:center; gap:6px; }}
    .sort img {{ width:22px; height:22px; }}
    .cards {{ display:flex; flex-direction:column; gap:16px; }}
    .team-card,.recommend-card {{
      border:1px solid #f0e0d7;
      border-radius:18px;
      background:rgba(255,255,255,.97);
      box-shadow:0 12px 30px rgba(93,52,29,.06);
      padding:18px 22px;
      position:relative;
      overflow:hidden;
    }}
    .pin-label {{
      position:absolute;
      right:18px;
      top:16px;
      height:36px;
      padding:0 12px;
      border-radius:8px;
      background:#fff1e1;
      color:#b86b2d;
      border:1px solid #f0d2ad;
      display:flex;
      align-items:center;
      gap:5px;
      font-size:18px;
    }}
    .pin-label img {{ width:20px; height:20px; }}
    .team-main {{ display:grid; grid-template-columns:126px minmax(0,1fr) 184px; align-items:center; gap:24px; }}
    .avatar {{ width:118px; height:118px; border-radius:50%; object-fit:cover; display:block; }}
    .copy h3 {{ margin:0 0 12px; font-size:29px; font-weight:900; display:flex; align-items:center; gap:10px; }}
    .copy h3 span {{ height:30px; padding:0 8px; border:1px solid #f0cfa8; border-radius:8px; background:#fff8ef; color:#d88926; display:inline-flex; align-items:center; gap:4px; font-size:18px; font-weight:500; }}
    .copy h3 img {{ width:20px; height:20px; }}
    .copy p {{ margin:0; color:#5f5551; font-size:21px; white-space:nowrap; overflow:hidden; text-overflow:ellipsis; }}
    .enter,.join {{ height:58px; border-radius:14px; color:#fff; background:linear-gradient(135deg,#ff6661,#ef3034); box-shadow:0 12px 22px rgba(239,79,82,.16); font-size:25px; font-weight:900; }}
    .metrics {{ margin-top:22px; display:grid; grid-template-columns:repeat(4,1fr); }}
    .metrics div {{ min-height:58px; border-right:1px solid #eaded8; text-align:center; }}
    .metrics div:last-child {{ border-right:0; }}
    .metrics span {{ display:block; color:#6b625e; font-size:18px; }}
    .metrics b {{ display:block; margin-top:8px; font-size:27px; }}
    .metrics b.red {{ color:var(--red); }}
    .metrics small {{ font-size:17px; font-weight:500; }}
    .team-foot {{ margin-top:14px; display:flex; align-items:center; justify-content:space-between; gap:12px; color:#8a827e; font-size:18px; }}
    .team-foot span {{ display:flex; align-items:center; gap:6px; }}
    .team-foot img {{ width:24px; height:24px; }}
    .team-foot div {{ display:flex; gap:12px; }}
    .team-foot button {{ width:84px; height:44px; border:1px solid #cbc5c2; border-radius:10px; background:#fff; color:#5c5552; font-size:20px; }}
    .recommend-head {{ margin-top:30px; }}
    .recommend-card {{ display:grid; grid-template-columns:120px minmax(0,1fr) 176px; gap:20px; align-items:center; }}
    .recommend-card .avatar {{ width:104px; height:104px; }}
    .recommend-card .copy h3 {{ font-size:27px; margin-bottom:6px; }}
    .recommend-card .copy p {{ font-size:19px; margin-bottom:12px; }}
    .rec-metrics {{ display:grid; grid-template-columns:repeat(3,1fr); gap:10px; }}
    .rec-metrics span {{ border-right:1px solid #eaded8; color:#6b625e; font-size:17px; }}
    .rec-metrics span:last-child {{ border-right:0; }}
    .rec-metrics b {{ display:block; margin-top:5px; color:#21110e; font-size:22px; }}
    .rec-metrics span:first-child b {{ color:var(--red); }}
    .recommend-card .join {{ width:170px; height:58px; }}
    .recommend-card small {{ grid-column:3; color:#8a827e; font-size:17px; text-align:center; margin-top:-16px; }}
    .rule {{
      margin-top:14px;
      min-height:78px;
      border:1px solid #f0d7bd;
      border-radius:16px;
      background:#fff5e9;
      display:flex;
      align-items:center;
      gap:14px;
      padding:16px 28px;
      color:#9a6042;
      font-size:20px;
    }}
    .rule img {{ width:38px; height:38px; flex:none; }}
    .rule button {{ margin-left:auto; color:#b46425; font-weight:800; white-space:nowrap; }}
    .toast {{ position:fixed; left:50%; bottom:28px; transform:translateX(-50%) translateY(20px); opacity:0; pointer-events:none; transition:.25s ease; background:rgba(48,21,17,.9); color:#fff; padding:12px 22px; border-radius:999px; font-size:17px; z-index:20; white-space:nowrap; }}
    .toast.show {{ opacity:1; transform:translateX(-50%) translateY(0); }}
    @media (max-width:720px) {{
      .phone {{ width:100vw; max-width:100vw; padding:28px 16px 22px; overflow:hidden; }}
      .topbar {{ grid-template-columns:42px minmax(0,1fr) 82px; }}
      .title {{ font-size:28px; }}
      .manage {{ min-width:0; width:64px; height:42px; font-size:0; gap:0; justify-self:end; }}
      .manage img {{ width:22px; height:22px; }}
      .summary,.search,.team-card,.recommend-card,.rule {{ width:100%; max-width:100%; min-width:0; }}
      .summary {{ grid-template-columns:minmax(0,1fr); gap:18px; padding:22px 18px; }}
      .summary-item {{ border-right:0; border-bottom:1px solid #ead4c5; padding:0 0 16px; }}
      .summary-item:last-child {{ border-bottom:0; }}
      .summary-copy {{ margin-top:12px; font-size:16px; }}
      .summary-title {{ font-size:18px; }}
      .summary-number {{ font-size:40px; margin-top:10px; }}
      .claim-link {{ text-align:left; font-size:16px; }}
      .search {{ height:54px; }}
      .search input {{ font-size:18px; }}
      .section-head h2 {{ font-size:25px; }}
      .sort,.all-leaders {{ font-size:16px; }}
      .copy,.section-head,.sort,.all-leaders {{ min-width:0; }}
      .team-main {{ grid-template-columns:82px minmax(0,1fr); gap:12px; align-items:start; }}
      .avatar,.recommend-card .avatar {{ width:74px; height:74px; }}
      .copy h3,.recommend-card .copy h3 {{ font-size:22px; }}
      .copy p,.recommend-card .copy p {{ font-size:15px; }}
      .enter {{ grid-column:1 / -1; width:126px; height:46px; justify-self:center; font-size:18px; margin-top:2px; }}
      .metrics {{ grid-template-columns:repeat(2,1fr); row-gap:10px; }}
      .metrics div {{ border-right:0; }}
      .metrics span {{ font-size:14px; }}
      .metrics b {{ font-size:22px; }}
      .team-foot {{ align-items:flex-start; flex-direction:column; font-size:14px; }}
      .pin-label {{ font-size:14px; height:30px; }}
      .recommend-card {{ grid-template-columns:74px 1fr; gap:12px; }}
      .recommend-card .join {{ grid-column:1 / -1; width:120px; height:44px; justify-self:center; font-size:17px; }}
      .recommend-card small {{ grid-column:1 / -1; text-align:center; font-size:13px; }}
      .rec-metrics {{ grid-template-columns:1fr 1fr; }}
      .rec-metrics span {{ font-size:13px; }}
      .rec-metrics b {{ font-size:18px; }}
      .rule {{ font-size:15px; padding:14px 16px; grid-template-columns:32px minmax(0,1fr); }}
      .rule button {{ grid-column:2; justify-self:start; margin-top:4px; }}
    }}
  </style>
</head>
<body>
  <main class="phone">
    <header class="topbar">
      <button class="back" data-action="back"><img src="my-teams-assets/icons/back.svg" alt="返回"></button>
      <h1 class="title">我的小队</h1>
      <button class="manage" data-action="manage-mode"><img src="my-teams-assets/icons/settings.svg" alt="">管理</button>
    </header>

    <section class="summary">
      <div class="summary-item">
        <div class="summary-title"><img src="my-teams-assets/icons/team.svg" alt="">已加入 <b>3</b> 个小队</div>
        <p class="summary-copy">你可以同时加入多个小队，<br>贡献和排名按小队分别计算。</p>
      </div>
      <div class="summary-item">
        <div class="summary-title"><img src="my-teams-assets/icons/star.svg" alt="">本月总贡献</div>
        <div class="summary-number">286 <small>分</small></div>
      </div>
      <div class="summary-item">
        <div class="summary-title"><img src="my-teams-assets/icons/gift.svg" alt="">待领取纪念品</div>
        <div class="summary-number" style="color:#23110d">1 <small>份</small></div>
        <div class="claim-link">查看领取 →</div>
      </div>
    </section>

    <label class="search"><img src="my-teams-assets/icons/search.svg" alt=""><input placeholder="搜索小队或带头人"></label>

    <section>
      <div class="section-head"><h2>已加入的小队</h2><button class="sort" data-action="sort">按最近活跃 <img src="my-teams-assets/icons/down.svg" alt=""></button></div>
      <div class="cards">
{joined_html}
      </div>
    </section>

    <section>
      <div class="section-head recommend-head"><h2>推荐加入的小队</h2><button class="all-leaders" data-action="leaders">查看全部带头人 〉</button></div>
      <div class="cards">
{recs_html}
      </div>
    </section>

    <section class="rule"><img src="my-teams-assets/icons/shield.svg" alt=""><span>温馨提示：退出小队不会影响已获得的证书，未结算的贡献将按规则处理。</span><button data-action="rules">查看规则说明 〉</button></section>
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
      if (event.target.closest('[data-action="back"]')) {{ location.href = 'team.html'; return; }}
      if (event.target.closest('[data-action="enter"]')) {{ location.href = 'team.html'; return; }}
      if (event.target.closest('[data-action="rules"]')) {{ location.href = 'rules.html'; return; }}
      if (event.target.closest('[data-action="leaders"]')) {{ location.href = 'index.html'; return; }}
      if (event.target.closest('[data-action="join"]')) {{
        const btn = event.target.closest('[data-action="join"]');
        btn.textContent = '已加入';
        btn.style.opacity = '.72';
        showToast('已加入小队');
        return;
      }}
      if (event.target.closest('[data-action="pin"]')) {{ showToast('已调整置顶'); return; }}
      if (event.target.closest('[data-action="exit"]')) {{ showToast('已打开退出确认'); return; }}
      if (event.target.closest('[data-action="sort"]')) {{ showToast('已按最近活跃排序'); return; }}
      if (event.target.closest('[data-action="manage-mode"]')) {{ showToast('管理模式已开启'); return; }}
    }});
  </script>
</body>
</html>
"""

(ROOT / "my-teams.html").write_text(html, encoding="utf-8")

team_path = ROOT / "team.html"
if team_path.exists():
    text = team_path.read_text(encoding="utf-8")
    hook = "if (e.target.closest('[data-action=\"manage\"]')) { location.href='my-teams.html'; return; }"
    if hook not in text:
        marker = "    document.addEventListener('click', e => { if (e.target.closest('[data-action=\"products\"]')"
        text = text.replace(marker, f"    document.addEventListener('click', e => {{ {hook} }});\n{marker}", 1)
    team_path.write_text(text, encoding="utf-8")

zip_path = BASE / "outputs/kanzhong-standard-mobile-suite.zip"
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
    for path in ROOT.rglob("*"):
        if path.is_file():
            zf.write(path, path.relative_to(ROOT.parent))

print(ROOT / "my-teams.html")
print(ASSETS)
