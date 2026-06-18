from pathlib import Path
import shutil

import clr

clr.AddReference("System.Drawing")
from System.Drawing import Bitmap, Rectangle
from System.Drawing.Imaging import ImageFormat


BASE = Path(__file__).resolve().parents[1]
ROOT = BASE / "outputs" / "kanzhong-standard-mobile-suite"
REF = BASE / "outputs" / "kanzhong-complete-original-design-pngs" / "32-feedback-upload-modals.png"
ASSETS = ROOT / "feedback-upload-modals-assets"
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
    write(
        ICO / name,
        f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="{view}">
{body}
</svg>
''',
    )


def make_assets():
    IMG.mkdir(parents=True, exist_ok=True)
    ICO.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(REF, IMG / "32-feedback-upload-modals-reference.png")

    crop("product-thumb.png", 66, 178, 92, 83)
    crop("upload-product-1.png", 744, 382, 68, 70)
    crop("upload-product-2.png", 825, 382, 69, 70)
    crop("upload-product-3.png", 909, 382, 69, 70)
    crop("order-proof.png", 790, 585, 192, 79)
    crop("success-certificate.png", 97, 1196, 358, 101)
    crop("supplement-hero.png", 687, 914, 216, 132)

    svg("logo-heart.svg", '<path d="M17.5 15C9 15 4 21.5 4 29.2 4 42.4 20.8 53.3 31.8 58 42.8 53.3 60 42.5 60 29.1 60 21.5 55 15 46.5 15c-5.4 0-10 3-12.9 7.4C30.9 18 26 15 20.8 15h-3.3Z" fill="#ff5c5f"/><path d="M30.6 55.5C21.8 50.4 8.3 40.7 8.3 29.4c0-6.2 3.9-10.8 9.6-10.8 5.2 0 8.9 3.4 11.3 8.2l1.4 2.8 1.4-2.8c2.4-4.8 6.2-8.2 11.2-8.2" fill="none" stroke="#ff9d99" stroke-width="4" stroke-linecap="round"/>')
    svg("close.svg", '<path d="M18 18l28 28M46 18 18 46" fill="none" stroke="#b87455" stroke-width="4" stroke-linecap="round"/>')
    svg("plane.svg", '<path d="M56 10 6 31l21 6 6 21 23-48Z" fill="#fff"/><path d="M27 37 45 20" fill="none" stroke="#ff403b" stroke-width="4" stroke-linecap="round"/>')
    svg("camera.svg", '<rect x="10" y="18" width="44" height="34" rx="10" fill="#ff7b51"/><path d="M22 18l4-7h12l4 7" fill="#ff7b51"/><circle cx="32" cy="35" r="10" fill="#fff"/><circle cx="32" cy="35" r="5" fill="#ff7b51"/>')
    svg("upload.svg", '<circle cx="32" cy="32" r="28" fill="#ff6d59"/><path d="M20 38h24M32 42V20M23 28l9-9 9 9" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')
    svg("lock.svg", '<path d="M18 30h28v24H18V30Zm8 0v-8a6 6 0 0 1 12 0v8" fill="none" stroke="#9b928d" stroke-width="4" stroke-linejoin="round"/><circle cx="32" cy="42" r="3" fill="#9b928d"/>')
    svg("success-badge.svg", '<defs><linearGradient id="g" x1="14" y1="6" x2="52" y2="58"><stop stop-color="#ffd87c"/><stop offset=".6" stop-color="#efa338"/><stop offset="1" stop-color="#c87416"/></linearGradient></defs><path d="M32 4 52 14v16c0 12-7.5 21-20 26C19.5 51 12 42 12 30V14L32 4Z" fill="url(#g)" stroke="#f8c56c" stroke-width="2"/><path d="M21 31l8 8 15-18" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/><path d="M9 37c-4-8-2-17 5-24M55 37c4-8 2-17-5-24" stroke="#f4c874" stroke-width="3" fill="none" stroke-linecap="round"/>')
    svg("medal-purple.svg", '<defs><linearGradient id="p" x1="12" y1="8" x2="52" y2="58"><stop stop-color="#a67cff"/><stop offset="1" stop-color="#6e41d8"/></linearGradient></defs><path d="M16 48v12l8-5 8 5 8-5 8 5V48" fill="#6e41d8"/><path d="M32 5 52 14v16c0 13-8 22-20 27-12-5-20-14-20-27V14L32 5Z" fill="url(#p)"/><circle cx="32" cy="31" r="10" fill="#fff" opacity=".9"/>')
    svg("clipboard-alert.svg", '<defs><linearGradient id="c" x1="18" y1="8" x2="48" y2="56"><stop stop-color="#ffc587"/><stop offset="1" stop-color="#ff6b52"/></linearGradient></defs><path d="M20 12h24a5 5 0 0 1 5 5v34a5 5 0 0 1-5 5H20a5 5 0 0 1-5-5V17a5 5 0 0 1 5-5Z" fill="#ffe5d0"/><path d="M25 8h14l3 8H22l3-8Z" fill="url(#c)"/><circle cx="46" cy="42" r="12" fill="url(#c)"/><path d="M46 34v10" stroke="#fff" stroke-width="4" stroke-linecap="round"/><circle cx="46" cy="49" r="2.5" fill="#fff"/><path d="M24 26h16M24 34h12" stroke="#e9a17c" stroke-width="3" stroke-linecap="round"/>')
    svg("heart.svg", '<path d="M32 52S10 39.2 10 24.9C10 17.3 15 12 22 12c4.5 0 8 2.6 10 6.3C34 14.6 37.5 12 42 12c7 0 12 5.3 12 12.9C54 39.2 32 52 32 52Z" fill="#ff6a64"/>')


CSS = """
*{box-sizing:border-box}html,body{margin:0;min-height:100%;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",Arial,sans-serif;color:#32160f;background:#fff7f1}button{font:inherit;border:0;cursor:pointer;-webkit-tap-highlight-color:transparent}.page{width:100%;max-width:640px;min-height:100svh;margin:0 auto;padding:22px 18px 34px;background:radial-gradient(circle at 90% 8%,rgba(255,202,178,.42),transparent 150px),linear-gradient(180deg,#fff9f5 0%,#fffdfa 55%,#fff7f0 100%)}.sheet-page{max-width:1071px;padding:22px 44px 36px}.brand{text-align:center;margin-bottom:22px}.brand .logo{display:inline-flex;align-items:center;gap:10px;font-size:32px;font-weight:950}.brand img{width:58px}.brand small{display:block;color:#8b543f;font-size:18px}.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:34px 36px}.tile h2{margin:0 0 12px;font-size:22px;color:#6e2919}.num{display:inline-grid;place-items:center;width:24px;height:24px;margin-right:8px;border-radius:50%;background:#ff4d49;color:#fff;font-weight:900;font-size:15px}.phone{position:relative;min-height:672px;border-radius:18px;overflow:hidden;background:linear-gradient(180deg,#fff,#fff9f4);box-shadow:0 14px 34px rgba(85,38,18,.13);border:1px solid #f1d6c4}.drag{width:52px;height:5px;border-radius:9px;background:#c7c1bd;margin:14px auto 0}.close{position:absolute;right:18px;top:24px;width:28px;height:28px;background:transparent;padding:0}.close img{width:100%;height:100%}.product-head{display:grid;grid-template-columns:92px 1fr;gap:18px;align-items:center;padding:28px 22px 16px}.product-head img{width:92px;height:82px;object-fit:cover;border-radius:8px}.product-head h3{margin:0 0 8px;font-size:21px}.product-head p{margin:0;color:#765d53;font-size:15px}.red{color:#ff3936;font-weight:900}.panel{padding:8px 22px 22px}.label{font-size:18px;font-weight:900;margin:18px 0 12px}.label .req{color:#f33}.chips{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}.chip{height:38px;border-radius:999px;border:1px solid #e6dcd6;background:#fff;color:#5f5550}.chip.active{border-color:#ff5750;color:#ff3c38;background:#fff9f8;position:relative}.chip.active::after{content:'✓';position:absolute;right:-4px;top:-8px;width:22px;height:22px;border-radius:50%;background:#ff514a;color:#fff;font-weight:900}.textarea{height:72px;border:1px solid #e6dcd6;border-radius:10px;background:#fff;color:#aaa;padding:16px;font-size:15px;position:relative}.textarea::after{content:'0/200';position:absolute;right:14px;bottom:10px;color:#aaa}.choice{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}.primary{height:52px;border-radius:999px;color:#fff;background:linear-gradient(135deg,#ff5f5b,#ef2c2e);font-size:20px;font-weight:950;box-shadow:0 12px 24px rgba(241,47,48,.16)}.outline{height:48px;border-radius:999px;border:1.5px solid #ff6d68;color:#ee3a36;background:#fff;font-weight:850}.safe{margin-top:12px;text-align:center;color:#8f8884;font-size:14px}.safe img{width:16px;vertical-align:middle;margin-right:5px}.upload-card{border:1px solid #ecdcd2;border-radius:12px;padding:14px 12px;margin-bottom:12px;background:#fff}.upload-title{display:flex;justify-content:space-between;align-items:center;font-weight:900}.plus{color:#ff702d;background:#fff3e8;border-radius:999px;padding:5px 10px;font-size:13px}.upload-body{display:grid;grid-template-columns:164px minmax(0,1fr) 16px;gap:14px;align-items:center;margin-top:12px}.upload-box{height:126px;border:1.5px dashed #ffa49d;border-radius:10px;display:grid;place-items:center;text-align:center;color:#6b5f5a;font-size:13px;background:#fffafa}.upload-box img{width:48px}.thumbs{display:flex;gap:8px;overflow:hidden;min-width:0}.thumbs img{width:58px;height:66px;object-fit:cover;border-radius:8px;flex:0 0 auto}.order{width:100%;max-width:194px;height:82px;object-fit:cover;border-radius:8px}.modal-phone{position:relative;height:552px;border-radius:18px;overflow:hidden;background:#fff}.dim{position:absolute;inset:0;background:rgba(24,18,14,.55);backdrop-filter:blur(1px)}.dialog{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:min(82%,380px);border-radius:18px;background:#fff;padding:24px 18px 20px;text-align:center;box-shadow:0 18px 44px rgba(40,20,10,.25)}.dialog-icon{width:140px;height:110px;object-fit:contain;margin:-56px auto 4px;display:block}.dialog h1{font-size:29px;margin:4px 0 8px}.dialog p{margin:0 0 18px;color:#655b57;line-height:1.65}.big{font-size:30px;color:#ff3b36;font-weight:950}.cert{display:grid;grid-template-columns:78px 1fr 24px;gap:10px;align-items:center;border:1px solid #dfd0f2;border-radius:12px;padding:12px;text-align:left;margin:14px 0}.cert img{width:70px}.bar{height:8px;border-radius:9px;background:#e5e0e0;overflow:hidden}.bar i{display:block;width:66%;height:100%;background:#7a43d8}.dialog-actions{display:grid;grid-template-columns:1fr 1fr;gap:12px}.supplement .dialog-icon{width:190px;height:130px;margin:-30px auto 4px}.need-list{border:1px solid #f0ddd0;border-radius:12px;margin:18px 0;text-align:left}.need{display:grid;grid-template-columns:46px 1fr 94px;align-items:center;gap:10px;padding:12px;border-bottom:1px solid #f0e3da}.need:last-child{border-bottom:0}.need img{width:38px;height:38px}.need b{display:block}.need small{color:#777}.solo .page{display:grid;place-items:center;padding:0}.solo .phone,.solo .modal-phone{width:100%;max-width:430px;min-height:100svh;border-radius:0}.solo .phone{padding-top:0}.toast{position:fixed;left:50%;bottom:28px;transform:translateX(-50%) translateY(16px);opacity:0;padding:12px 18px;border-radius:999px;background:rgba(45,25,18,.88);color:#fff;font-weight:850;transition:.25s}.toast.show{opacity:1;transform:translateX(-50%) translateY(0)}a{text-decoration:none;color:inherit;display:block}@media(max-width:760px){.sheet-page{padding:20px 14px}.grid{grid-template-columns:1fr}.brand .logo{font-size:28px}.phone{min-height:640px}}@media(max-width:390px){.product-head{grid-template-columns:76px 1fr}.product-head img{width:76px;height:70px}.upload-body{grid-template-columns:1fr}.chips,.choice{gap:8px}.dialog{width:88%}}
"""


CSS += ".solo .upload-body{grid-template-columns:156px minmax(0,1fr) 14px;gap:10px}.solo .thumbs{gap:6px}.solo .thumbs img{width:52px;flex-basis:52px}.solo .order{max-width:160px}"


FEEDBACK = """<section class="phone"><div class="drag"></div><button class="close" data-go="feedback.html"><img src="feedback-upload-modals-assets/icons/close.svg" alt=""></button><div class="product-head"><img src="feedback-upload-modals-assets/images/product-thumb.png" alt="产品"><div><h3>氨基酸柔顺洗发水套装</h3><p>小凤小队 · 本产品榜奖金池 <span class="red">¥1,000</span></p></div></div><div class="panel"><div class="label">用了多久 <span class="req">*</span></div><div class="chips"><button class="chip">1周内</button><button class="chip active">1个月</button><button class="chip">3个月</button><button class="chip">半年以上</button></div><div class="label">喜欢哪里 <span class="req">*</span></div><div class="textarea">说说最满意的地方</div><div class="label">不满意哪里 <span style="font-weight:500;color:#777">（选填）</span></div><div class="textarea">说说有待改进的地方</div><div class="label">会推荐给朋友吗 <span class="req">*</span></div><div class="choice"><button class="chip active">会</button><button class="chip">不确定</button><button class="chip">不会</button></div><button class="primary" style="width:100%;margin-top:28px" data-go="feedback-submit-success.html"><img src="feedback-upload-modals-assets/icons/plane.svg" alt="" style="width:24px;vertical-align:middle;margin-right:8px">提交真实反馈</button><div class="safe"><img src="feedback-upload-modals-assets/icons/lock.svg" alt="">我们将严格保护你的个人信息安全</div></div></section>"""

UPLOAD = """<section class="phone"><div class="drag"></div><button class="close" data-go="upload-proof.html"><img src="feedback-upload-modals-assets/icons/close.svg" alt=""></button><div class="product-head"><img src="feedback-upload-modals-assets/images/product-thumb.png" alt="产品"><div><h3>氨基酸柔顺洗发水套装</h3><p>小凤小队 · 本产品榜奖金池 <span class="red">¥1,000</span></p></div></div><div class="panel"><div class="upload-card"><div class="upload-title">产品实拍 <span style="font-weight:500;color:#777">（必填/推荐）</span><span class="plus">+10贡献</span></div><p style="margin:6px 0 0;color:#777">上传正在使用的产品照片，帮助通过审核</p><div class="upload-body"><div class="upload-box"><div><img src="feedback-upload-modals-assets/icons/camera.svg" alt=""><br><b>点击上传产品实拍</b><br>支持 JPG / PNG，最多 6 张</div></div><div class="thumbs"><img src="feedback-upload-modals-assets/images/upload-product-1.png" alt=""><img src="feedback-upload-modals-assets/images/upload-product-2.png" alt=""><img src="feedback-upload-modals-assets/images/upload-product-3.png" alt=""></div><span>›</span></div></div><div class="upload-card"><div class="upload-title">购物截图 <span style="font-weight:500;color:#777">（选填）</span><span class="plus">+10贡献</span></div><p style="margin:6px 0 0;color:#777">上传后更容易通过认证</p><div class="upload-body"><div class="upload-box"><div><img src="feedback-upload-modals-assets/icons/camera.svg" alt=""><br><b>点击上传购物截图</b><br>支持 JPG / PNG，最多 6 张</div></div><img class="order" src="feedback-upload-modals-assets/images/order-proof.png" alt=""><span>›</span></div><p style="margin:10px 0 0;color:#777"><img src="feedback-upload-modals-assets/icons/lock.svg" style="width:16px;vertical-align:middle" alt=""> 可遮挡姓名、手机号、地址等隐私信息</p></div><button class="primary" style="width:100%;margin-top:10px" data-tip="上传资料已保存"><img src="feedback-upload-modals-assets/icons/upload.svg" alt="" style="width:24px;vertical-align:middle;margin-right:8px">保存上传</button></div></section>"""

SUCCESS = """<section class="modal-phone"><div class="dim"></div><div class="dialog"><img class="dialog-icon" src="feedback-upload-modals-assets/icons/success-badge.svg" alt=""><h1>提交成功</h1><p>已提交给小凤小队队长确认</p><p>你已获得 <span class="big">+20</span> 贡献<br>继续参与，解锁证书和小队纪念品</p><div class="cert"><img src="feedback-upload-modals-assets/icons/medal-purple.svg" alt=""><div><b style="color:#7340c9;font-size:19px">真实体验官证书</b><div>2/3 <span class="bar"><i></i></span></div><small>再完成 1 条真实反馈即可申请</small></div><span>›</span></div><div class="dialog-actions"><button class="outline" data-go="leaderboard.html">查看我的贡献</button><button class="primary" data-go="products-list.html">继续参与产品</button></div></div></section>"""

SUPPLEMENT = """<section class="modal-phone supplement"><div class="dialog" style="box-shadow:none;border:1px solid #f0d8c8"><img class="dialog-icon" src="feedback-upload-modals-assets/icons/clipboard-alert.svg" alt=""><h1>队长希望你补充资料</h1><p>请补充产品实拍或购物截图后重新提交，<br>有助于更快通过审核哦~</p><div class="need-list"><div class="need"><img src="feedback-upload-modals-assets/icons/camera.svg" alt=""><div><b>产品实拍</b><small>拍下你正在使用的产品照片</small></div><button class="outline">去补充</button></div><div class="need"><img src="feedback-upload-modals-assets/icons/camera.svg" alt=""><div><b>购物截图 <small>（选填）</small></b><small>可遮挡姓名手机号地址</small></div><button class="outline">去补充</button></div></div><div class="dialog-actions"><button class="outline" data-go="team.html">稍后再说</button><button class="primary" data-go="upload-proof.html">去补充资料</button></div><div class="safe"><img src="feedback-upload-modals-assets/icons/lock.svg" alt="">你的信息我们会严格保密</div></div></section>"""


def page(title, content):
    return f"""<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><title>{title}</title><style>{CSS}</style></head><body class="solo"><main class="page">{content}</main><div class="toast" id="toast">已保存</div><script>const toast=document.getElementById('toast');function tip(t){{toast.textContent=t;toast.classList.add('show');setTimeout(()=>toast.classList.remove('show'),1400)}}document.querySelectorAll('[data-go]').forEach(b=>b.addEventListener('click',()=>location.href=b.dataset.go));document.querySelectorAll('[data-tip]').forEach(b=>b.addEventListener('click',()=>tip(b.dataset.tip)));document.querySelectorAll('.chip').forEach(b=>b.addEventListener('click',()=>{{const p=b.parentElement;p.querySelectorAll('.chip').forEach(x=>x.classList.remove('active'));b.classList.add('active')}}));</script></body></html>"""


def make_pages():
    files = {
        "feedback-bottom-sheet.html": ("写真实反馈底部弹层", FEEDBACK),
        "upload-proof-sheet.html": ("上传资料弹层", UPLOAD),
        "feedback-submit-success.html": ("反馈提交成功弹窗", SUCCESS),
        "feedback-supplement-request.html": ("补充资料提示弹窗", SUPPLEMENT),
    }
    for fn, (title, content) in files.items():
        write(ROOT / fn, page(title, content))

    tiles = [
        ("1", "写真实反馈底部弹层", "feedback-bottom-sheet.html", FEEDBACK),
        ("2", "上传资料弹层", "upload-proof-sheet.html", UPLOAD),
        ("3", "反馈提交成功弹窗", "feedback-submit-success.html", SUCCESS),
        ("4", "补充资料提示弹窗", "feedback-supplement-request.html", SUPPLEMENT),
    ]
    tile_html = "".join(f'<article class="tile"><h2><span class="num">{n}</span>{name}</h2><a href="{href}">{content}</a></article>' for n, name, href, content in tiles)
    gallery = f"""<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><title>看中小队 · 反馈上传弹层</title><style>{CSS}</style></head><body><main class="page sheet-page"><header class="brand"><div class="logo"><img src="feedback-upload-modals-assets/icons/logo-heart.svg" alt="">看中小队</div><small>一起选好物</small></header><section class="grid">{tile_html}</section></main></body></html>"""
    write(ROOT / "feedback-upload-modals.html", gallery)


def patch_links():
    feedback = ROOT / "feedback.html"
    if feedback.exists():
        text = feedback.read_text(encoding="utf-8")
        text = text.replace('>提交真实反馈</button>', ' data-go="feedback-submit-success.html">提交真实反馈</button>')
        if "document.querySelectorAll('[data-go]')" not in text and "</script>" in text:
            text = text.replace("</script>", "document.querySelectorAll('[data-go]').forEach(btn=>btn.addEventListener('click',()=>location.href=btn.dataset.go));\n  </script>")
        feedback.write_text(text, encoding="utf-8")


def main():
    make_assets()
    make_pages()
    patch_links()
    print("created feedback upload modal pages and assets")


if __name__ == "__main__":
    main()
