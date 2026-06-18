from pathlib import Path
import shutil
import zipfile

import clr

clr.AddReference("System.Drawing")
from System.Drawing import Bitmap, Rectangle  # noqa: E402
from System.Drawing.Imaging import ImageFormat  # noqa: E402


BASE = Path(__file__).resolve().parents[1]
REF = BASE / "outputs/kanzhong-complete-original-design-pngs/08-switch-team.png"
ROOT = BASE / "outputs/kanzhong-standard-mobile-suite"
ASSETS = ROOT / "switch-team-assets"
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

shutil.copy2(REF, ASSETS / "reference-08-switch-team.png")

avatar_crops = {
    "avatar-xiaofeng.png": (68, 378, 136, 136),
    "avatar-najie.png": (70, 720, 112, 112),
    "avatar-hongjie.png": (70, 982, 112, 112),
    "avatar-jinge.png": (70, 1278, 112, 112),
    "avatar-pangayi.png": (70, 1434, 112, 112),
    "avatar-zhouayi.png": (70, 1589, 112, 112),
}
for name, box in avatar_crops.items():
    crop_png(REF, IMG_DIR / name, box)

icons = {
    "close.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round"><path d="M12 12 36 36M36 12 12 36"/></svg>',
    "group.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 56 56" fill="none" stroke="#e8952f" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="21" cy="18" r="7"/><circle cx="36" cy="18" r="7"/><path d="M9 42c2-11 8-17 17-17s15 6 17 17"/><path d="M28 42c1-8 6-13 13-13 5 0 9 3 12 9"/></svg>',
    "search.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"><circle cx="21" cy="21" r="13"/><path d="m32 32 9 9"/></svg>',
    "crown.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42"><path d="M8 14l8 8 5-12 5 12 8-8-3 18H11L8 14Z" fill="#e8952f"/><circle cx="8" cy="14" r="3" fill="#f5b65a"/><circle cx="21" cy="10" r="3" fill="#f5b65a"/><circle cx="34" cy="14" r="3" fill="#f5b65a"/></svg>',
    "check.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42"><circle cx="21" cy="21" r="20" fill="#ff5a55"/><path d="m12 21 6 6 13-15" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "coin.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44"><circle cx="22" cy="22" r="17" fill="#f4a337"/><circle cx="22" cy="22" r="10" fill="#ffc76a"/><path d="m18 22 3 3 6-8" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "heart.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44"><path d="M22 36S8 28 8 17c0-6 4-9 9-9 3 0 5 2 5 4 1-2 3-4 6-4 5 0 9 3 9 9 0 11-15 19-15 19Z" fill="#ff5b55"/></svg>',
    "person.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44" fill="none" stroke="#7d91a4" stroke-width="3" stroke-linecap="round"><circle cx="22" cy="15" r="7"/><path d="M10 36c2-9 6-13 12-13s10 4 12 13"/></svg>',
    "bag.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44"><rect x="11" y="16" width="22" height="21" rx="4" fill="#77bd53"/><path d="M16 16c0-5 3-8 6-8s6 3 6 8" fill="none" stroke="#77bd53" stroke-width="3"/><path d="m17 26 4 4 7-9" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "info.svg": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 42" fill="none" stroke="#f0a037" stroke-width="3" stroke-linecap="round"><circle cx="21" cy="21" r="16"/><path d="M21 19v10M21 13h.1"/></svg>',
}
for name, text in icons.items():
    (ICON_DIR / name).write_text(text, encoding="utf-8")

html = r'''<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>切换小队</title>
  <style>
    *{box-sizing:border-box}body{margin:0;background:#fff6ef;color:#2b1510;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",Arial,sans-serif}button,input{font:inherit}button{border:0;background:transparent;cursor:pointer}.phone{width:min(100%,852px);min-height:100vh;margin:0 auto;padding:30px 42px 50px;background:linear-gradient(135deg,#fffaf6 0%,#fff 45%,#fff4eb 100%);overflow:hidden}.top{display:grid;grid-template-columns:80px 1fr 80px;align-items:center}.top h1{margin:0;text-align:center;font-size:35px;font-weight:950}.close{justify-self:end;width:52px;height:52px;color:#351914}.close img{width:52px;height:52px}.tip{margin:18px 0 24px;display:flex;align-items:center;justify-content:center;gap:14px;font-size:21px;color:#2f2724}.tip img{width:36px;height:36px}.search{height:72px;border:1px solid #e9d8cf;background:rgba(255,255,255,.92);border-radius:999px;display:flex;align-items:center;gap:14px;padding:0 24px;box-shadow:0 10px 24px rgba(123,67,39,.04)}.search img{width:34px;height:34px;color:#827773}.search input{width:100%;border:0;outline:0;background:transparent;font-size:24px;color:#3a302c}.search input::placeholder{color:#a59b96}.section-head{margin:34px 0 18px;display:flex;align-items:center;justify-content:space-between}.section-head h2{margin:0;font-size:30px;font-weight:950}.section-head h2 span{font-size:22px;color:#69615d;font-weight:500;margin-left:8px}.sort{font-size:22px;color:#5c504b}.team-list{display:grid;gap:16px}.team-card{position:relative;border:1px solid transparent;border-radius:16px;background:rgba(255,255,255,.96);box-shadow:0 12px 32px rgba(116,55,25,.08);padding:18px 22px 18px;overflow:hidden;transition:.25s}.team-card.active{border-color:#ff7874;background:linear-gradient(120deg,#fffdfb 0%,#fff7f4 100%)}.tag-ribbon{position:absolute;right:0;top:0;padding:10px 22px;border-radius:0 16px 0 18px;background:#fff0eb;color:#ef4f52;font-size:22px;font-weight:850}.card-main{display:grid;grid-template-columns:132px 1fr auto;gap:20px;align-items:center}.avatar-wrap{position:relative}.avatar{width:118px;height:118px;border-radius:50%;object-fit:cover;border:5px solid #fff;box-shadow:0 4px 14px rgba(70,30,15,.11)}.avatar-check{position:absolute;right:2px;bottom:7px;width:36px;height:36px}.team-name{display:flex;align-items:center;gap:12px;font-size:30px;font-weight:950;margin-bottom:10px}.leader{height:34px;border-radius:999px;border:1px solid #f1cfa8;background:#fff7ed;color:#d88926;font-size:20px;padding:0 10px;display:inline-flex;gap:5px;align-items:center}.leader img{width:22px;height:22px}.members{font-size:23px;color:#66605c}.switch-btn,.join-btn{width:166px;height:64px;border-radius:999px;font-size:25px;font-weight:950}.switch-btn{color:#fff;background:linear-gradient(135deg,#ff6964,#ef3034);box-shadow:0 12px 22px rgba(239,79,82,.17)}.outline{color:#ef4f52;background:#fff;border:1.5px solid #ef4f52}.stats{margin-top:16px;padding-top:16px;border-top:1px solid #eaded8;display:grid;grid-template-columns:repeat(4,1fr);align-items:center}.stat{min-height:66px;border-right:1px solid #e6d8d0;text-align:center}.stat:last-child{border-right:0}.stat label{display:flex;align-items:center;justify-content:center;gap:7px;color:#5f5652;font-size:20px;white-space:nowrap}.stat img{width:24px;height:24px}.stat b{display:block;margin-top:6px;font-size:30px}.stat b.red{color:#ef4f52}.recommend-card{display:grid;grid-template-columns:120px minmax(0,1fr) 142px 156px;gap:22px;align-items:center;border-radius:16px;background:rgba(255,255,255,.96);box-shadow:0 10px 28px rgba(116,55,25,.07);padding:18px 22px}.recommend-card .avatar{width:112px;height:112px;border-width:0}.rec-title h3{margin:0 0 8px;font-size:28px}.rec-title p{margin:0 0 12px;color:#6a625e;font-size:20px}.desc{display:inline-block;border-radius:999px;background:#fff3ed;color:#8a5f47;padding:5px 12px;font-size:18px;white-space:nowrap}.bonus{font-size:19px;color:#4e4541}.bonus b{display:block;margin-top:8px;color:#ef4f52;font-size:28px}.join-btn{color:#fff;background:linear-gradient(135deg,#ff6661,#ef3034);box-shadow:0 12px 22px rgba(239,79,82,.16)}.rule{margin-top:26px;height:56px;border-radius:12px;background:#fff6ed;display:flex;align-items:center;justify-content:center;gap:14px;color:#7a6b62;font-size:20px}.rule img{width:28px;height:28px}.rule a{color:#ef4f52;text-decoration:none;font-weight:850}.toast{position:fixed;left:50%;bottom:34px;transform:translateX(-50%) translateY(12px);opacity:0;background:rgba(45,25,18,.88);color:#fff;border-radius:999px;padding:10px 16px;transition:.2s;pointer-events:none}.toast.show{opacity:1;transform:translateX(-50%) translateY(0)}
    @media(max-width:680px){.phone{padding:36px 18px}.top{grid-template-columns:44px 1fr 44px}.top h1{font-size:28px}.tip{font-size:16px;justify-content:flex-start}.search{height:58px}.search input{font-size:18px}.section-head h2{font-size:24px}.sort{font-size:17px}.card-main{grid-template-columns:88px 1fr;gap:12px}.avatar{width:82px;height:82px;border-width:3px}.avatar-check{width:28px;height:28px}.team-name{font-size:22px}.leader{font-size:15px;height:26px}.members{font-size:17px}.switch-btn{grid-column:2;justify-self:end;width:124px;height:46px;font-size:18px;margin-top:-16px}.tag-ribbon{font-size:17px;padding:8px 14px}.stats{grid-template-columns:repeat(2,1fr);gap:10px}.stat{border-right:0}.stat label{font-size:15px}.stat b{font-size:24px}.recommend-card{grid-template-columns:78px 1fr 118px;gap:12px}.recommend-card .avatar{width:74px;height:74px}.rec-title h3{font-size:21px}.rec-title p,.bonus{font-size:15px}.desc{font-size:13px}.bonus b{font-size:21px}.join-btn{grid-column:3;width:108px;height:44px;font-size:17px}}
  </style>
</head>
<body>
  <main class="phone">
    <header class="top"><span></span><h1>切换小队</h1><button class="close" data-link="team.html"><img src="switch-team-assets/icons/close.svg" alt=""></button></header>
    <div class="tip"><img src="switch-team-assets/icons/group.svg" alt="">你可以同时加入多个小队，贡献和排名按小队分别计算。</div>
    <label class="search"><img src="switch-team-assets/icons/search.svg" alt=""><input placeholder="搜索带头人或小队"></label>

    <section>
      <div class="section-head"><h2>我已加入的小队 <span>(3)</span></h2><button class="sort" data-action="sort">按最近活跃⌄</button></div>
      <div class="team-list joined-list">
        <article class="team-card active" data-team="小凤小队">
          <div class="tag-ribbon">按需小队</div>
          <div class="card-main"><div class="avatar-wrap"><img class="avatar" src="switch-team-assets/images/avatar-xiaofeng.png" alt=""><img class="avatar-check" src="switch-team-assets/icons/check.svg" alt=""></div><div><div class="team-name">小凤小队 <span class="leader"><img src="switch-team-assets/icons/crown.svg" alt="">队长</span></div><div class="members">128位队员</div></div><button class="switch-btn" data-action="switch">切换进入</button></div>
          <div class="stats"><div class="stat"><label><img src="switch-team-assets/icons/coin.svg" alt="">本月奖励池</label><b class="red">¥8,000</b></div><div class="stat"><label><img src="switch-team-assets/icons/heart.svg" alt="">我的贡献</label><b>128</b></div><div class="stat"><label><img src="switch-team-assets/icons/person.svg" alt="">我的排名</label><b>12</b></div><div class="stat"><label><img src="switch-team-assets/icons/bag.svg" alt="">活动产品</label><b>8/10</b></div></div>
        </article>
        <article class="team-card" data-team="娜姐小队">
          <div class="card-main"><div class="avatar-wrap"><img class="avatar" src="switch-team-assets/images/avatar-najie.png" alt=""></div><div><div class="team-name">娜姐小队 <span class="leader"><img src="switch-team-assets/icons/crown.svg" alt="">队长</span></div><div class="members">96位队员</div></div><button class="switch-btn outline" data-action="switch">切换进入</button></div>
          <div class="stats"><div class="stat"><label><img src="switch-team-assets/icons/coin.svg" alt="">本月奖励池</label><b class="red">¥4,200</b></div><div class="stat"><label><img src="switch-team-assets/icons/heart.svg" alt="">我的贡献</label><b>86</b></div><div class="stat"><label><img src="switch-team-assets/icons/person.svg" alt="">我的排名</label><b>18</b></div><div class="stat"><label><img src="switch-team-assets/icons/bag.svg" alt="">活动产品</label><b>6/10</b></div></div>
        </article>
        <article class="team-card" data-team="红姐小队">
          <div class="card-main"><div class="avatar-wrap"><img class="avatar" src="switch-team-assets/images/avatar-hongjie.png" alt=""></div><div><div class="team-name">红姐小队 <span class="leader"><img src="switch-team-assets/icons/crown.svg" alt="">队长</span></div><div class="members">72位队员</div></div><button class="switch-btn outline" data-action="switch">切换进入</button></div>
          <div class="stats"><div class="stat"><label><img src="switch-team-assets/icons/coin.svg" alt="">本月奖励池</label><b class="red">¥3,500</b></div><div class="stat"><label><img src="switch-team-assets/icons/heart.svg" alt="">我的贡献</label><b>72</b></div><div class="stat"><label><img src="switch-team-assets/icons/person.svg" alt="">我的排名</label><b>25</b></div><div class="stat"><label><img src="switch-team-assets/icons/bag.svg" alt="">活动产品</label><b>5/10</b></div></div>
        </article>
      </div>
    </section>

    <section>
      <div class="section-head"><h2>推荐加入的小队</h2></div>
      <div class="team-list">
        <article class="recommend-card"><img class="avatar" src="switch-team-assets/images/avatar-jinge.png" alt=""><div class="rec-title"><h3>金哥小队 <span class="leader"><img src="switch-team-assets/icons/crown.svg" alt="">队长</span></h3><p>96位队员</p><span class="desc">擅长美妆个护，认真分享不踩雷</span></div><div class="bonus">本月奖励池<b>¥4,500</b></div><button class="join-btn" data-action="join">加入小队</button></article>
        <article class="recommend-card"><img class="avatar" src="switch-team-assets/images/avatar-pangayi.png" alt=""><div class="rec-title"><h3>胖阿姨小队 <span class="leader"><img src="switch-team-assets/icons/crown.svg" alt="">队长</span></h3><p>110位队员</p><span class="desc">注重生活好物，实用主义分享家</span></div><div class="bonus">本月奖励池<b>¥3,800</b></div><button class="join-btn" data-action="join">加入小队</button></article>
        <article class="recommend-card"><img class="avatar" src="switch-team-assets/images/avatar-zhouayi.png" alt=""><div class="rec-title"><h3>周阿姨小队 <span class="leader"><img src="switch-team-assets/icons/crown.svg" alt="">队长</span></h3><p>85位队员</p><span class="desc">家居厨房达人，爱用会分享</span></div><div class="bonus">本月奖励池<b>¥3,600</b></div><button class="join-btn" data-action="join">加入小队</button></article>
      </div>
    </section>
    <div class="rule"><img src="switch-team-assets/icons/info.svg" alt="">同一产品只能由一个小队录入，详情见 <a href="index.html">规则说明</a> 〉</div>
  </main>
  <div class="toast" id="toast"></div>
  <script>
    const toast=document.getElementById('toast');function showToast(t){toast.textContent=t;toast.classList.add('show');clearTimeout(window.__t);window.__t=setTimeout(()=>toast.classList.remove('show'),1500)}
    document.addEventListener('click',e=>{const link=e.target.closest('[data-link]');if(link){location.href=link.dataset.link;return}const btn=e.target.closest('[data-action]');if(!btn)return;if(btn.dataset.action==='switch'){document.querySelectorAll('.joined-list .team-card').forEach(card=>{card.classList.remove('active');card.querySelector('.avatar-check')?.remove();const b=card.querySelector('.switch-btn');b.classList.add('outline');});const card=btn.closest('.team-card');card.classList.add('active');card.querySelector('.avatar-wrap').insertAdjacentHTML('beforeend','<img class="avatar-check" src="switch-team-assets/icons/check.svg" alt="">');btn.classList.remove('outline');showToast('已切换到'+card.dataset.team);}else if(btn.dataset.action==='join'){btn.textContent='已加入';btn.style.background='linear-gradient(135deg,#ffb2ae,#ff6b66)';showToast('已加入小队');}else{showToast('已切换排序方式');}});
  </script>
</body>
</html>'''

(ROOT / "switch-team.html").write_text(html, encoding="utf-8")
(ASSETS / "asset-manifest.txt").write_text(
    "\n".join(
        ["reference-08-switch-team.png"]
        + [f"images/{p.name}" for p in sorted(IMG_DIR.glob("*"))]
        + [f"icons/{p.name}" for p in sorted(ICON_DIR.glob("*"))]
    ),
    encoding="utf-8",
)

team_html = ROOT / "team.html"
if team_html.exists():
    text = team_html.read_text(encoding="utf-8")
    marker = "document.addEventListener('click',"
    if marker in text and "switch-team.html" not in text:
        text = text.replace(
            marker,
            "document.addEventListener('click', e => { if (e.target.closest('[data-action=\"switch\"]')) { location.href='switch-team.html'; return; } });\n    "
            + marker,
            1,
        )
        team_html.write_text(text, encoding="utf-8")

zip_path = BASE / "outputs/kanzhong-standard-mobile-suite.zip"
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
    for path in ROOT.rglob("*"):
        if path.is_file():
            zf.write(path, path.relative_to(ROOT.parent))

print("switch team html:", ROOT / "switch-team.html")
print("assets:", ASSETS)
print("zip:", zip_path, zip_path.stat().st_size)
