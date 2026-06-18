from pathlib import Path
import shutil

import clr

clr.AddReference("System.Drawing")
from System.Drawing import Bitmap, Rectangle
from System.Drawing.Imaging import ImageFormat


BASE = Path(__file__).resolve().parents[1]
ROOT = BASE / "outputs" / "kanzhong-standard-mobile-suite"
REF = BASE / "outputs" / "kanzhong-complete-original-design-pngs" / "34-captain-review-config-modals.png"
ASSETS = ROOT / "captain-review-config-modals-assets"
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
    shutil.copyfile(REF, IMG / "34-captain-review-config-modals-reference.png")
    crop("product-thumb.png", 58, 401, 124, 118)

    svg("close.svg", '<path d="M18 18l28 28M46 18 18 46" fill="none" stroke="#3b342f" stroke-width="4" stroke-linecap="round"/>')
    svg("check-badge.svg", '<defs><linearGradient id="g" x1="13" y1="7" x2="52" y2="58"><stop stop-color="#ffd57a"/><stop offset=".62" stop-color="#eda034"/><stop offset="1" stop-color="#c77417"/></linearGradient></defs><path d="M19 44v16l13-7 13 7V44" fill="#e9a33e"/><circle cx="32" cy="28" r="22" fill="url(#g)" stroke="#ffe0a1" stroke-width="3"/><path d="m21 28 8 8 15-18" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/><path d="M8 36c-3-8 0-18 7-24M56 36c3-8 0-18-7-24" stroke="#f6c56f" stroke-width="3" fill="none" stroke-linecap="round"/>')
    svg("reject-shield.svg", '<defs><linearGradient id="r" x1="14" y1="7" x2="52" y2="58"><stop stop-color="#ff968e"/><stop offset="1" stop-color="#ec3935"/></linearGradient></defs><path d="M32 5 52 13v17c0 12-7.5 21-20 27-12.5-6-20-15-20-27V13L32 5Z" fill="url(#r)" stroke="#ffb5ad" stroke-width="2"/><path d="M24 24l16 16M40 24 24 40" stroke="#fff" stroke-width="6" stroke-linecap="round"/><path d="M10 44c-4-9-1-18 6-25M54 44c4-9 1-18-6-25" stroke="#f4c874" stroke-width="3" fill="none" stroke-linecap="round"/>')
    svg("pencil.svg", '<circle cx="32" cy="32" r="24" fill="#73c85d"/><path d="M22 42l4-12 13-13 8 8-13 13-12 4Z" fill="#fff"/>')
    svg("medal-purple.svg", '<defs><linearGradient id="p" x1="12" y1="8" x2="52" y2="58"><stop stop-color="#a67cff"/><stop offset="1" stop-color="#6e41d8"/></linearGradient></defs><path d="M16 48v12l8-5 8 5 8-5 8 5V48" fill="#6e41d8"/><path d="M32 5 52 14v16c0 13-8 22-20 27-12-5-20-14-20-27V14L32 5Z" fill="url(#p)"/><circle cx="32" cy="31" r="10" fill="#fff" opacity=".9"/>')
    svg("shield-mini.svg", '<path d="M32 7 53 15v16c0 13-8.5 22-21 27-12.5-5-21-14-21-27V15l21-8Z" fill="#f5a231"/><path d="m22 32 7 7 14-16" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')
    svg("gift.svg", '<path d="M10 28h44v26H10V28Zm0-10h44v10H10V18Z" fill="#ff6b67"/><path d="M32 18v36M10 28h44" stroke="#fff" stroke-width="4"/><path d="M23 18c-8-3-7-12 .5-10C29 9.4 32 18 32 18s3-8.6 8.5-10C48 6 49 15 41 18" fill="none" stroke="#ff6b67" stroke-width="5" stroke-linecap="round"/>')
    svg("trophy.svg", '<path d="M20 12h24v9c0 10-4.5 17-12 19-7.5-2-12-9-12-19v-9Z" fill="#8b62e8"/><path d="M20 18h-8c0 8 4 13 10 14M44 18h8c0 8-4 13-10 14M27 43h10v8H27zM21 52h22" fill="none" stroke="#8b62e8" stroke-width="4" stroke-linecap="round"/>')
    svg("check-green.svg", '<circle cx="32" cy="32" r="22" fill="#eef9ee" stroke="#5dbb61" stroke-width="3"/><path d="m22 32 7 7 14-16" fill="none" stroke="#5dbb61" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')
    svg("bulb.svg", '<path d="M32 6c-10 0-18 7.4-18 17.2 0 6.5 3.5 10.8 7.4 14.6 2.2 2.1 3.6 4.9 3.6 8.1h14c0-3.2 1.4-6 3.6-8.1C46.5 34 50 29.7 50 23.2 50 13.4 42 6 32 6Z" fill="#ffb03b"/><path d="M25 52h14M27 58h10" stroke="#c87916" stroke-width="4" stroke-linecap="round"/>')
    svg("lock.svg", '<path d="M18 30h28v24H18V30Zm8 0v-8a6 6 0 0 1 12 0v8" fill="none" stroke="#9b928d" stroke-width="4" stroke-linejoin="round"/><circle cx="32" cy="42" r="3" fill="#9b928d"/>')


CSS = """
*{box-sizing:border-box}html,body{margin:0;min-height:100%;height:100%;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",Arial,sans-serif;color:#32160f;background:#fff7f1}html.solo-page{background:#33271f}button{font:inherit;border:0;cursor:pointer;-webkit-tap-highlight-color:transparent}.page{width:100%;max-width:640px;min-height:100vh;min-height:100svh;margin:0 auto;padding:22px 18px 34px;background:linear-gradient(180deg,#fff9f5,#fffdfa)}.sheet-page{max-width:905px;padding:24px 22px 34px}.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:34px 24px}.tile h2{margin:0 0 14px;font-size:24px}.num{display:inline-grid;place-items:center;width:36px;height:36px;margin-right:10px;border-radius:50%;background:#ff483f;color:#fff;font-weight:950}.phone{position:relative;height:720px;border-radius:14px;overflow:hidden;background:#fff;box-shadow:0 12px 28px rgba(53,24,14,.14)}.mock{position:absolute;inset:0;background:linear-gradient(180deg,#f5efe9,#ede0d3);filter:brightness(.45)}.modal{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:min(88%,388px);border-radius:18px;background:#fffdfb;box-shadow:0 18px 48px rgba(25,12,6,.28);padding:28px 22px 24px;text-align:center}.close{position:absolute;right:18px;top:18px;width:28px;height:28px;background:transparent;padding:0}.close img{width:100%}.hero{width:158px;height:138px;object-fit:contain;margin:0 auto 8px}.modal h1{margin:6px 0 8px;font-size:32px;line-height:1.15}.modal p{margin:0 0 20px;color:#655b57;line-height:1.65}.product{display:grid;grid-template-columns:124px 1fr;gap:16px;align-items:center;text-align:left;margin:22px 0}.product img{width:124px;height:118px;object-fit:cover;border-radius:8px}.product b{font-size:19px}.hint{display:flex;gap:12px;align-items:flex-start;text-align:left;margin:18px 0 24px;padding:15px;border-radius:12px;background:#fff6eb;color:#7b4b27;line-height:1.55}.hint img{width:28px;flex:0 0 auto}.textarea{height:140px;border:1px solid #eadfd8;border-radius:12px;background:#fff;padding:18px;text-align:left;color:#aaa;position:relative}.textarea::after{content:'0/100';position:absolute;right:16px;bottom:14px;color:#aaa}.chips{display:flex;gap:8px;justify-content:center;margin:14px 0 18px}.chip{flex:1 1 0;min-width:0;height:38px;padding:0 8px;border:1px solid #eadfd8;border-radius:999px;background:#fff;color:#4f4540;font-size:15px;white-space:nowrap}.chip.active{border-color:#ff5a4f;color:#ff3b35;background:#fff4ef}.summary{display:grid;grid-template-columns:1fr 1fr;gap:0;margin:22px 0;border:1px solid #f0ddd2;border-radius:12px;background:#fffaf5}.summary>div{padding:18px;border-right:1px solid #eedfd6}.summary>div:last-child{border-right:0}.summary img{width:46px;vertical-align:middle;margin-right:10px}.big{font-size:30px;font-weight:950}.red{color:#ff3834}.cert{display:grid;grid-template-columns:72px 1fr;gap:14px;align-items:center;text-align:left;margin:18px 0;padding:14px;border:1px solid #e7d8f4;border-radius:12px;background:#fff}.cert img{width:68px}.bar{height:9px;border-radius:999px;background:#e8e1e1;overflow:hidden}.bar i{display:block;width:66%;height:100%;background:#7d45d9}.config{border:1px solid #f0ddd2;border-radius:12px;background:#fffaf4;margin:22px 0;text-align:left}.config-row{display:grid;grid-template-columns:42px 1fr 28px;gap:10px;align-items:center;padding:12px 14px;border-bottom:1px solid #eadfd8}.config-row:last-child{border-bottom:0}.config-row img{width:36px}.config-row small{color:#766c67}.btns{display:grid;grid-template-columns:1fr 1fr;gap:16px}.btn{height:56px;border-radius:999px;font-size:20px;font-weight:950}.primary{color:#fff;background:linear-gradient(135deg,#ff5f5b,#ef2d2f);box-shadow:0 12px 24px rgba(239,45,47,.16)}.outline{color:#4d403a;background:#fff;border:1.3px solid #e6dcd6}body.solo{height:100vh;min-height:100vh;overflow:hidden;background:#33271f}.solo .page{position:fixed;inset:0;display:grid;place-items:center;width:100%;max-width:none;height:100vh;min-height:100vh;padding:0;background:#33271f}.solo .phone{width:100%;max-width:430px;height:100vh;border-radius:0}.toast{position:fixed;left:50%;bottom:28px;transform:translateX(-50%) translateY(16px);opacity:0;padding:12px 18px;border-radius:999px;background:rgba(45,25,18,.88);color:#fff;font-weight:850;transition:.25s}.toast.show{opacity:1;transform:translateX(-50%) translateY(0)}a{text-decoration:none;color:inherit;display:block}@media(max-width:760px){.sheet-page{padding:20px 14px}.grid{grid-template-columns:1fr}.phone{height:710px}.tile h2{font-size:22px}.solo .phone{height:100vh}}@media(max-width:390px){.modal{width:91%;padding:26px 18px}.product{grid-template-columns:96px 1fr}.product img{width:96px;height:92px}.modal h1{font-size:28px}.btn{font-size:18px}}
"""


APPROVE_PRODUCT = """<section class="phone"><div class="mock"></div><div class="modal"><button class="close" data-go="review-recommendations.html"><img src="captain-review-config-modals-assets/icons/close.svg" alt=""></button><img class="hero" src="captain-review-config-modals-assets/icons/check-badge.svg" alt=""><h1>确认通过该产品?</h1><p>通过后进入小凤小队产品库</p><div class="product"><img src="captain-review-config-modals-assets/images/product-thumb.png" alt="产品"><div><b>氨基酸柔顺洗发水套装</b><br><span>个护清洁</span><br><small>成员推荐 · 小美</small></div></div><div class="hint"><img src="captain-review-config-modals-assets/icons/shield-mini.svg" alt=""><span>通过后，队员即可参与投票和写反馈，该产品贡献会计入产品榜和小队总榜。</span></div><div class="btns"><button class="btn outline" data-go="review-recommendations.html">取消</button><button class="btn primary" data-tip="已通过入库">✓ 通过入库</button></div></div></section>"""

REJECT_REASON = """<section class="phone"><div class="mock"></div><div class="modal"><button class="close" data-go="review-recommendations.html"><img src="captain-review-config-modals-assets/icons/close.svg" alt=""></button><img class="hero" src="captain-review-config-modals-assets/icons/reject-shield.svg" alt=""><h1>拒绝推荐</h1><p>请填写拒绝原因，方便成员后续优化</p><div class="textarea">填写原因（选填）</div><p style="text-align:left;margin:18px 0 8px">快速选择原因</p><div class="chips"><button class="chip">重复产品</button><button class="chip">信息不完整</button><button class="chip">不适合本队</button></div><div class="hint"><img src="captain-review-config-modals-assets/icons/bulb.svg" alt=""><span>拒绝后，成员可重新优化后再次推荐</span></div><div class="btns"><button class="btn outline" data-go="review-recommendations.html">取消</button><button class="btn primary" data-tip="已拒绝推荐">确认拒绝</button></div></div></section>"""

APPROVE_FEEDBACK = """<section class="phone"><div class="mock"></div><div class="modal"><button class="close" data-go="review-feedback.html"><img src="captain-review-config-modals-assets/icons/close.svg" alt=""></button><img class="hero" src="captain-review-config-modals-assets/icons/check-badge.svg" alt=""><h1>通过该反馈?</h1><p>确认通过后，贡献和证书进度将更新</p><div class="summary"><div><img src="captain-review-config-modals-assets/icons/pencil.svg" alt="">本次贡献值<br><span class="big red">+20</span> 分</div><div>本产品贡献<br><span class="big">36 → <span class="red">56</span></span> 分</div></div><div class="cert"><img src="captain-review-config-modals-assets/icons/medal-purple.svg" alt=""><div><b style="color:#6e41d8">真实体验官证书</b><br>2/3<div class="bar"><i></i></div><small>再完成 1 条真实反馈即可申请</small></div></div><div class="hint"><img src="captain-review-config-modals-assets/icons/lock.svg" alt=""><span>队员将收到证书进度更新通知</span></div><div class="btns"><button class="btn outline" data-go="review-feedback.html">返回</button><button class="btn primary" data-tip="反馈已通过">✓ 通过反馈</button></div></div></section>"""

SAVE_CONFIG = """<section class="phone"><div class="mock"></div><div class="modal"><button class="close" data-go="captain-dashboard.html"><img src="captain-review-config-modals-assets/icons/close.svg" alt=""></button><img class="hero" src="captain-review-config-modals-assets/icons/check-badge.svg" alt=""><h1>设置已保存</h1><p>本月活动产品和榜单配置已更新</p><div class="config"><div class="config-row"><img src="captain-review-config-modals-assets/icons/gift.svg" alt=""><div><b>活动产品</b><br><small>本月活动产品 8/10</small></div><img src="captain-review-config-modals-assets/icons/check-green.svg" alt=""></div><div class="config-row"><img src="captain-review-config-modals-assets/icons/trophy.svg" alt=""><div><b>榜单配置</b><br><small>10个产品榜 + 1个小队总榜</small></div><img src="captain-review-config-modals-assets/icons/check-green.svg" alt=""></div><div class="config-row"><img src="captain-review-config-modals-assets/icons/gift.svg" alt=""><div><b>纪念品设置</b><br><small>小凤暖心纪念杯（限量30份）</small></div><img src="captain-review-config-modals-assets/icons/check-green.svg" alt=""></div><div class="config-row"><img src="captain-review-config-modals-assets/icons/medal-purple.svg" alt=""><div><b>证书规则</b><br><small>3 个证书模板已启用</small></div><img src="captain-review-config-modals-assets/icons/check-green.svg" alt=""></div></div><div class="btns"><button class="btn outline" data-go="captain-dashboard.html">返回工作台</button><button class="btn primary" data-go="select-monthly-products.html">继续编辑</button></div></div></section>"""


def page(title, content):
    return f"""<!doctype html><html lang="zh-CN" class="solo-page"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><title>{title}</title><style>{CSS}</style></head><body class="solo"><main class="page">{content}</main><div class="toast" id="toast">已完成</div><script>const toast=document.getElementById('toast');function tip(t){{toast.textContent=t;toast.classList.add('show');setTimeout(()=>toast.classList.remove('show'),1400)}}document.querySelectorAll('[data-go]').forEach(b=>b.addEventListener('click',()=>location.href=b.dataset.go));document.querySelectorAll('[data-tip]').forEach(b=>b.addEventListener('click',()=>tip(b.dataset.tip)));document.querySelectorAll('.chip').forEach(b=>b.addEventListener('click',()=>b.classList.toggle('active')));</script></body></html>"""


def make_pages():
    files = {
        "captain-approve-product-modal.html": ("通过推荐产品确认", APPROVE_PRODUCT),
        "captain-reject-reason-modal.html": ("拒绝推荐原因弹窗", REJECT_REASON),
        "captain-approve-feedback-modal.html": ("通过真实反馈确认", APPROVE_FEEDBACK),
        "captain-save-config-success-modal.html": ("保存配置成功弹窗", SAVE_CONFIG),
    }
    for fn, (title, content) in files.items():
        write(ROOT / fn, page(title, content))
    tiles = [
        ("1", "通过推荐产品确认", "captain-approve-product-modal.html", APPROVE_PRODUCT),
        ("2", "拒绝推荐原因弹窗", "captain-reject-reason-modal.html", REJECT_REASON),
        ("3", "通过真实反馈确认", "captain-approve-feedback-modal.html", APPROVE_FEEDBACK),
        ("4", "保存配置成功弹窗", "captain-save-config-success-modal.html", SAVE_CONFIG),
    ]
    tile_html = "".join(f'<article class="tile"><h2><span class="num">{n}</span>{name}</h2><a href="{href}">{content}</a></article>' for n, name, href, content in tiles)
    write(ROOT / "captain-review-config-modals.html", f"""<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><title>队长审核配置弹窗</title><style>{CSS}</style></head><body><main class="page sheet-page"><section class="grid">{tile_html}</section></main></body></html>""")


def main():
    make_assets()
    make_pages()
    print("created captain review config modal pages and assets")


if __name__ == "__main__":
    main()
