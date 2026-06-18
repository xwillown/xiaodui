from pathlib import Path
import shutil
import subprocess
import zipfile

ROOT = Path("outputs/kanzhong-standard-mobile-suite")
REF = Path("outputs/kanzhong-complete-original-design-pngs/01-home.png")
ASSET_ROOT = ROOT / "home-assets"
IMG_DIR = ASSET_ROOT / "images"
ICON_DIR = ASSET_ROOT / "icons"
SUITE_ICON_DIR = ROOT / "icons"
ZIP_PATH = ROOT.parent / "kanzhong-standard-mobile-suite.zip"


def crop_png(source, dest, box):
    import clr

    clr.AddReference("System.Drawing")
    import System.Drawing as Drawing

    src = Drawing.Bitmap(str(source.resolve()))
    rect = Drawing.Rectangle(*box)
    bmp = src.Clone(rect, src.PixelFormat)
    dest.parent.mkdir(parents=True, exist_ok=True)
    bmp.Save(str(dest.resolve()), Drawing.Imaging.ImageFormat.Png)
    bmp.Dispose()
    src.Dispose()


def copy_svg(name):
    src = SUITE_ICON_DIR / name
    if src.exists():
        shutil.copyfile(src, ICON_DIR / name)


for path in [IMG_DIR, ICON_DIR]:
    path.mkdir(parents=True, exist_ok=True)

shutil.copyfile(REF, ASSET_ROOT / "reference-01-home.png")

# Crops are from the confirmed 853x1844 homepage design.
crop_png(REF, IMG_DIR / "brand-logo.png", (28, 22, 220, 62))
crop_png(REF, IMG_DIR / "notify-button.png", (558, 22, 66, 66))
crop_png(REF, IMG_DIR / "rule-button.png", (636, 24, 188, 58))
crop_png(REF, ICON_DIR / "feature-pool.png", (29, 291, 82, 82))
crop_png(REF, ICON_DIR / "feature-cert.png", (278, 291, 82, 82))
crop_png(REF, ICON_DIR / "feature-gift.png", (493, 291, 82, 82))
crop_png(REF, IMG_DIR / "souvenir-banner.png", (30, 398, 793, 268))
crop_png(REF, IMG_DIR / "souvenir-product.png", (388, 398, 435, 268))
crop_png(REF, ICON_DIR / "rule-shield.png", (52, 1658, 70, 70))

avatars = {
    "leader-xiaofeng.png": (50, 782, 92, 92),
    "leader-jinge.png": (481, 782, 92, 92),
    "leader-najie.png": (51, 988, 92, 92),
    "leader-pangayi.png": (481, 988, 92, 92),
    "leader-zhouayi.png": (51, 1195, 92, 92),
    "leader-hongjie.png": (481, 1195, 92, 92),
    "leader-xuhong.png": (51, 1402, 92, 92),
    "leader-lengmei.png": (481, 1402, 92, 92),
}
for name, box in avatars.items():
    crop_png(REF, IMG_DIR / name, box)

for svg in [
    "home.svg",
    "team.svg",
    "bag.svg",
    "mine-active.svg",
    "chevron.svg",
    "bell.svg",
    "info.svg",
]:
    copy_svg(svg)

benefit_svgs = {
    "feature-pool-clean.svg": """<svg xmlns="http://www.w3.org/2000/svg" width="88" height="88" viewBox="0 0 88 88" preserveAspectRatio="xMidYMid meet">
  <circle cx="44" cy="44" r="36" fill="none" stroke="#f3ddc6" stroke-width="1.5"/>
  <path d="M44 18c8.5 4.8 14.8 6 20 7.1v15.2c0 14.6-7.6 24.7-20 31.2-12.4-6.5-20-16.6-20-31.2V25.1c5.2-1.1 11.5-2.3 20-7.1Z" fill="#e7a24d"/>
  <path d="M44 24.4c6.5 3.2 10.9 4.2 14.8 5.1v11.8c0 10.7-5.4 18.3-14.8 23.5-9.4-5.2-14.8-12.8-14.8-23.5V29.5c3.9-.9 8.3-1.9 14.8-5.1Z" fill="#d98c33"/>
  <path d="m36.5 43.2 5.1 5.3 11.8-13" fill="none" stroke="#fff" stroke-width="4.8" stroke-linecap="round" stroke-linejoin="round"/>
</svg>""",
    "feature-cert-clean.svg": """<svg xmlns="http://www.w3.org/2000/svg" width="88" height="88" viewBox="0 0 88 88" preserveAspectRatio="xMidYMid meet">
  <circle cx="44" cy="44" r="36" fill="none" stroke="#f3ddc6" stroke-width="1.5"/>
  <rect x="26" y="20" width="35" height="45" rx="6" fill="#e7a24d"/>
  <rect x="31" y="27" width="25" height="31" rx="2" fill="#e7a24d"/>
  <path d="M35 34h16M35 43h16M35 52h10" stroke="#fff" stroke-width="3.4" stroke-linecap="round"/>
  <circle cx="59" cy="59" r="10" fill="#d98c33" stroke="#fff" stroke-width="3.2"/>
  <path d="M54.8 67.2 51.5 73l7.5-2.7 7.5 2.7-3.4-5.8" fill="#d98c33"/>
  <path d="m55.5 59 2.4 2.4 5-5.4" fill="none" stroke="#fff" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/>
</svg>""",
    "feature-gift-clean.svg": """<svg xmlns="http://www.w3.org/2000/svg" width="88" height="88" viewBox="0 0 88 88" preserveAspectRatio="xMidYMid meet">
  <circle cx="44" cy="44" r="36" fill="none" stroke="#f3ddc6" stroke-width="1.5"/>
  <path d="M24 38h40v10H24z" fill="#eda94f"/>
  <path d="M28 48h32v24H28z" fill="#df8f35"/>
  <path d="M41 38h6v34h-6z" fill="#fff3df" opacity=".95"/>
  <path d="M24 38h40v10H24z" fill="none" stroke="#d98c33" stroke-width="1.5"/>
  <path d="M31.5 31.3c0-6.8 9.3-6.3 12.5 6.7-8.6-.7-12.5-3.5-12.5-6.7Z" fill="none" stroke="#d98c33" stroke-width="4.4" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M56.5 31.3c0-6.8-9.3-6.3-12.5 6.7 8.6-.7 12.5-3.5 12.5-6.7Z" fill="none" stroke="#d98c33" stroke-width="4.4" stroke-linecap="round" stroke-linejoin="round"/>
</svg>""",
}
for name, svg_text in benefit_svgs.items():
    (ICON_DIR / name).write_text(svg_text, encoding="utf-8")

teams = [
    ("小凤小队", "leader-xiaofeng.png", "¥5,000", "128人活跃", "6/10  本月活动"),
    ("金哥小队", "leader-jinge.png", "¥4,500", "96人活跃", "5/10  本月活动"),
    ("娜姐小队", "leader-najie.png", "¥4,200", "142人活跃", "7/10  本月活动"),
    ("胖阿姨小队", "leader-pangayi.png", "¥3,800", "110人活跃", "6/10  本月活动"),
    ("周阿姨小队", "leader-zhouayi.png", "¥3,600", "85人活跃", "5/10  本月活动"),
    ("红姐小队", "leader-hongjie.png", "¥3,500", "98人活跃", "6/10  本月活动"),
    ("徐红小队", "leader-xuhong.png", "¥3,300", "76人活跃", "4/10  本月活动"),
    ("冷眉小队", "leader-lengmei.png", "¥3,200", "64人活跃", "5/10  本月活动"),
]

team_cards = "\n".join(
    f"""      <article class="team-card{' extra-team' if index >= 6 else ''}">
        <img class="avatar" src="home-assets/images/{avatar}" alt="{name}队长头像">
        <div class="team-body">
          <div class="team-name-row"><h3>{name}</h3><span class="captain">♛ 队长</span></div>
          <div class="reward-row"><span>奖励池</span><b>{money}</b></div>
          <div class="team-action-row"><div class="team-meta"><span class="person">{active}</span><span class="activity">{activity}</span></div><button class="join-btn" type="button">加入小队</button></div>
        </div>
        <button class="join-btn" type="button">加入小队</button>
      </article>"""
    for index, (name, avatar, money, active, activity) in enumerate(teams)
)

html = f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>看中小队-首页</title>
  <style>
    * {{ box-sizing: border-box; }}
    html, body {{ width: 100%; min-height: 100%; margin: 0; overflow-x: hidden; }}
    body {{
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Microsoft YaHei", sans-serif;
      color: #32160f;
      background: #fff7f1;
    }}
    button {{ border: 0; font: inherit; cursor: pointer; -webkit-tap-highlight-color: transparent; }}
    .phone {{
      width: 100%;
      max-width: 640px;
      min-height: 100svh;
      margin: 0 auto;
      padding: clamp(18px, 4.8vw, 30px) clamp(16px, 4vw, 30px) 88px;
      background:
        radial-gradient(circle at 90% 8%, rgba(245, 187, 153, .35), transparent 170px),
        linear-gradient(180deg, #fff8f3 0%, #fffdfb 52%, #fff9f4 100%);
      position: relative;
    }}
    .topbar {{ display: flex; align-items: flex-start; justify-content: space-between; gap: 14px; }}
    .brand {{ width: clamp(172px, 28vw, 220px); height: auto; object-fit: contain; }}
    .top-actions {{ display: flex; align-items: center; gap: clamp(8px, 2.4vw, 14px); flex: 0 0 auto; }}
    .notify {{
      width: clamp(46px, 7.4vw, 58px);
      height: clamp(46px, 7.4vw, 58px);
      padding: 0;
      border-radius: 50%;
      display: grid;
      place-items: center;
      background: rgba(255, 250, 246, .72);
      box-shadow: inset 0 0 0 1px #f0ded6;
      position: relative;
      overflow: visible;
    }}
    .notify img {{ width: clamp(27px, 4.5vw, 34px); height: clamp(27px, 4.5vw, 34px); object-fit: contain; display: block; }}
    .notify .badge {{
      position: absolute;
      right: -3px;
      top: -7px;
      width: 24px;
      height: 24px;
      border: 2px solid #fff9f4;
      border-radius: 50%;
      display: grid;
      place-items: center;
      color: #fff;
      background: #ff5e62;
      font-size: 13px;
      line-height: 1;
      font-weight: 900;
    }}
    .rule-btn {{
      width: clamp(128px, 25vw, 178px);
      height: clamp(40px, 7vw, 54px);
      padding: 0 clamp(13px, 2.5vw, 20px);
      border-radius: 999px;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 8px;
      color: #4a2118;
      background: rgba(70, 37, 24, .055);
      box-shadow: inset 0 0 0 1px rgba(255,255,255,.45);
      font-size: clamp(17px, 3vw, 24px);
      font-weight: 900;
      white-space: nowrap;
    }}
    .rule-btn::before {{
      content: "!";
      width: clamp(18px, 3.5vw, 24px);
      height: clamp(18px, 3.5vw, 24px);
      border: 2px solid currentColor;
      border-radius: 50%;
      display: grid;
      place-items: center;
      font-size: .75em;
      line-height: 1;
      font-weight: 950;
    }}
    .hero {{ margin-top: clamp(42px, 7vw, 56px); }}
    .hero h1 {{ margin: 0; font-size: clamp(32px, 6vw, 44px); line-height: 1.18; font-weight: 950; letter-spacing: 0; color: #3b150d; }}
    .hero p {{ margin: 22px 0 0; max-width: 455px; font-size: clamp(17px, 3.2vw, 23px); line-height: 1.75; color: #645550; }}
    .benefits {{ display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: clamp(10px, 2vw, 22px); margin-top: clamp(24px, 4.2vw, 36px); }}
    .benefit {{
      --benefit-icon: clamp(48px, 8vw, 66px);
      display: grid;
      grid-template-columns: var(--benefit-icon) minmax(0, 1fr);
      gap: clamp(10px, 2vw, 16px);
      align-items: center;
    }}
    .benefit img {{
      display: block;
      width: var(--benefit-icon) !important;
      height: var(--benefit-icon) !important;
      min-width: var(--benefit-icon);
      max-width: var(--benefit-icon);
      max-height: var(--benefit-icon);
      aspect-ratio: 1 / 1;
      object-fit: contain;
      object-position: center;
      flex-shrink: 0;
      transform: none;
    }}
    .benefit b {{ display: block; font-size: clamp(16px, 3vw, 21px); line-height: 1.2; font-weight: 500; color: #604a42; }}
    .benefit span {{ display: block; margin-top: 4px; font-size: clamp(15px, 2.7vw, 19px); color: #604a42; }}
    .promo {{
      margin-top: clamp(28px, 4.5vw, 36px);
      min-height: clamp(170px, 31vw, 215px);
      border: 1px solid #efcfbd;
      border-radius: 18px;
      overflow: hidden;
      position: relative;
      background:
        linear-gradient(90deg, rgba(255,248,239,.98) 0%, rgba(255,246,237,.94) 46%, rgba(255,246,237,.2) 100%),
        #fff6ed;
      box-shadow: 0 12px 30px rgba(116, 55, 25, .08);
    }}
    .promo-art {{
      position: absolute;
      right: 0;
      top: 0;
      width: 55%;
      height: 100%;
      object-fit: cover;
      object-position: center;
      z-index: 0;
    }}
    .promo::before {{
      content: "";
      position: absolute;
      inset: 0;
      z-index: 1;
      pointer-events: none;
      background: linear-gradient(90deg, rgba(255,248,239,1) 0%, rgba(255,248,239,.96) 38%, rgba(255,248,239,.45) 54%, rgba(255,248,239,0) 78%);
    }}
    .promo-copy {{
      position: relative;
      z-index: 2;
      width: 58%;
      padding: clamp(20px, 3.8vw, 30px) 0 clamp(18px, 3.2vw, 24px) clamp(20px, 3.8vw, 30px);
    }}
    .promo-kicker {{ color: #8c3d20; font-size: clamp(15px, 2.8vw, 19px); font-weight: 850; }}
    .promo-title {{ margin: clamp(14px, 2.6vw, 20px) 0 clamp(12px, 2.2vw, 16px); color: #6b2116; font-size: clamp(24px, 4.7vw, 32px); line-height: 1.18; font-weight: 950; }}
    .promo-desc {{ margin: 0 0 clamp(13px, 2.4vw, 17px); color: #7a584d; font-size: clamp(14px, 2.7vw, 18px); line-height: 1.45; }}
    .claim-btn {{
      height: clamp(34px, 6vw, 42px);
      padding: 0 clamp(13px, 2.5vw, 18px);
      border: 1px solid #c98f58;
      border-radius: 999px;
      background: rgba(255, 248, 237, .88);
      color: #8a461d;
      font-size: clamp(14px, 2.6vw, 18px);
      font-weight: 850;
      white-space: nowrap;
    }}
    .section-head {{ display: flex; align-items: flex-end; justify-content: space-between; gap: 12px; margin: clamp(30px, 5vw, 38px) 0 18px; }}
    .section-head h2 {{ margin: 0; font-size: clamp(24px, 4.6vw, 32px); line-height: 1.15; font-weight: 950; color: #24130f; }}
    .section-head span {{ color: #918783; font-size: clamp(15px, 2.7vw, 20px); white-space: nowrap; }}
    .team-grid {{ display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: clamp(12px, 2.3vw, 16px); }}
    .team-card {{
      min-height: clamp(126px, 20vw, 150px);
      border: 1px solid #f2ded3;
      border-radius: 16px;
      background: rgba(255,255,255,.9);
      box-shadow: 0 10px 24px rgba(99, 45, 24, .055);
      display: grid;
      grid-template-columns: clamp(64px, 10vw, 78px) minmax(0, 1fr);
      grid-template-rows: 1fr auto;
      gap: 0 clamp(12px, 2vw, 18px);
      padding: clamp(12px, 2.1vw, 16px) clamp(12px, 2.1vw, 16px) clamp(54px, 8.5vw, 62px);
      position: relative;
      overflow: hidden;
      transition: transform .18s ease, border-color .18s ease, background .18s ease, box-shadow .18s ease;
    }}
    .team-card::after {{
      content: "";
      position: absolute;
      inset: 0;
      border-radius: inherit;
      pointer-events: none;
      opacity: 0;
      box-shadow: inset 0 0 0 2px rgba(255, 255, 255, .78);
      transition: opacity .18s ease;
    }}
    .team-card.joined {{
      border-color: rgba(239, 79, 82, .72);
      background:
        linear-gradient(135deg, rgba(255, 245, 242, .98), rgba(255, 255, 255, .92)),
        rgba(255,255,255,.94);
      box-shadow: 0 14px 30px rgba(239, 79, 82, .14);
      transform: translateY(-2px);
    }}
    .team-card.joined::before {{
      content: "已加入";
      position: absolute;
      top: 0;
      right: 0;
      height: 28px;
      min-width: 68px;
      padding: 0 10px;
      border-radius: 0 16px 0 14px;
      display: grid;
      place-items: center;
      color: #fff;
      background: linear-gradient(135deg, #ff8a84, #ef4f52);
      font-size: 13px;
      font-weight: 900;
      letter-spacing: 0;
      box-shadow: 0 8px 18px rgba(239, 79, 82, .18);
      z-index: 1;
    }}
    .team-card.joined::after {{ opacity: 1; }}
    .avatar {{ width: clamp(64px, 10vw, 78px); height: clamp(64px, 10vw, 78px); border-radius: 50%; object-fit: cover; grid-row: 1 / 3; box-shadow: 0 4px 10px rgba(67, 35, 20, .12); }}
    .team-name-row {{ display: flex; align-items: center; gap: 8px; min-width: 0; }}
    .team-name-row h3 {{ margin: 0; min-width: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; font-size: clamp(17px, 2.8vw, 22px); line-height: 1.2; font-weight: 950; color: #1d1412; }}
    .captain {{ flex: 0 0 auto; color: #e8a14b; font-size: clamp(12px, 2vw, 15px); white-space: nowrap; }}
    .reward-row {{ margin-top: clamp(8px, 1.5vw, 11px); font-size: clamp(14px, 2.2vw, 16px); color: #3b2a25; }}
    .reward-row b {{ margin-left: 8px; color: #ff4f4d; font-size: clamp(22px, 3.4vw, 27px); line-height: 1; font-weight: 500; }}
    .team-meta {{ grid-column: 1 / 2; align-self: end; color: #908985; font-size: clamp(12px, 2vw, 15px); line-height: 1.55; }}
    .team-meta span {{ display: block; white-space: nowrap; }}
    .team-meta span::before {{ display: inline-block; width: 18px; color: #a6a09d; }}
    .team-meta .person::before {{ content: "♙"; }}
    .team-meta .activity::before {{ content: "♧"; }}
    .join-btn {{
      grid-column: 2 / 3;
      align-self: end;
      justify-self: end;
      min-width: clamp(92px, 15vw, 116px);
      height: clamp(38px, 6.5vw, 46px);
      border-radius: 999px;
      color: #fff;
      background: linear-gradient(135deg, #ff7872, #ef4e51);
      box-shadow: 0 10px 20px rgba(255, 81, 77, .18);
      font-size: clamp(16px, 2.6vw, 19px);
      font-weight: 900;
    }}
    .join-btn.joined {{ background: linear-gradient(135deg, #f5b25d, #e89131); box-shadow: 0 10px 20px rgba(232,145,49,.18); }}
    .team-card > .join-btn {{ display: none; }}
    .team-card {{ grid-template-rows: auto; align-items: start; }}
    .avatar {{ grid-row: auto; }}
    .team-body {{ min-width: 0; }}
    .team-action-row {{
      grid-column: 1 / 3;
      position: absolute;
      left: clamp(14px, 2.2vw, 18px);
      right: clamp(14px, 2.2vw, 18px);
      bottom: clamp(12px, 2vw, 16px);
      z-index: 2;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      margin-top: 0;
      margin-left: 0;
    }}
    .team-action-row .team-meta {{
      display: grid;
      gap: 2px;
      align-items: center;
      min-width: 0;
      font-size: clamp(12px, 1.9vw, 14px);
      line-height: 1.35;
    }}
    .team-action-row .team-meta span {{ display: inline-flex; align-items: center; white-space: nowrap; }}
    .team-action-row .team-meta span::before {{ width: 13px; }}
    .team-action-row .join-btn {{
      min-width: clamp(78px, 12.6vw, 102px);
      height: clamp(36px, 5.8vw, 42px);
      font-size: clamp(14px, 2.2vw, 17px);
      flex: 0 0 auto;
    }}
    .more-wrap {{ display: flex; justify-content: center; margin: 13px 0 0; }}
    .more {{
      min-width: 252px;
      height: 45px;
      border-radius: 999px;
      background: #f8f5f3;
      color: #6c615d;
      font-size: 17px;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 8px;
      white-space: nowrap;
      line-height: 1;
      transition: background .18s ease, color .18s ease, box-shadow .18s ease;
    }}
    .more.expanded {{
      background: #fff0ee;
      color: #ef4f52;
      box-shadow: 0 8px 18px rgba(239,79,82,.08);
    }}
    .more-arrow {{
      width: 9px;
      height: 9px;
      border-right: 1.5px solid currentColor;
      border-bottom: 1.5px solid currentColor;
      transform: rotate(45deg) translateY(-2px);
      flex: 0 0 auto;
      transition: transform .18s ease;
    }}
    .more.expanded .more-arrow {{
      transform: rotate(225deg) translate(-1px, -1px);
    }}
    .team-card.extra-team {{
      display: none;
    }}
    .team-grid.expanded .team-card.extra-team {{
      display: grid;
    }}
    .rule-card {{
      margin-top: 16px;
      min-height: 84px;
      display: grid;
      grid-template-columns: 72px minmax(0, 1fr) auto;
      align-items: center;
      gap: 14px;
      padding: 12px 20px;
      border-radius: 18px;
      background: linear-gradient(90deg, #eef8df, #faffee);
    }}
    .rule-card img {{ width: 58px; height: 58px; object-fit: contain; }}
    .rule-card h3 {{ margin: 0 0 4px; font-size: clamp(18px, 3vw, 22px); }}
    .rule-card p {{ margin: 0; color: #6f7568; font-size: clamp(14px, 2.5vw, 18px); line-height: 1.45; }}
    .rule-card button {{ background: transparent; color: #6a9428; font-size: clamp(16px, 2.8vw, 21px); white-space: nowrap; }}
    .bottom {{
      position: fixed;
      left: 50%;
      bottom: 0;
      transform: translateX(-50%);
      width: 100%;
      max-width: 640px;
      height: 72px;
      border-top: 1px solid #eadbd2;
      background: rgba(255,255,255,.95);
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      z-index: 10;
    }}
    .nav {{ display: grid; place-items: center; align-content: center; gap: 4px; color: #544842; text-decoration: none; font-size: 12px; background: transparent; }}
    .nav img {{ width: 25px; height: 25px; object-fit: contain; }}
    .nav.active {{ color: #ef4f52; font-weight: 900; }}
    .toast {{ position: fixed; left: 50%; bottom: 88px; transform: translateX(-50%) translateY(12px); opacity: 0; pointer-events: none; background: rgba(45, 25, 18, .88); color: #fff; border-radius: 999px; padding: 10px 16px; transition: .2s; z-index: 20; }}
    .toast.show {{ opacity: 1; transform: translateX(-50%) translateY(0); }}
    .modal-backdrop {{ position: fixed; inset: 0; display: none; align-items: center; justify-content: center; background: rgba(50,25,15,.28); padding: 22px; z-index: 30; }}
    .modal-backdrop.open {{ display: flex; }}
    .modal {{ width: min(92vw, 360px); border-radius: 20px; background: #fffaf5; padding: 22px 20px; box-shadow: 0 24px 70px rgba(62, 27, 14, .2); }}
    .modal h3 {{ margin: 0 0 12px; font-size: 22px; text-align: center; }}
    .modal p {{ color: #68534d; line-height: 1.7; }}
    .modal button {{ width: 100%; height: 42px; border-radius: 999px; color: white; background: #ef4f52; font-weight: 900; }}
    @media (max-width: 520px) {{
      .phone {{ padding-left: 14px; padding-right: 14px; }}
      .topbar {{ align-items: center; }}
      .brand {{ width: 160px; }}
      .rule-btn {{ width: 120px; }}
      .hero {{ margin-top: 36px; }}
      .benefits {{ gap: 6px; }}
      .benefit {{ --benefit-icon: 42px; gap: 6px; }}
      .benefit b {{ font-size: 14px; }}
      .benefit span {{ font-size: 13px; }}
      .team-grid {{ gap: 10px; }}
      .team-card {{ grid-template-columns: 64px minmax(0, 1fr); padding: 12px; min-height: 132px; }}
      .avatar {{ width: 62px; height: 62px; }}
      .team-name-row h3 {{ font-size: 17px; }}
      .captain {{ font-size: 12px; }}
      .reward-row b {{ font-size: 20px; }}
      .team-meta {{ font-size: 12px; }}
      .join-btn {{ min-width: 88px; height: 38px; font-size: 15px; }}
      .team-action-row {{ gap: 6px; }}
      .team-action-row .team-meta {{ gap: 1px; font-size: 11px; }}
      .team-action-row .team-meta {{ justify-items: start; }}
      .team-action-row .team-meta span::before {{ width: 10px; }}
      .team-action-row .join-btn {{ min-width: 74px; height: 34px; font-size: 13px; padding: 0 10px; }}
      .rule-card {{ grid-template-columns: 54px minmax(0,1fr); }}
      .rule-card button {{ grid-column: 2; justify-self: start; }}
    }}
    @media (max-width: 380px) {{
      .team-grid {{ grid-template-columns: 1fr; }}
      .section-head {{ display: block; }}
      .section-head span {{ display: block; margin-top: 5px; }}
      .benefits {{ grid-template-columns: 1fr; }}
      .benefit {{ --benefit-icon: 48px; }}
    }}
  </style>
</head>
<body>
  <main class="phone">
    <header class="topbar">
      <img class="brand" src="home-assets/images/brand-logo.png" alt="看中小队 一起选好物">
      <div class="top-actions">
        <button class="notify" type="button" data-action="notify" aria-label="通知 3 条"><img src="home-assets/icons/bell.svg" alt=""><span class="badge">3</span></button>
        <button class="rule-btn" type="button" data-modal="rules" aria-label="规则说明">规则说明</button>
      </div>
    </header>

    <section class="hero">
      <h1>选一个熟悉的带头人加入</h1>
      <p>跟着小队一起推荐好物、写真 实反馈，<br>解锁证书和小队纪念品。</p>
      <div class="benefits">
        <div class="benefit"><img src="home-assets/icons/feature-pool-clean.svg" alt=""><div><b>小队奖励池</b><span>每月分配</span></div></div>
        <div class="benefit"><img src="home-assets/icons/feature-cert-clean.svg" alt=""><div><b>荣誉证书</b><span>队长认可</span></div></div>
        <div class="benefit"><img src="home-assets/icons/feature-gift-clean.svg" alt=""><div><b>小队纪念品</b><span>专属礼遇</span></div></div>
      </div>
    </section>

    <section class="promo">
      <img class="promo-art" src="home-assets/images/souvenir-product.png" alt="">
      <div class="promo-copy">
        <div class="promo-kicker">🎁 本月小队纪念品</div>
        <h2 class="promo-title">小凤小队 · 暖心纪念杯</h2>
        <p class="promo-desc">完成真实反馈，领取专属纪念品</p>
        <button class="claim-btn" type="button" data-modal="gift">查看领取条件 〉</button>
      </div>
    </section>

    <section>
      <div class="section-head"><h2>选择你想加入的小队</h2><span>可同时加入多个小队</span></div>
      <div class="team-grid">
{team_cards}
      </div>
      <div class="more-wrap"><button class="more" type="button" data-action="more"><span>查看全部带头人</span><i class="more-arrow" aria-hidden="true"></i></button></div>
    </section>

    <section class="rule-card">
      <img src="home-assets/icons/rule-shield.png" alt="">
      <div><h3>产品归属规则</h3><p>同一产品只能在一个小队录入，已被其他小队录入的产品，无法重复录入。</p></div>
      <button type="button" data-modal="rules">去了解 〉</button>
    </section>
  </main>

  <nav class="bottom">
    <button class="nav active" type="button"><img src="home-assets/icons/home.svg" alt="">首页</button>
    <a class="nav" href="team.html"><img src="home-assets/icons/team.svg" alt="">小队</a>
    <a class="nav" href="product.html"><img src="home-assets/icons/bag.svg" alt="">产品</a>
    <a class="nav" href="../kanzhong-redesigned-pages/04-mine-v2/design-source.html"><img src="home-assets/icons/mine-active.svg" alt="">我的</a>
  </nav>

  <div class="toast" id="toast"></div>
  <div class="modal-backdrop" id="modal">
    <section class="modal">
      <h3 id="modalTitle">规则说明</h3>
      <div id="modalBody"></div>
      <button type="button" data-close>知道了</button>
    </section>
  </div>

  <script>
    const toast = document.getElementById('toast');
    const modal = document.getElementById('modal');
    const modalTitle = document.getElementById('modalTitle');
    const modalBody = document.getElementById('modalBody');

    function showToast(text) {{
      toast.textContent = text;
      toast.classList.add('show');
      setTimeout(() => toast.classList.remove('show'), 1400);
    }}

    function openModal(type) {{
      modalTitle.textContent = type === 'gift' ? '小凤小队 · 暖心纪念杯' : '产品归属规则';
      modalBody.innerHTML = type === 'gift'
        ? '<p>完成真实反馈并上传产品实拍后，可申请领取本月小队纪念品。</p>'
        : '<p>同一产品只能由一个小队录入。已被其他小队录入的产品，无法重复录入。每个小队每月可选择 10 个产品参与奖金池活动。</p>';
      modal.classList.add('open');
    }}

    document.addEventListener('click', (event) => {{
      const join = event.target.closest('.join-btn');
      if (join) {{
        const card = join.closest('.team-card');
        card.classList.toggle('joined');
        join.classList.toggle('joined', card.classList.contains('joined'));
        join.textContent = card.classList.contains('joined') ? '已加入' : '加入小队';
        const name = card.querySelector('h3').textContent;
        showToast(card.classList.contains('joined') ? `已加入${{name}}` : `已退出${{name}}`);
      }}

      const modalBtn = event.target.closest('[data-modal]');
      if (modalBtn) openModal(modalBtn.dataset.modal);

      const action = event.target.closest('[data-action]');
      if (action) {{
        const key = action.dataset.action;
        if (key === 'notify') showToast('你有 3 条新消息');
        if (key === 'more') {{
          const grid = document.querySelector('.team-grid');
          const more = document.querySelector('.more');
          const label = more.querySelector('span');
          grid.classList.toggle('expanded');
          more.classList.toggle('expanded');
          label.textContent = grid.classList.contains('expanded') ? '收起带头人' : '查看全部带头人';
          showToast(grid.classList.contains('expanded') ? '已展开全部带头人' : '已收起带头人');
        }}
      }}

      if (event.target.closest('[data-close]') || event.target === modal) modal.classList.remove('open');
    }});
  </script>
</body>
</html>
"""

html = html.replace(
    '<div class="more-wrap"><button class="more" type="button" data-action="more">查看全部带头人⌄</button></div>',
    '<div class="more-wrap"><button class="more" type="button" data-action="more"><span>查看全部带头人</span><i class="more-arrow" aria-hidden="true"></i></button></div>',
)
html = html.replace(
    '<button class="notify" type="button" data-action="notify"><img src="home-assets/images/notify-button.png" alt="通知 3"></button>',
    '<button class="notify" type="button" data-action="notify" aria-label="通知 3 条"><img src="home-assets/icons/bell.svg" alt=""><span class="badge">3</span></button>',
)
(ROOT / "index.html").write_text(html, encoding="utf-8")
(ASSET_ROOT / "asset-manifest.txt").write_text(
    "\n".join(
        [
            "images/brand-logo.png",
            "images/notify-button.png",
            "images/rule-button.png",
            "icons/feature-pool-clean.svg",
            "icons/feature-cert-clean.svg",
            "icons/feature-gift-clean.svg",
            "images/souvenir-banner.png",
            "images/souvenir-product.png",
            "icons/rule-shield.png",
            *[f"images/{name}" for name in avatars],
            "icons/home.svg",
            "icons/team.svg",
            "icons/bag.svg",
            "icons/mine-active.svg",
            "reference-01-home.png",
        ]
    ),
    encoding="utf-8",
)

edge = Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")
if edge.exists():
    subprocess.run(
        [
            str(edge),
            "--headless",
            "--disable-gpu",
            "--hide-scrollbars",
            "--window-size=800,1500",
            f"--screenshot={(ROOT / 'reference-home-preview.png').resolve()}",
            "file:///" + str((ROOT / "index.html").resolve()).replace("\\", "/"),
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        check=False,
    )

if ZIP_PATH.exists():
    ZIP_PATH.unlink()
with zipfile.ZipFile(ZIP_PATH, "w", zipfile.ZIP_DEFLATED) as z:
    for f in ROOT.rglob("*"):
        if f.is_file():
            z.write(f, f.relative_to(ROOT))

print("html:", (ROOT / "index.html").resolve())
print("assets:", ASSET_ROOT.resolve())
print("zip:", ZIP_PATH.resolve(), ZIP_PATH.stat().st_size)
