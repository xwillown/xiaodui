from pathlib import Path
import shutil

import clr

clr.AddReference("System.Drawing")
from System.Drawing import Bitmap, Rectangle
from System.Drawing.Imaging import ImageFormat


BASE = Path(__file__).resolve().parents[1]
ROOT = BASE / "outputs" / "kanzhong-standard-mobile-suite"
REF = BASE / "outputs" / "kanzhong-complete-original-design-pngs" / "33-certificate-souvenir-reminder-modals.png"
ASSETS = ROOT / "certificate-souvenir-reminder-modals-assets"
IMG = ASSETS / "images"
ICO = ASSETS / "icons"


def write(path, text):
    path.write_text(text, encoding="utf-8")


def crop(name, x, y, w, h):
    src = Bitmap(str(REF))
    piece = src.Clone(Rectangle(x, y, w, h), src.PixelFormat)
    out = IMG / name
    piece.Save(str(out), ImageFormat.Png)
    piece.Dispose()
    src.Dispose()


def svg(name, body, view="0 0 64 64"):
    write(ICO / name, f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{view}">{body}</svg>\n')


def make_assets():
    IMG.mkdir(parents=True, exist_ok=True)
    ICO.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(REF, IMG / "33-certificate-souvenir-reminder-modals-reference.png")

    crop("certificate-card.png", 48, 240, 375, 460)
    crop("souvenir-hero.png", 548, 187, 336, 277)
    crop("product-thumb.png", 520, 1278, 103, 103)

    svg("close.svg", '<circle cx="32" cy="32" r="24" fill="#9d928b"/><path d="M23 23l18 18M41 23 23 41" stroke="#fff" stroke-width="4" stroke-linecap="round"/>')
    svg("check.svg", '<circle cx="32" cy="32" r="23" fill="#58b957"/><path d="m21 32 8 8 15-18" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')
    svg("gift.svg", '<path d="M10 28h44v26H10V28Zm0-10h44v10H10V18Z" fill="#d58525"/><path d="M32 18v36M10 28h44" stroke="#fff" stroke-width="4"/><path d="M23 18c-8-3-7-12 .5-10C29 9.4 32 18 32 18s3-8.6 8.5-10C48 6 49 15 41 18" fill="none" stroke="#d58525" stroke-width="5" stroke-linecap="round"/>')
    svg("save.svg", '<path d="M32 8v30M21 27l11 11 11-11M14 48h36" fill="none" stroke="#ff3936" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')
    svg("share.svg", '<circle cx="18" cy="33" r="7" fill="#ff3936"/><circle cx="46" cy="18" r="7" fill="#ff3936"/><circle cx="46" cy="48" r="7" fill="#ff3936"/><path d="m24 30 16-9M24 36l16 9" stroke="#ff3936" stroke-width="4" stroke-linecap="round"/>')
    svg("bell.svg", '<defs><linearGradient id="b" x1="16" y1="8" x2="50" y2="56"><stop stop-color="#ff7268"/><stop offset="1" stop-color="#ef302e"/></linearGradient></defs><path d="M18 44h28l-4-5V27c0-7-4-12-10-12s-10 5-10 12v12l-4 5Z" fill="url(#b)"/><path d="M28 48h8" stroke="#d82624" stroke-width="5" stroke-linecap="round"/><path d="M13 28c1-8 5-14 12-18M51 28c-1-8-5-14-12-18" fill="none" stroke="#ffd39b" stroke-width="3" stroke-linecap="round"/>')
    svg("success-badge.svg", '<defs><linearGradient id="g" x1="12" y1="7" x2="52" y2="58"><stop stop-color="#ffd57a"/><stop offset=".62" stop-color="#eda034"/><stop offset="1" stop-color="#c77417"/></linearGradient></defs><path d="M19 44v16l13-7 13 7V44" fill="#e14a2e"/><circle cx="32" cy="28" r="22" fill="url(#g)" stroke="#ffd990" stroke-width="3"/><path d="m21 28 8 8 15-18" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>')
    svg("clock.svg", '<circle cx="32" cy="32" r="22" fill="#f6f0e9" stroke="#9c8d83" stroke-width="3"/><path d="M32 19v14l10 6" fill="none" stroke="#6b5b51" stroke-width="4" stroke-linecap="round"/>')
    svg("truck.svg", '<path d="M8 22h32v22H8V22Zm32 8h9l7 7v7H40V30Z" fill="#f6f0e9" stroke="#8c8178" stroke-width="3"/><circle cx="20" cy="47" r="4" fill="#8c8178"/><circle cx="49" cy="47" r="4" fill="#8c8178"/>')
    svg("calendar.svg", '<rect x="13" y="16" width="38" height="36" rx="6" fill="#f6f0e9" stroke="#8c8178" stroke-width="3"/><path d="M13 26h38M23 10v10M41 10v10" stroke="#8c8178" stroke-width="4" stroke-linecap="round"/>')
    svg("lock.svg", '<path d="M18 30h28v24H18V30Zm8 0v-8a6 6 0 0 1 12 0v8" fill="none" stroke="#9b928d" stroke-width="4" stroke-linejoin="round"/><circle cx="32" cy="42" r="3" fill="#9b928d"/>')


CSS = """
*{box-sizing:border-box}html,body{margin:0;min-height:100%;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",Arial,sans-serif;color:#32160f;background:#5a493c}button{font:inherit;border:0;cursor:pointer;-webkit-tap-highlight-color:transparent}.page{width:100%;max-width:640px;min-height:100svh;margin:0 auto;padding:22px 18px 34px;background:linear-gradient(180deg,#fffaf6,#fff8f0)}.sheet-page{max-width:941px;background:linear-gradient(180deg,#705941,#5a493c);padding:24px 16px 34px}.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:32px 34px}.tile h2{width:max-content;margin:0 auto 16px;padding:8px 22px;border-radius:999px;background:rgba(255,248,238,.42);color:#fff;font-size:24px}.num{display:inline-grid;place-items:center;width:27px;height:27px;margin-right:8px;border-radius:50%;background:#fff;color:#9a7a55}.modal{position:relative;min-height:800px;border-radius:18px;background:#fffdfb;box-shadow:0 14px 38px rgba(25,12,6,.28);overflow:hidden;padding:28px 22px 24px}.close{position:absolute;right:18px;top:18px;width:32px;height:32px;background:transparent;padding:0}.close img{width:100%;height:100%}.center{text-align:center}.kicker{color:#894218;font-weight:900;font-size:23px}.title{margin:8px 0 22px;font-size:31px;line-height:1.18;font-weight:950}.cert-img{width:100%;border-radius:10px;box-shadow:0 12px 24px rgba(160,98,36,.16)}.note{display:flex;align-items:center;justify-content:space-between;gap:12px;margin:24px 8px;color:#6f5f56}.note img{width:24px}.btns{display:grid;grid-template-columns:1fr 1fr;gap:16px}.btn{height:56px;border-radius:999px;font-size:20px;font-weight:950}.primary{color:#fff;background:linear-gradient(135deg,#ff5f5b,#ef2d2f);box-shadow:0 12px 24px rgba(239,45,47,.16)}.outline{color:#ef3431;background:#fff;border:1.6px solid #ff5f5b}.souvenir{padding:0}.souvenir-head{position:relative;min-height:380px;padding:36px 22px 0;text-align:center;background:#fff1e6;overflow:hidden}.souvenir-head .gift{width:28px;vertical-align:middle}.souvenir-head h1{margin:12px 0 8px;font-size:31px}.souvenir-head .limit{display:inline-block;border:1px solid #cc8748;border-radius:999px;padding:4px 14px;color:#9a4f20}.souvenir-head .hero{position:absolute;left:0;right:0;bottom:0;width:100%;height:270px;object-fit:cover}.card{position:relative;margin:0 18px 16px;padding:18px;border:1px solid #f0ddd2;border-radius:14px;background:#fff;box-shadow:0 8px 18px rgba(90,42,17,.05)}.conditions .row{display:grid;grid-template-columns:28px 1fr auto;gap:9px;align-items:center;padding:9px 0;border-bottom:1px solid #eee2da}.conditions .row:last-child{border-bottom:0}.conditions img{width:22px}.green{color:#48a34b}.addr{line-height:1.8;color:#554942}.safe{margin-top:12px;text-align:center;color:#918982}.safe img{width:16px;vertical-align:middle}.success{min-height:640px;text-align:center}.badge{width:170px;margin:22px auto 10px;display:block}.success h1,.reminder h1{font-size:32px;margin:8px 0}.steps{display:grid;grid-template-columns:repeat(4,1fr);align-items:start;margin:26px 0;color:#6e625d}.step img{width:44px;height:44px}.tip{margin:22px 0;padding:18px;border-radius:12px;background:#fff7ec;color:#8b5725;line-height:1.65;text-align:left}.reminder{min-height:610px;text-align:center;padding-top:54px}.reminder .bell{width:126px;margin:0 auto 16px}.product{display:grid;grid-template-columns:104px 1fr;gap:16px;align-items:center;text-align:left;margin:28px 0;padding:14px;border:1px solid #f0ddd2;border-radius:12px;background:#fff}.product img{width:104px;height:104px;object-fit:cover;border-radius:8px}.product b{font-size:18px}.tag{display:inline-block;margin:6px 0;color:#b85d1c;background:#fff0df;border-radius:6px;padding:3px 7px}.time{color:#ff342f;font-size:24px;font-weight:950}.solo{background:#5a493c}.solo .page{display:grid;place-items:center;padding:0;background:linear-gradient(180deg,#6b5540,#5a493c)}.solo .modal{width:100%;max-width:430px;min-height:100svh;border-radius:0}.solo .success,.solo .reminder{min-height:100svh}.toast{position:fixed;left:50%;bottom:28px;transform:translateX(-50%) translateY(16px);opacity:0;padding:12px 18px;border-radius:999px;background:rgba(45,25,18,.88);color:#fff;font-weight:850;transition:.25s}.toast.show{opacity:1;transform:translateX(-50%) translateY(0)}a{text-decoration:none;color:inherit;display:block}@media(max-width:760px){.sheet-page{padding:18px 12px}.grid{grid-template-columns:1fr}.tile h2{font-size:20px}.modal{min-height:720px}}@media(max-width:390px){.title{font-size:27px}.btn{font-size:18px}.souvenir-head h1{font-size:27px}.product{grid-template-columns:86px 1fr}.product img{width:86px;height:86px}}
"""

CSS += ".solo .modal{overflow:auto}.primary img{filter:brightness(0) invert(1)}"


CERT = """<section class="modal center"><button class="close" data-go="certificate.html"><img src="certificate-souvenir-reminder-modals-assets/icons/close.svg" alt=""></button><div class="kicker">恭喜获得</div><h1 class="title">真实体验官证书</h1><img class="cert-img" src="certificate-souvenir-reminder-modals-assets/images/certificate-card.png" alt="真实体验官证书"><div class="note"><span><img src="certificate-souvenir-reminder-modals-assets/icons/success-badge.svg" alt="">证书已经放入「我的荣誉证书」</span><button style="background:transparent;color:#ef3431" data-go="all-certificates.html">去查看 ›</button></div><div class="btns"><button class="btn outline" data-tip="证书图已保存"><img src="certificate-souvenir-reminder-modals-assets/icons/save.svg" style="width:22px;vertical-align:middle" alt=""> 保存证书图</button><button class="btn primary" data-tip="已打开分享"><img src="certificate-souvenir-reminder-modals-assets/icons/share.svg" style="width:22px;vertical-align:middle" alt=""> 分享给朋友</button></div></section>"""

SOUVENIR = """<section class="modal souvenir"><button class="close" data-go="souvenir-claim.html"><img src="certificate-souvenir-reminder-modals-assets/icons/close.svg" alt=""></button><div class="souvenir-head"><div class="kicker"><img class="gift" src="certificate-souvenir-reminder-modals-assets/icons/gift.svg" alt=""> 申请小队纪念品</div><h1>小凤暖心纪念杯</h1><span class="limit">限量30份</span><img class="hero" src="certificate-souvenir-reminder-modals-assets/images/souvenir-hero.png" alt="小凤暖心纪念杯"></div><div class="card conditions"><h3>已满足领取条件</h3><div class="row"><img src="certificate-souvenir-reminder-modals-assets/icons/check.svg" alt="">提交真实反馈<span class="green">已完成</span></div><div class="row"><img src="certificate-souvenir-reminder-modals-assets/icons/check.svg" alt="">上传产品实拍<span class="green">已完成</span></div><div class="row"><img src="certificate-souvenir-reminder-modals-assets/icons/check.svg" alt="">队长审核<span class="green">已通过</span></div></div><div class="card addr"><b>收件信息</b><button style="float:right;background:transparent;color:#ef3431" data-go="souvenir-claim.html">修改地址 ›</button><br>收件人　小美<br>手机号　138 **** 5678<br>收货地址　广东省广州市天河区珠江新城花城大道 66 号 601 室</div><div class="btns" style="margin:0 18px"><button class="btn outline" data-go="souvenir-claim.html">修改地址</button><button class="btn primary" data-go="souvenir-progress.html">确认申请</button></div><div class="safe"><img src="certificate-souvenir-reminder-modals-assets/icons/lock.svg" alt=""> 信息仅用于纪念品寄送，我们会严格保护隐私</div></section>"""

SUCCESS = """<section class="modal success"><img class="badge" src="certificate-souvenir-reminder-modals-assets/icons/success-badge.svg" alt=""><h1>申请已提交</h1><p>队长确认后会安排寄出</p><div class="steps"><div class="step"><img src="certificate-souvenir-reminder-modals-assets/icons/check.svg" alt=""><br>已提交申请</div><div class="step"><img src="certificate-souvenir-reminder-modals-assets/icons/clock.svg" alt=""><br>队长确认</div><div class="step"><img src="certificate-souvenir-reminder-modals-assets/icons/truck.svg" alt=""><br>安排寄出</div><div class="step"><img src="certificate-souvenir-reminder-modals-assets/icons/calendar.svg" alt=""><br>送达签收</div></div><div class="tip"><img src="certificate-souvenir-reminder-modals-assets/icons/bell.svg" style="width:28px;vertical-align:middle" alt=""> 队长一般会在 1-3 个工作日内确认，请留意站内消息通知哦~</div><div class="btns"><button class="btn outline" data-go="souvenir-progress.html">查看进度</button><button class="btn primary" data-go="my-teams.html">返回我的</button></div></section>"""

REMINDER = """<section class="modal reminder"><img class="bell" src="certificate-souvenir-reminder-modals-assets/icons/bell.svg" alt=""><h1>开播提醒已设置</h1><p>直播开播前会通知你</p><div class="product"><img src="certificate-souvenir-reminder-modals-assets/images/product-thumb.png" alt="产品"><div><b>氨基酸柔顺洗发水套装</b><br><span class="tag">直播预告</span><br><span class="time">6月28日 20:00</span></div></div><div class="tip">开播前 30 分钟会通过站内消息和推送通知你，不要错过哦~</div><div class="btns"><button class="btn outline" data-go="team.html">我知道了</button><button class="btn primary" data-go="product.html">查看产品</button></div></section>"""


def page(title, content):
    return f"""<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><title>{title}</title><style>{CSS}</style></head><body class="solo"><main class="page">{content}</main><div class="toast" id="toast">已完成</div><script>const toast=document.getElementById('toast');function tip(t){{toast.textContent=t;toast.classList.add('show');setTimeout(()=>toast.classList.remove('show'),1400)}}document.querySelectorAll('[data-go]').forEach(b=>b.addEventListener('click',()=>location.href=b.dataset.go));document.querySelectorAll('[data-tip]').forEach(b=>b.addEventListener('click',()=>tip(b.dataset.tip)));</script></body></html>"""


def make_pages():
    files = {
        "certificate-received-modal.html": ("领取证书弹窗", CERT),
        "souvenir-apply-modal.html": ("申请纪念品弹窗", SOUVENIR),
        "souvenir-apply-success-modal.html": ("纪念品申请成功弹窗", SUCCESS),
        "live-reminder-modal.html": ("开播提醒弹窗", REMINDER),
    }
    for fn, (title, content) in files.items():
        write(ROOT / fn, page(title, content))

    tiles = [
        ("1", "领取证书弹窗", "certificate-received-modal.html", CERT),
        ("2", "申请纪念品弹窗", "souvenir-apply-modal.html", SOUVENIR),
        ("3", "纪念品申请成功弹窗", "souvenir-apply-success-modal.html", SUCCESS),
        ("4", "开播提醒弹窗", "live-reminder-modal.html", REMINDER),
    ]
    tile_html = "".join(f'<article class="tile"><h2><span class="num">{n}</span>{name}</h2><a href="{href}">{content}</a></article>' for n, name, href, content in tiles)
    write(ROOT / "certificate-souvenir-reminder-modals.html", f"""<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><title>证书纪念品提醒弹窗</title><style>{CSS}</style></head><body><main class="page sheet-page"><section class="grid">{tile_html}</section></main></body></html>""")


def main():
    make_assets()
    make_pages()
    print("created certificate souvenir reminder modal pages and assets")


if __name__ == "__main__":
    main()
