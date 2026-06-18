from pathlib import Path
import shutil

import clr

clr.AddReference("System.Drawing")
from System.Drawing import Bitmap, Rectangle
from System.Drawing.Imaging import ImageFormat


BASE = Path(__file__).resolve().parents[1]
ROOT = BASE / "outputs" / "kanzhong-standard-mobile-suite"
REF = BASE / "outputs" / "kanzhong-complete-original-design-pngs" / "31-team-action-modals.png"
ASSETS = ROOT / "team-action-modals-assets"
IMG = ASSETS / "images"
ICO = ASSETS / "icons"


def ensure_dirs():
    IMG.mkdir(parents=True, exist_ok=True)
    ICO.mkdir(parents=True, exist_ok=True)


def crop(name, x, y, w, h):
    src = Bitmap(str(REF))
    rect = Rectangle(x, y, w, h)
    piece = src.Clone(rect, src.PixelFormat)
    out = IMG / name
    piece.Save(str(out), ImageFormat.Png)
    piece.Dispose()
    src.Dispose()
    return out


def write(path, text):
    path.write_text(text, encoding="utf-8")


def svg(name, body, view="0 0 64 64"):
    write(
        ICO / name,
        f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="{view}">
{body}
</svg>
''',
    )


def make_assets():
    ensure_dirs()
    shutil.copyfile(REF, IMG / "31-team-action-modals-reference.png")

    # Crops from the supplied design sheet. They are intentionally generous so the
    # ornamental glow and leaves stay intact in the exported asset.
    crop("modal-join-avatar.png", 164, 430, 124, 124)
    crop("modal-success-badge.png", 560, 420, 190, 170)
    crop("modal-duplicate-alert.png", 186, 1212, 178, 158)
    crop("modal-exit-shield.png", 574, 1215, 170, 160)
    crop("panel-team-bg.png", 48, 224, 370, 178)
    crop("panel-form-bg.png", 54, 1070, 350, 150)

    svg(
        "logo-heart.svg",
        """
  <path d="M17.5 15C9 15 4 21.5 4 29.2 4 42.4 20.8 53.3 31.8 58 42.8 53.3 60 42.5 60 29.1 60 21.5 55 15 46.5 15c-5.4 0-10 3-12.9 7.4C30.9 18 26 15 20.8 15h-3.3Z" fill="#ff5c5f"/>
  <path d="M30.6 55.5C21.8 50.4 8.3 40.7 8.3 29.4c0-6.2 3.9-10.8 9.6-10.8 5.2 0 8.9 3.4 11.3 8.2l1.4 2.8 1.4-2.8c2.4-4.8 6.2-8.2 11.2-8.2" fill="none" stroke="#ff9d99" stroke-width="4" stroke-linecap="round"/>
""",
    )
    svg(
        "close.svg",
        '<path d="M18 18l28 28M46 18 18 46" fill="none" stroke="#2b1812" stroke-width="4" stroke-linecap="round"/>',
    )
    svg(
        "heart.svg",
        '<path d="M32 52S10 39.2 10 24.9C10 17.3 15 12 22 12c4.5 0 8 2.6 10 6.3C34 14.6 37.5 12 42 12c7 0 12 5.3 12 12.9C54 39.2 32 52 32 52Z" fill="#ff6a64"/>',
    )
    svg(
        "people.svg",
        '<path d="M24 29a9 9 0 1 0 0-18 9 9 0 0 0 0 18Zm16 2a8 8 0 1 0 0-16 8 8 0 0 0 0 16ZM8 52c1.2-10.4 7.4-16 16-16s14.8 5.6 16 16H8Zm27.5 0c.7-5.2 3-9.6 6.4-12.5 7.2.5 12.2 5.3 13.1 12.5H35.5Z" fill="#ff6d6d"/>',
    )
    svg(
        "shield.svg",
        '<path d="M32 7 53 15v16c0 13-8.5 22-21 27-12.5-5-21-14-21-27V15l21-8Z" fill="#76c780"/><path d="m22 32 7 7 14-16" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>',
    )
    svg(
        "gift.svg",
        '<path d="M10 28h44v26H10V28Zm0-10h44v10H10V18Z" fill="#ff6b67"/><path d="M32 18v36M10 28h44" stroke="#fff" stroke-width="4"/><path d="M23 18c-8-3-7-12 .5-10C29 9.4 32 18 32 18s3-8.6 8.5-10C48 6 49 15 41 18" fill="none" stroke="#ff6b67" stroke-width="5" stroke-linecap="round"/>',
    )
    svg(
        "check-mini.svg",
        '<circle cx="32" cy="32" r="21" fill="#fff4e5" stroke="#f4aa44" stroke-width="3"/><path d="m22 32 7 7 14-16" fill="none" stroke="#ef9a24" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>',
    )
    svg(
        "bulb.svg",
        '<path d="M32 6c-10 0-18 7.4-18 17.2 0 6.5 3.5 10.8 7.4 14.6 2.2 2.1 3.6 4.9 3.6 8.1h14c0-3.2 1.4-6 3.6-8.1C46.5 34 50 29.7 50 23.2 50 13.4 42 6 32 6Z" fill="#ffb03b"/><path d="M25 52h14M27 58h10" stroke="#c87916" stroke-width="4" stroke-linecap="round"/>',
    )
    svg(
        "logout.svg",
        '<path d="M33 8 53 16v16c0 11.8-7 20-20 25-13-5-20-13.2-20-25V16l20-8Z" fill="#ff5f56"/><path d="M28 24h-7v16h7M34 22l9 10-9 10M24 32h18" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>',
    )
    svg(
        "warning.svg",
        '<path d="M32 7 59 55H5L32 7Z" fill="#ff766c"/><path d="M32 22v17" stroke="#fff" stroke-width="5" stroke-linecap="round"/><circle cx="32" cy="47" r="3.8" fill="#fff"/>',
    )
    svg(
        "success-badge-large.svg",
        """
  <defs>
    <linearGradient id="g" x1="15" y1="9" x2="50" y2="56" gradientUnits="userSpaceOnUse">
      <stop stop-color="#ffd87c"/><stop offset=".55" stop-color="#efa338"/><stop offset="1" stop-color="#c87416"/>
    </linearGradient>
    <linearGradient id="r" x1="16" y1="50" x2="45" y2="62"><stop stop-color="#ffbf68"/><stop offset="1" stop-color="#d98723"/></linearGradient>
  </defs>
  <path d="M10 54h44l-8 8-5-5-9 6-9-6-5 5-8-8Z" fill="url(#r)"/>
  <path d="M32 4 52 14v16c0 12-7.5 21-20 26C19.5 51 12 42 12 30V14L32 4Z" fill="url(#g)" stroke="#f8c56c" stroke-width="2"/>
  <path d="M22 30.5 29 38l15-18" fill="none" stroke="#fff9eb" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M8 33c-4-8-1-17 6-22M56 33c4-8 1-17-6-22" fill="none" stroke="#f4c874" stroke-width="3" stroke-linecap="round" opacity=".9"/>
""",
    )
    svg(
        "duplicate-alert-large.svg",
        """
  <defs><linearGradient id="c" x1="18" y1="8" x2="48" y2="56"><stop stop-color="#ff9a93"/><stop offset="1" stop-color="#ff4b45"/></linearGradient></defs>
  <path d="M22 11h20a5 5 0 0 1 5 5v32a5 5 0 0 1-5 5H22a5 5 0 0 1-5-5V16a5 5 0 0 1 5-5Z" fill="#ffe6dd"/>
  <path d="M25 8h14l2 7H23l2-7Z" fill="url(#c)"/>
  <path d="M24 25h16M24 33h14M24 41h10" stroke="#f7a096" stroke-width="3" stroke-linecap="round"/>
  <circle cx="45" cy="42" r="12" fill="url(#c)"/>
  <path d="M45 34v10" stroke="#fff" stroke-width="4" stroke-linecap="round"/><circle cx="45" cy="49" r="2.4" fill="#fff"/>
  <path d="M14 50c-4-9-3-18 3-26M51 21c5 3 8 7 9 13" fill="none" stroke="#ffd4c7" stroke-width="3" stroke-linecap="round"/>
""",
    )
    svg(
        "exit-shield-large.svg",
        """
  <defs><linearGradient id="s" x1="15" y1="7" x2="52" y2="58"><stop stop-color="#ff9085"/><stop offset="1" stop-color="#df332e"/></linearGradient></defs>
  <path d="M32 5 52 13v17c0 12.5-7.4 21.5-20 27-12.6-5.5-20-14.5-20-27V13L32 5Z" fill="url(#s)" stroke="#ffa9a1" stroke-width="2"/>
  <path d="M27 23h-7v18h7M34 21l10 11-10 11M22 32h21" fill="none" stroke="#fff" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M13 50c-5-10-3-20 4-28M51 22c7 8 8 18 0 29" fill="none" stroke="#ffd7c7" stroke-width="3" stroke-linecap="round" opacity=".9"/>
""",
    )


CSS = """
*{box-sizing:border-box}html,body{margin:0;min-height:100%;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",Arial,sans-serif;color:#32160f;background:#fff7f1}button{font:inherit;border:0;cursor:pointer;-webkit-tap-highlight-color:transparent}.page{width:100%;max-width:640px;min-height:100svh;margin:0 auto;padding:22px 18px 34px;background:radial-gradient(circle at 90% 10%,rgba(255,202,178,.42),transparent 150px),linear-gradient(180deg,#fff9f5 0%,#fffdfa 55%,#fff7f0 100%)}.sheet-page{max-width:863px;padding:42px 24px 36px}.brand-title{text-align:center;margin:0 0 20px}.brand-title .logo{display:inline-flex;align-items:center;gap:14px;font-size:38px;font-weight:950}.brand-title .logo img{width:78px;height:56px}.brand-title .sub{margin-top:10px;color:#9e5c47;font-size:20px;letter-spacing:4px}.modal-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:44px 24px}.modal-tile h2{margin:0 0 14px;font-size:24px}.num{display:inline-grid;place-items:center;width:34px;height:34px;margin-right:10px;border-radius:50%;background:#ff4d4b;color:#fff;font-weight:950}.phone{position:relative;height:772px;border-radius:16px;overflow:hidden;background:#fff7f1;box-shadow:0 12px 30px rgba(53,24,14,.12)}.phone.compact{height:780px}.mock{position:absolute;inset:0;background-size:cover;background-position:center top;filter:brightness(.42);transform:scale(1.02)}.mock.team{background-image:url("team-action-modals-assets/images/panel-team-bg.png")}.mock.form{background-image:url("team-action-modals-assets/images/panel-form-bg.png")}.overlay{position:absolute;inset:0;background:rgba(26,19,15,.48)}.modal{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:min(86%,360px);border-radius:18px;background:linear-gradient(180deg,#fff 0%,#fffdfb 100%);box-shadow:0 22px 50px rgba(25,12,6,.25);padding:26px 24px 24px;text-align:center;overflow:hidden}.modal.large{width:min(88%,380px)}.modal::before{content:"";position:absolute;inset:0;background:radial-gradient(circle at 18% 35%,rgba(255,141,134,.16),transparent 80px),radial-gradient(circle at 85% 28%,rgba(255,180,160,.14),transparent 90px);pointer-events:none}.close{position:absolute;right:18px;top:18px;width:28px;height:28px;background:transparent;padding:0;z-index:2}.close img{width:100%;height:100%;display:block}.hero-img{position:relative;z-index:1;margin:0 auto 18px;object-fit:contain}.avatar{width:112px;height:112px;border-radius:50%;border:4px solid #ffd4ca;box-shadow:0 0 0 8px #fff3ef}.badge-img{width:192px;height:162px}.alert-img{width:168px;height:140px}.shield-img{width:158px;height:140px}.modal h1{position:relative;z-index:1;margin:0 0 10px;font-size:28px;line-height:1.16;font-weight:950}.modal p{position:relative;z-index:1;margin:0 auto 20px;color:#5f5550;font-size:17px;line-height:1.7}.tips{position:relative;z-index:1;text-align:left;margin:18px 0 24px;padding:16px 18px;border-radius:12px;border:1px solid #f3dfd2;background:linear-gradient(180deg,#fff9f3,#fff6ed);color:#654538;font-size:15px;line-height:1.8}.tips .row{display:flex;align-items:flex-start;gap:9px}.tips .row+.row{margin-top:8px}.tips img{width:18px;height:18px;flex:0 0 auto;margin-top:4px}.success-perks{position:relative;z-index:1;display:grid;grid-template-columns:repeat(3,1fr);gap:0;margin:18px 0 24px;padding:14px 0;border:1px solid #f4dfd2;border-radius:12px;background:#fff8f0}.perk{border-right:1px solid #efd8ca;color:#5c4339;font-size:14px}.perk:last-child{border-right:0}.perk img{display:block;width:34px;height:34px;margin:0 auto 8px}.actions{position:relative;z-index:1;display:grid;grid-template-columns:1fr 1fr;gap:14px}.actions.stack{grid-template-columns:1fr;gap:12px}.btn{height:52px;border-radius:999px;font-size:18px;font-weight:900}.btn.primary{color:#fff;background:linear-gradient(135deg,#ff5f5b,#f12f32);box-shadow:0 12px 24px rgba(242,51,52,.18)}.btn.secondary{color:#3b2118;background:#fff;border:1.4px solid #ff6d68}.btn.ghost{color:#4d2f25;background:#fff;border:1.3px solid #ff7470}.bullet{padding-left:20px;margin:6px 0}.caption{margin:34px auto 0;padding:16px 20px;border:1px dashed #efcfae;border-radius:12px;color:#b86a2a;background:#fffaf4;text-align:center;font-size:18px}.solo .page{display:grid;place-items:center;padding:0}.solo .phone{width:100%;max-width:430px;height:100svh;min-height:760px;border-radius:0}.solo .modal{top:54%}.toast{position:fixed;left:50%;bottom:28px;transform:translateX(-50%) translateY(18px);opacity:0;pointer-events:none;padding:12px 18px;border-radius:999px;background:rgba(45,25,18,.88);color:#fff;font-weight:800;transition:.25s}.toast.show{opacity:1;transform:translateX(-50%) translateY(0)}@media(max-width:720px){.sheet-page{padding:26px 14px}.modal-grid{grid-template-columns:1fr;gap:28px}.phone{height:740px}.brand-title .logo{font-size:30px}.brand-title .logo img{width:60px}.modal-tile h2{font-size:22px}}@media(max-width:390px){.modal{width:90%;padding:24px 18px}.modal h1{font-size:25px}.success-perks{font-size:13px}.btn{height:50px;font-size:17px}}
"""


def modal_html(kind, title, body):
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{title}</title>
  <style>{CSS}</style>
</head>
<body class="solo">
  <main class="page">
    {body}
  </main>
  <div class="toast" id="toast">已收到</div>
  <script>
    const toast = document.getElementById('toast');
    function tip(text) {{
      toast.textContent = text;
      toast.classList.add('show');
      setTimeout(() => toast.classList.remove('show'), 1400);
    }}
    document.querySelectorAll('[data-go]').forEach(btn => btn.addEventListener('click', () => location.href = btn.dataset.go));
    document.querySelectorAll('[data-tip]').forEach(btn => btn.addEventListener('click', () => tip(btn.dataset.tip)));
  </script>
</body>
</html>
"""


def modal_card(kind, inner, mock="team", large=False):
    return f"""<section class="phone">
      <div class="mock {mock}"></div>
      <div class="overlay"></div>
      <div class="modal {'large' if large else ''}">
        <button class="close" data-go="team.html" aria-label="关闭"><img src="team-action-modals-assets/icons/close.svg" alt=""></button>
        {inner}
      </div>
    </section>"""


JOIN_CONFIRM = modal_card(
    "join",
    """
        <img class="hero-img avatar" src="team-action-modals-assets/images/modal-join-avatar.png" alt="小凤头像">
        <h1>加入小凤小队?</h1>
        <p>可同时加入多个小队，<br>贡献按小队分别计算。</p>
        <div class="tips">
          <div class="row"><img src="team-action-modals-assets/icons/check-mini.svg" alt="">参与小队活动，分享真实反馈</div>
          <div class="row"><img src="team-action-modals-assets/icons/check-mini.svg" alt="">可获得贡献、证书和小队纪念品</div>
        </div>
        <div class="actions">
          <button class="btn secondary" data-go="index.html">取消</button>
          <button class="btn primary" data-go="team-modal-join-success.html">确认加入</button>
        </div>
""",
)

JOIN_SUCCESS = modal_card(
    "success",
    """
        <img class="hero-img badge-img" src="team-action-modals-assets/icons/success-badge-large.svg" alt="加入成功徽章">
        <h1>已加入小凤小队</h1>
        <p>一起推荐好物，认真反馈拿认可</p>
        <div class="success-perks">
          <div class="perk"><img src="team-action-modals-assets/icons/people.svg" alt="">参与活动</div>
          <div class="perk"><img src="team-action-modals-assets/icons/shield.svg" alt="">获得证书</div>
          <div class="perk"><img src="team-action-modals-assets/icons/gift.svg" alt="">领取纪念品</div>
        </div>
        <div class="actions stack">
          <button class="btn primary" data-go="team.html">进入小队</button>
          <button class="btn ghost" data-go="index.html">继续看看</button>
        </div>
""",
    large=True,
)

PRODUCT_DUPLICATE = modal_card(
    "duplicate",
    """
        <img class="hero-img alert-img" src="team-action-modals-assets/icons/duplicate-alert-large.svg" alt="重复提示">
        <h1>该产品已被其他小队录入</h1>
        <p>该产品已由娜姐小队录入，<br>不能重复录入。</p>
        <div class="tips">
          <div class="row"><img src="team-action-modals-assets/icons/bulb.svg" alt="">你可以：</div>
          <ul class="bullet">
            <li>推荐其他产品</li>
            <li>参与已在产品库的活动</li>
          </ul>
        </div>
        <div class="actions stack">
          <button class="btn primary" data-go="recommend-product.html">我知道了</button>
        </div>
""",
    mock="form",
)

EXIT_CONFIRM = modal_card(
    "exit",
    """
        <img class="hero-img shield-img" src="team-action-modals-assets/icons/exit-shield-large.svg" alt="退出确认">
        <h1>确认退出小队?</h1>
        <p>未结算贡献会按规则处理，<br>已获得证书不受影响。</p>
        <div class="tips">
          <div class="row"><img src="team-action-modals-assets/icons/shield.svg" alt="">你可以随时重新加入小队</div>
          <div class="row"><img src="team-action-modals-assets/icons/shield.svg" alt="">已获得的证书和纪念品资格不受影响</div>
        </div>
        <div class="actions">
          <button class="btn secondary" data-go="my-teams.html">取消</button>
          <button class="btn primary" data-tip="已退出小凤小队">确认退出</button>
        </div>
""",
)


def make_pages():
    pages = {
        "team-modal-join-confirm.html": ("加入小队确认弹窗", JOIN_CONFIRM),
        "team-modal-join-success.html": ("加入成功弹窗", JOIN_SUCCESS),
        "team-modal-product-duplicate.html": ("产品重复提示弹窗", PRODUCT_DUPLICATE),
        "team-modal-exit-confirm.html": ("退出小队确认弹窗", EXIT_CONFIRM),
    }
    for filename, (title, body) in pages.items():
        write(ROOT / filename, modal_html(filename, title, body))

    gallery_tiles = [
        ("1 加入小队确认弹窗", "team-modal-join-confirm.html", JOIN_CONFIRM),
        ("2 加入成功弹窗", "team-modal-join-success.html", JOIN_SUCCESS),
        ("3 产品重复提示弹窗", "team-modal-product-duplicate.html", PRODUCT_DUPLICATE),
        ("4 退出小队确认弹窗", "team-modal-exit-confirm.html", EXIT_CONFIRM),
    ]
    tile_html = "\n".join(
        f"""<article class="modal-tile">
          <h2><span class="num">{label.split(' ', 1)[0]}</span>{label.split(' ', 1)[1]}</h2>
          <a href="{href}" aria-label="打开{label.split(' ', 1)[1]}">{body}</a>
        </article>"""
        for label, href, body in gallery_tiles
    )
    gallery = f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>看中小队 · 弹窗集合</title>
  <style>{CSS}a{{color:inherit;text-decoration:none;display:block}}</style>
</head>
<body>
  <main class="page sheet-page">
    <header class="brand-title">
      <div class="logo"><img src="team-action-modals-assets/icons/logo-heart.svg" alt="">看中小队 · 弹窗集合</div>
      <div class="sub">— 重要操作提示 —</div>
    </header>
    <section class="modal-grid">{tile_html}</section>
    <div class="caption"><img src="team-action-modals-assets/icons/bulb.svg" alt="" style="width:24px;vertical-align:middle;margin-right:8px">温馨提示：弹窗仅在需要用户确认的重要操作时出现</div>
  </main>
</body>
</html>
"""
    write(ROOT / "team-action-modals.html", gallery)


def patch_links():
    # Keep this small and reversible: join and exit actions now open the new
    # confirmation modals, while all existing page structure stays untouched.
    index = ROOT / "index.html"
    text = index.read_text(encoding="utf-8")
    text = text.replace('data-action="join"', 'data-go="team-modal-join-confirm.html"')
    if "document.querySelectorAll('[data-go]')" not in text and "</script>" in text:
        text = text.replace(
            "</script>",
            "document.querySelectorAll('[data-go]').forEach(btn=>btn.addEventListener('click',()=>location.href=btn.dataset.go));\n  </script>",
        )
    index.write_text(text, encoding="utf-8")

    my_teams = ROOT / "my-teams.html"
    if my_teams.exists():
        text = my_teams.read_text(encoding="utf-8")
        text = text.replace(' data-go="team-modal-exit-confirm.html" data-go="team-modal-exit-confirm.html"', ' data-go="team-modal-exit-confirm.html"')
        text = text.replace('<button data-action="exit">退出</button>', '<button data-action="exit" data-go="team-modal-exit-confirm.html">退出</button>')
        if "document.querySelectorAll('[data-go]')" not in text and "</script>" in text:
            text = text.replace(
                "</script>",
                "document.querySelectorAll('[data-go]').forEach(btn=>btn.addEventListener('click',()=>location.href=btn.dataset.go));\n  </script>",
            )
        my_teams.write_text(text, encoding="utf-8")


def main():
    make_assets()
    make_pages()
    patch_links()
    print("created team action modal pages and assets")


if __name__ == "__main__":
    main()
