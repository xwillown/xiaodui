from pathlib import Path
import re
import shutil
import subprocess
import zipfile

ROOT = Path("outputs/kanzhong-standard-mobile-suite")
ASSET_SRC = Path("outputs/assets/css")
MINE_SRC = Path("outputs/kanzhong-redesigned-pages/04-mine-v2")
HOME_SRC = Path(r"C:\Users\Administrator\Documents\Codex\2026-06-12\new-chat\outputs\team-selection.html")
HOME_ASSET_SRC = HOME_SRC.parent / "team-page-assets"
IMG_DIR = ROOT / "images"
ICON_DIR = ROOT / "icons"

for path in [ROOT, IMG_DIR, ICON_DIR]:
    path.mkdir(parents=True, exist_ok=True)

for src in ASSET_SRC.glob("*.png"):
    shutil.copyfile(src, IMG_DIR / src.name)

if (MINE_SRC / "icons" / "svg").exists():
    for src in (MINE_SRC / "icons" / "svg").glob("*.svg"):
        shutil.copyfile(src, ICON_DIR / src.name)

html = r'''<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>看中小队 标准版交互原型</title>
<style>
*{box-sizing:border-box}html,body{margin:0;width:100%;min-height:100%;background:#fff8f3;color:#32170f;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif}button,input,textarea{font:inherit}button{cursor:pointer}.app{width:100%;max-width:640px;min-height:100svh;margin:0 auto;background:radial-gradient(circle at 18% 70px,#fff 0,#fff8f1 220px,transparent 270px),linear-gradient(180deg,#fff8f2,#fffdfb 48%,#fff7f1);padding:18px clamp(14px,4.2vw,24px) 88px;position:relative;overflow-x:hidden}.page{display:none}.page.active{display:block}.top{display:flex;align-items:flex-start;justify-content:space-between;gap:12px}.brand h1,.title h1{margin:0;font-size:clamp(28px,7.5vw,36px);line-height:1.08;font-weight:950;letter-spacing:.2px}.sub{margin-top:8px;color:#6c5d55;font-size:14px;display:flex;align-items:center;gap:8px}.slash{width:36px;height:3px;border-radius:99px;background:#f36f6b}.heart{width:24px;height:24px;animation:floatHeart 3.8s ease-in-out infinite;opacity:.76}@keyframes floatHeart{0%,100%{transform:translateY(0) rotate(-12deg)}45%{transform:translate(4px,-7px) rotate(6deg)}}.top-icons{display:flex;gap:16px;padding-top:4px}.ico{width:24px;height:24px;object-fit:contain}.card{background:rgba(255,255,255,.88);border:1px solid #f0ded6;border-radius:18px;box-shadow:0 14px 38px rgba(98,48,28,.08);overflow:hidden}.section{display:flex;justify-content:space-between;align-items:center;margin:20px 2px 10px}.section h2{margin:0;font-size:22px;font-weight:950}.link{color:#8f6d5c;font-size:13px;white-space:nowrap}.btn{height:38px;border:0;border-radius:999px;background:linear-gradient(135deg,#ff7770,#ef4f52);color:white;font-weight:900;padding:0 18px;white-space:nowrap}.btn.ghost{background:#fff;border:1px solid #eadbd2;color:#56392e}.btn.soft{background:#fff0ef;color:#ef4f52}.tag{display:inline-flex;align-items:center;height:22px;padding:0 8px;border:1px solid #dea467;border-radius:7px;color:#a26324;background:#fff9ec;font-size:12px;font-weight:800;white-space:nowrap}.muted{color:#75675f;font-size:13px}.money{color:#ef4f52!important}.grid2{display:grid;grid-template-columns:1fr 1fr;gap:12px}.hero{margin-top:22px;padding:18px;background:linear-gradient(105deg,#fffaf2,#fff1e8);position:relative}.hero h2{font-size:30px;line-height:1.18;margin:8px 0 8px;font-weight:950}.hero p{margin:0;color:#5f514a;line-height:1.7}.hero-icons{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:18px}.hero-icons div{text-align:center;color:#5d514b;font-size:13px}.hero-icons img{width:36px;height:36px;display:block;margin:0 auto 6px}.souvenir{margin-top:14px;display:grid;grid-template-columns:136px minmax(0,1fr) auto;gap:12px;align-items:center;padding:14px;background:linear-gradient(105deg,#fff8e9,#fff0e5);position:relative}.souvenir img.photo{width:100%;height:92px;object-fit:cover;border-radius:12px}.souvenir h3{margin:0 0 7px;font-size:21px;line-height:1.2}.team-tile{padding:14px;display:grid;grid-template-columns:64px minmax(0,1fr);gap:12px;align-items:center}.avatar{width:60px;height:60px;border-radius:50%;object-fit:cover}.team-tile h3{margin:0;font-size:18px}.meta{display:grid;grid-template-columns:repeat(2,1fr);gap:4px 8px;margin-top:8px;color:#75675f;font-size:13px}.meta b{display:block;color:#2b1b16;font-size:16px}.toolbar{display:flex;gap:10px;overflow-x:auto;padding:2px 0 10px;scrollbar-width:none}.chip{border:1px solid #eadbd2;background:#fff;border-radius:999px;padding:8px 12px;color:#6b544a;white-space:nowrap}.chip.active{background:#fff0ee;border-color:#ffb5b0;color:#ef4f52;font-weight:900}.team-head{margin-top:14px;padding:16px}.switch-strip{display:flex;align-items:center;gap:12px;margin-bottom:14px}.face-stack{display:flex}.face-stack img{width:40px;height:40px;border-radius:50%;border:2px solid #fff;margin-left:-8px}.face-stack img:first-child{margin-left:0}.profile-row{display:grid;grid-template-columns:90px minmax(0,1fr) auto;gap:14px;align-items:center}.profile-row .avatar{width:86px;height:86px}.stats{display:grid;grid-template-columns:repeat(4,1fr);border-top:1px solid #f0ded6;margin-top:16px}.stat{text-align:center;padding:14px 4px;border-right:1px solid #f0ded6}.stat:last-child{border-right:0}.stat img{width:30px;height:30px}.stat b{font-size:24px;display:block;margin-top:4px}.actions{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:14px 0}.action{padding:14px 10px;display:flex;gap:10px;align-items:center}.action img{width:38px;height:38px}.product-row{display:grid;grid-template-columns:94px minmax(0,1fr) auto;gap:12px;padding:13px 0;border-bottom:1px solid #f1e4dd;align-items:center}.product-row:last-child{border-bottom:0}.product-row img{width:94px;height:74px;border-radius:12px;object-fit:cover}.product-row h3{margin:0 0 7px;font-size:17px}.product-list{padding:0 12px}.status{display:inline-flex;border-radius:8px;padding:4px 8px;font-size:12px;font-weight:900}.green{background:#e6f7e9;color:#2b9b43}.orange{background:#fff1dc;color:#d87512}.red{background:#fff0ef;color:#ef4f52}.detail-hero{display:grid;grid-template-columns:42% 1fr;gap:14px;margin-top:18px}.detail-hero .main-img{width:100%;aspect-ratio:1/1.14;border-radius:14px;object-fit:cover}.detail-hero h2{margin:8px 0 7px;font-size:24px;line-height:1.18}.pool{margin-top:10px;padding:12px;border:1px solid #f1d4ad;border-radius:14px;background:linear-gradient(135deg,#fff8e9,#fff1d9)}.pool b{font-size:34px;color:#ef4f52}.tool-card{display:grid;grid-template-columns:repeat(3,1fr);padding:13px;margin-top:14px}.tool-card button{border:0;background:#fff;text-align:center;border-right:1px solid #f0ded6;color:#33211a}.tool-card button:last-child{border-right:0}.tool-card img{width:38px;height:38px;display:block;margin:0 auto 4px}.vote{padding:14px;margin-top:14px}.vote-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}.vote-option{border:1px solid #eadbd2;border-radius:14px;text-align:center;padding:10px 4px;background:#fff}.vote-option.active{border-color:#ef4f52;background:#fff8f7;color:#ef4f52}.rank{padding:14px;margin-top:14px}.rank-row{display:flex;gap:16px;justify-content:space-between;text-align:center}.rank-row img{width:52px;height:52px;border-radius:50%}.form{padding:14px;margin-top:14px}.field{display:flex;align-items:center;justify-content:space-between;border-bottom:1px solid #f0e2dc;padding:13px 0;gap:10px}.field:last-child{border-bottom:0}.cert-grid{display:flex;gap:10px;overflow-x:auto;scroll-snap-type:x mandatory;padding:12px;cursor:grab;scrollbar-width:none}.cert-grid::-webkit-scrollbar{display:none}.cert{flex:0 0 calc((100% - 20px)/3);min-height:92px;border-radius:9px;border:1px solid #efd4b2;background:linear-gradient(135deg,#fffaf3,#fff3df);box-shadow:inset 0 0 0 2px rgba(255,255,255,.68);text-align:center;padding:24px 6px 8px;color:#954b27;font-weight:950;position:relative}.cert:before{content:"";position:absolute;inset:7px;border:1.5px solid currentColor;border-radius:7px;opacity:.15}.cert.purple{background:linear-gradient(135deg,#fbf8ff,#f1eaff);border-color:#dacdf4;color:#724196}.cert.locked{background:linear-gradient(135deg,#f7f7f5,#ecefee);border-color:#d8dcda;color:#73787d}.cert .muted{display:block;margin-top:9px}.cert:after{content:"";position:absolute;right:3px;bottom:-6px;width:34px;height:34px;background:url("icons/cert-medal-gold.svg") center/contain no-repeat}.cert.purple:after{background-image:url("icons/cert-medal-purple.svg")}.cert.locked:after{top:15px;right:10px;bottom:auto;width:20px;height:20px;background-image:url("icons/certificate-lock.svg")}.dots{text-align:center;padding:0 0 12px}.dot{display:inline-block;width:6px;height:6px;border-radius:50%;background:#d6cfca;margin:0 5px}.dot.on{background:#ef5b55}.mine-card{padding:18px 14px 0;margin-top:22px}.mine-top{display:grid;grid-template-columns:86px minmax(0,1fr) auto;gap:14px;align-items:center}.mine-top .avatar{width:82px;height:82px}.verify{display:inline-flex;align-items:center;gap:3px;font-size:13px;color:#9b6a25;border:1px solid #e5c488;background:#fff5dc;border-radius:8px;padding:2px 7px 2px 5px;margin-left:8px}.verify:before{content:"";width:13px;height:13px;background:url("icons/verify-check.svg") center/contain no-repeat;display:inline-block}.task{display:grid;grid-template-columns:40px minmax(0,1fr) auto auto;gap:10px;align-items:center;padding:12px 0;border-bottom:1px solid #f0e2dc}.task img{width:36px;height:36px}.bottom{position:fixed;left:50%;bottom:0;transform:translateX(-50%);width:100%;max-width:640px;height:74px;background:rgba(255,255,255,.95);border-top:1px solid #eadbd2;display:grid;grid-template-columns:repeat(4,1fr);z-index:20}.nav{display:grid;place-items:center;align-content:center;gap:4px;border:0;background:transparent;color:#544842;font-size:12px}.nav img{width:25px;height:25px}.nav.active{color:#ef4f52;font-weight:950}.auth{padding:24px;margin-top:22px}.auth h2{font-size:28px;margin:0 0 10px}.input{width:100%;height:46px;border:1px solid #eadbd2;border-radius:14px;background:#fff;padding:0 14px;margin-top:12px}.avatar-picker{display:flex;gap:12px;align-items:center;margin:14px 0}.avatar-picker img{width:58px;height:58px;border-radius:50%;border:3px solid transparent}.avatar-picker img.active{border-color:#ef4f52}.modal{position:fixed;inset:0;background:rgba(48,25,16,.24);display:none;align-items:flex-end;justify-content:center;z-index:40}.modal.show{display:flex}.sheet{width:100%;max-width:640px;background:#fffdfb;border-radius:22px 22px 0 0;padding:18px 18px 28px;box-shadow:0 -18px 45px rgba(98,48,28,.18)}.sheet h3{margin:0 0 14px;font-size:22px}.team-option{display:flex;align-items:center;gap:12px;padding:12px 0;border-bottom:1px solid #f0e2dc}.team-option img{width:48px;height:48px;border-radius:50%}.toast{position:fixed;left:50%;bottom:88px;transform:translateX(-50%) translateY(20px);background:rgba(47,28,20,.92);color:#fff;border-radius:999px;padding:10px 16px;opacity:0;transition:.25s;z-index:50}.toast.show{opacity:1;transform:translateX(-50%) translateY(0)}@media(max-width:420px){.grid2{grid-template-columns:1fr 1fr}.souvenir{grid-template-columns:112px minmax(0,1fr)}.souvenir>div:last-child{grid-column:1/3}.detail-hero{grid-template-columns:1fr}.product-row{grid-template-columns:82px minmax(0,1fr);}.product-row .side{grid-column:2}.cert{font-size:13px}.profile-row,.mine-top{grid-template-columns:76px minmax(0,1fr)}.profile-row .btn,.mine-top .btn{grid-column:2;justify-self:start}.stats{grid-template-columns:repeat(4,1fr)}.task{grid-template-columns:38px minmax(0,1fr) auto}.task .score{display:none}}
*{min-width:0}html,body{overflow-x:hidden}.app{overflow-x:hidden}.top>*{min-width:0}.brand,.title{min-width:0;flex:1}.top .btn.ghost{padding:0 10px;max-width:92px;overflow:hidden;text-overflow:clip}.hero h2{font-size:clamp(23px,6.5vw,29px);word-break:break-word;overflow-wrap:anywhere}.hero p,.souvenir h3,.team-tile h3,.product-row h3{overflow-wrap:anywhere}.grid2{grid-template-columns:repeat(2,minmax(0,1fr))}.team-tile{min-width:0;grid-template-columns:56px minmax(0,1fr);gap:10px;padding:12px}.team-tile .avatar{width:54px;height:54px}.team-tile h3{font-size:17px;line-height:1.16}.team-tile .btn{height:34px;padding:0 14px;margin-top:6px}.meta{grid-template-columns:1fr;gap:2px}.souvenir{grid-template-columns:128px minmax(0,1fr) auto}.souvenir .btn{padding:0 15px}.product-row>*{min-width:0}@media(max-width:430px){.app{padding-left:14px;padding-right:14px;max-width:430px}.hero{padding:16px 14px}.souvenir{grid-template-columns:104px minmax(0,1fr)}.souvenir>button{grid-column:2;justify-self:start}.grid2{grid-template-columns:1fr;gap:10px}.team-tile{grid-template-columns:58px minmax(0,1fr);text-align:left}.team-tile .avatar{margin:0}.hero-icons{gap:2px}.top .btn.ghost{max-width:78px}.brand h1,.title h1{font-size:30px}.bottom{max-width:430px}.nav{font-size:12px}}
@media(max-width:640px){.grid2{grid-template-columns:1fr!important}.hero h2{font-size:26px!important;line-height:1.22!important}.team-tile{grid-template-columns:64px minmax(0,1fr)!important;text-align:left!important}.team-tile .avatar{margin:0!important}.team-tile .btn{justify-self:start}.souvenir{grid-template-columns:116px minmax(0,1fr)!important}.souvenir>button{grid-column:2;justify-self:start}.top .btn.ghost{max-width:82px;font-size:13px;padding:0 10px}.brand h1,.title h1{font-size:32px}.bottom{max-width:640px}}
.home-ref{background:radial-gradient(circle at 88% 82px,rgba(255,205,184,.55),rgba(255,255,255,0) 190px),linear-gradient(180deg,#fff7f1 0,#fffdfb 36%,#fffaf5 100%);padding-top:16px}.home-top{display:flex;justify-content:space-between;align-items:flex-start;gap:10px}.home-brand{display:flex;align-items:center;gap:8px}.home-brand img{width:48px;height:48px;filter:drop-shadow(0 8px 14px rgba(238,86,82,.12))}.home-brand h1{margin:0;font-size:27px;line-height:1;font-weight:950;color:#3b180e}.home-brand p{margin:4px 0 0;color:#765246;font-size:14px}.home-actions{display:flex;gap:10px;align-items:center}.bell-btn{width:42px;height:42px;border-radius:50%;border:1px solid #f0ded6;background:rgba(255,255,255,.72);position:relative}.bell-btn img{width:22px}.bell-btn span{position:absolute;right:0;top:-4px;background:#ff5e62;color:#fff;border-radius:50%;width:19px;height:19px;line-height:19px;font-size:12px;font-weight:900}.rule-btn{height:42px;border:0;border-radius:999px;background:rgba(70,37,24,.06);color:#4b261b;font-size:17px;font-weight:900;padding:0 16px;white-space:nowrap}.home-hero{padding:48px 10px 18px}.home-hero h2{margin:0;color:#3b180e;font-size:35px;line-height:1.16;font-weight:950;letter-spacing:.2px}.home-hero p{margin:18px 0 0;color:#66544d;font-size:19px;line-height:1.65}.benefits{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:24px}.benefits div{display:flex;align-items:center;gap:10px;justify-content:center;color:#5b4d47;font-size:16px;line-height:1.35}.benefits img{width:48px;height:48px;background:#fff;border:1px solid #f4ded0;border-radius:50%;padding:8px}.home-gift{height:138px;margin-top:16px;border:1px solid #efcfbd;border-radius:18px;overflow:hidden;background:linear-gradient(90deg,#fff8ee 0,#fff4ea 46%,#fff 100%);display:grid;grid-template-columns:minmax(0,1fr) 44%;position:relative}.home-gift .gift-copy{padding:20px 0 16px 20px;z-index:1}.gift-kicker{font-size:15px;color:#7b361e;font-weight:850}.home-gift h3{font-size:27px;line-height:1.16;margin:12px 0 10px;color:#6b2116}.home-gift p{margin:0 0 12px;color:#7a584d;font-size:16px}.home-gift button{height:36px;border-radius:999px;border:1px solid #c98f58;background:#fff8ed;color:#8a461d;font-weight:850;padding:0 14px}.home-gift img{width:100%;height:100%;object-fit:cover}.home-section{display:flex;justify-content:space-between;align-items:flex-end;margin:26px 2px 12px}.home-section h2{margin:0;font-size:25px;font-weight:950}.home-section span{color:#91817a;font-size:16px}.home-team-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}.home-team-card{min-height:138px;border:1px solid #f0ded6;background:rgba(255,255,255,.92);border-radius:17px;padding:16px;display:grid;grid-template-columns:68px minmax(0,1fr);column-gap:12px;position:relative;box-shadow:0 10px 28px rgba(98,48,28,.055)}.home-team-card>img{width:64px;height:64px;border-radius:50%;object-fit:cover}.home-team-card h3{margin:1px 0 8px;font-size:21px;line-height:1.15;white-space:nowrap}.home-team-card em{font-style:normal;font-size:14px;color:#e0a34c;font-weight:700}.home-team-card p{margin:0 0 7px;font-size:16px}.home-team-card b{font-size:22px;color:#ff5a57;margin-left:6px}.home-team-card small{display:block;color:#8a817c;font-size:14px;line-height:1.5}.home-team-card button{position:absolute;right:14px;bottom:14px;height:42px;border:0;border-radius:999px;background:linear-gradient(135deg,#ff7d77,#ef4f52);color:#fff;font-size:18px;font-weight:900;padding:0 18px}.more-leaders{display:block;margin:14px auto 0;height:40px;border:0;border-radius:999px;background:#f7f3f0;color:#695b55;padding:0 34px;font-size:16px}.home-rule{margin-top:12px;border-radius:18px;background:linear-gradient(90deg,#eef8dd,#fbfff0);display:grid;grid-template-columns:60px minmax(0,1fr) auto;gap:12px;align-items:center;padding:14px 18px}.home-rule img{width:48px;height:48px}.home-rule h3{margin:0 0 4px;font-size:18px}.home-rule p{margin:0;color:#6a7162;line-height:1.4}.home-rule button{border:0;background:transparent;color:#5e8a22;font-size:16px;white-space:nowrap}@media(max-width:520px){.home-brand img{width:42px;height:42px}.home-brand h1{font-size:24px}.rule-btn{font-size:15px;padding:0 13px}.home-hero{padding-top:38px}.home-hero h2{font-size:31px}.home-hero p{font-size:17px}.benefits div{font-size:14px}.benefits img{width:42px;height:42px}.home-gift{height:auto;min-height:132px;grid-template-columns:1fr 42%}.home-gift h3{font-size:23px}.home-section h2{font-size:23px}.home-section span{font-size:14px}.home-team-card{padding:13px;grid-template-columns:56px minmax(0,1fr);min-height:126px}.home-team-card>img{width:54px;height:54px}.home-team-card h3{font-size:18px}.home-team-card p{font-size:14px}.home-team-card b{font-size:19px}.home-team-card small{font-size:12px}.home-team-card button{height:36px;font-size:16px;padding:0 14px}.home-rule{grid-template-columns:48px minmax(0,1fr);padding:13px}.home-rule button{grid-column:2;justify-self:start}}
.app{width:100%!important;max-width:640px!important}.bottom{width:100%!important;max-width:640px!important}body{overflow-x:hidden}.home-ref{overflow:hidden!important}.home-ref .home-top,.home-ref .home-hero,.home-ref .home-gift,.home-ref .home-section,.home-ref .home-team-grid,.home-ref .home-rule{max-width:100%;overflow:hidden}.home-ref .home-team-grid{grid-template-columns:repeat(2,minmax(0,1fr))!important;gap:clamp(8px,2.5vw,12px)}.home-ref .home-team-card{min-height:clamp(124px,32vw,148px)!important;padding:clamp(10px,2.8vw,16px) clamp(8px,2.5vw,14px) clamp(48px,12vw,56px)!important;grid-template-columns:clamp(46px,12vw,64px) minmax(0,1fr)!important;column-gap:clamp(8px,2.5vw,12px)!important}.home-ref .home-team-card>img{width:clamp(46px,12vw,64px)!important;height:clamp(46px,12vw,64px)!important}.home-ref .home-team-card h3{font-size:clamp(16px,4.2vw,21px)!important;white-space:normal!important;line-height:1.15!important;margin-bottom:5px!important}.home-ref .home-team-card em{font-size:clamp(11px,3vw,14px)!important}.home-ref .home-team-card p{font-size:clamp(12px,3.4vw,16px)!important;margin-bottom:4px!important}.home-ref .home-team-card b{font-size:clamp(17px,4.6vw,22px)!important;margin-left:4px!important}.home-ref .home-team-card small{font-size:clamp(10px,2.9vw,14px)!important;line-height:1.35!important}.home-ref .home-team-card button{height:clamp(32px,8.8vw,42px)!important;font-size:clamp(14px,4vw,18px)!important;right:clamp(8px,2.5vw,14px)!important;bottom:clamp(8px,2.5vw,14px)!important;padding:0 clamp(12px,3.8vw,18px)!important}.home-ref .benefits{grid-template-columns:repeat(3,minmax(0,1fr))!important}.home-ref .benefits div{font-size:clamp(12px,3.4vw,16px)!important;gap:clamp(5px,2vw,10px)!important}.home-ref .benefits img{width:clamp(36px,10vw,48px)!important;height:clamp(36px,10vw,48px)!important}.home-ref .home-gift{grid-template-columns:minmax(0,1fr) 44%!important}.home-ref .home-gift .gift-copy{padding:clamp(14px,3.8vw,20px) 0 clamp(12px,3.4vw,16px) clamp(14px,4vw,20px)!important}.home-ref .home-gift h3{font-size:clamp(21px,5.4vw,27px)!important}.home-ref .home-gift p{font-size:clamp(13px,3.8vw,16px)!important}.home-ref .home-gift button{height:clamp(32px,8.4vw,36px)!important;font-size:clamp(13px,3.6vw,15px)!important}.home-ref .home-section h2{font-size:clamp(21px,5.6vw,25px)!important}.home-ref .home-section span{font-size:clamp(12px,3.6vw,16px)!important}.home-ref .home-rule{grid-template-columns:clamp(42px,12vw,60px) minmax(0,1fr) auto!important;padding:clamp(12px,3.5vw,18px)!important}.home-ref .home-rule p{font-size:clamp(12px,3.4vw,14px)!important}.home-ref .home-rule button{font-size:clamp(12px,3.4vw,16px)!important}.home-ref .rule-btn{max-width:clamp(92px,25vw,130px)!important;overflow:hidden!important}.home-ref .home-hero h2{font-size:clamp(28px,7.8vw,35px)!important;line-height:1.18!important}@media(max-width:360px){.home-ref .home-team-card{grid-template-columns:42px minmax(0,1fr)!important}.home-ref .home-team-card>img{width:42px!important;height:42px!important}.home-ref .home-team-card button{padding:0 10px!important}.home-ref .home-gift{grid-template-columns:1fr!important}.home-ref .home-gift img{height:96px!important}.home-ref .home-rule{grid-template-columns:42px minmax(0,1fr)!important}.home-ref .home-rule button{grid-column:2;justify-self:start}}
.home-ref .home-hero h2,.home-ref .home-hero p,.home-ref .home-section h2{word-break:break-all;overflow-wrap:anywhere}.home-ref .home-actions{flex:0 0 auto}.home-ref .home-brand{min-width:0}.home-ref .home-brand h1{white-space:nowrap}@media(max-width:430px){.app{max-width:100%!important;padding-left:14px!important;padding-right:14px!important}.home-ref .home-team-grid{grid-template-columns:1fr!important}.home-ref .home-team-card{grid-template-columns:56px minmax(0,1fr)!important;min-height:124px!important}.home-ref .home-team-card>img{width:54px!important;height:54px!important}.home-ref .home-team-card button{right:12px!important;bottom:12px!important}.home-ref .home-hero{padding-left:0!important;padding-right:0!important}.home-ref .home-hero h2{font-size:30px!important;max-width:100%}.home-ref .benefits{gap:4px!important}.home-ref .benefits div{display:grid!important;justify-items:center;text-align:center}.home-ref .home-section{display:block}.home-ref .home-section span{display:block;margin-top:4px}.home-ref .home-gift{grid-template-columns:minmax(0,1fr) 38%!important}.home-ref .home-gift h3{font-size:22px!important}.home-ref .home-rule{grid-template-columns:44px minmax(0,1fr)!important}.home-ref .home-rule button{grid-column:2;justify-self:start}}
@media(max-width:560px){.app{max-width:100%!important;padding-left:14px!important;padding-right:14px!important}.home-ref .home-team-grid{grid-template-columns:1fr!important}.home-ref .home-team-card{grid-template-columns:58px minmax(0,1fr)!important;min-height:124px!important}.home-ref .home-team-card>img{width:54px!important;height:54px!important}.home-ref .home-team-card button{right:12px!important;bottom:12px!important}.home-ref .home-hero{padding-left:0!important;padding-right:0!important}.home-ref .home-hero h2{font-size:30px!important;max-width:100%}.home-ref .benefits{gap:4px!important}.home-ref .benefits div{display:grid!important;justify-items:center;text-align:center}.home-ref .home-section{display:block}.home-ref .home-section span{display:block;margin-top:4px}.home-ref .home-gift{grid-template-columns:minmax(0,1fr) 38%!important}.home-ref .home-gift h3{font-size:22px!important}.home-ref .home-rule{grid-template-columns:44px minmax(0,1fr)!important}.home-ref .home-rule button{grid-column:2;justify-self:start}}
html,body{max-width:100vw!important;overflow-x:hidden!important}.app{width:100vw!important;max-width:100vw!important;margin:0 auto!important}.bottom{width:100vw!important;max-width:100vw!important}.home-ref *{max-width:100%}@media(max-width:560px){.home-ref .home-team-card{padding-bottom:14px!important}.home-ref .home-team-card button{position:static!important;grid-column:2!important;justify-self:start!important;margin-top:8px!important}.home-ref .home-gift{grid-template-columns:1fr!important}.home-ref .home-gift img{height:120px!important}.home-ref .benefits{grid-template-columns:repeat(3,minmax(0,1fr))!important}.home-ref .rule-btn{max-width:92px!important}}
.home-ref .benefits{width:100%!important;display:grid!important;grid-template-columns:repeat(3,minmax(0,1fr))!important}.home-ref .benefits div{min-width:0!important;display:grid!important;justify-items:center!important;text-align:center!important;overflow:hidden!important}.home-ref .benefits span{display:block!important;min-width:0!important;max-width:100%!important;word-break:break-all!important;overflow-wrap:anywhere!important}.home-ref .home-actions{max-width:52%!important;overflow:visible!important}.home-ref .rule-btn{min-width:0!important;text-overflow:clip!important;display:inline-flex!important;align-items:center!important;gap:6px!important}.home-ref .rule-btn i{display:inline-grid;place-items:center;width:19px;height:19px;border:2px solid currentColor;border-radius:50%;font-style:normal;font-size:13px;line-height:1;font-weight:950}.home-ref .bell-btn{overflow:visible!important}.home-ref .bell-btn span{right:-5px!important;top:-7px!important;width:21px!important;height:21px!important;line-height:21px!important;font-size:13px!important;border:2px solid #fff!important}@media(max-width:560px){.home-ref .home-actions{gap:8px!important;max-width:54%!important}.home-ref .bell-btn{width:40px!important;height:40px!important;flex:0 0 40px!important}.home-ref .rule-btn{height:38px!important;max-width:118px!important;font-size:14px!important;padding:0 11px!important}.home-ref .benefits{gap:2px!important}.home-ref .benefits img{width:34px!important;height:34px!important}.home-ref .benefits div{font-size:12px!important;line-height:1.25!important}.home-ref .home-brand img{width:38px!important;height:38px!important}.home-ref .home-brand h1{font-size:23px!important}.home-ref .home-brand p{font-size:13px!important}}
</style>
</head>
<body>
<main class="app">
  <section class="page active home-ref" id="home">
    <div class="home-top">
      <div class="home-brand"><img src="icons/heart-soft.svg"><div><h1>看中小队</h1><p>一起选好物</p></div></div>
      <div class="home-actions"><button class="bell-btn"><img src="icons/bell.svg"><span>3</span></button><button class="rule-btn" data-modal="rules"><i>!</i> 规则说明</button></div>
    </div>
    <header class="home-hero">
      <h2>选一个熟悉的带头人加入</h2>
      <p>跟着小队一起推荐好物、写真 实反馈，<br>解锁证书和小队纪念品。</p>
      <div class="benefits">
        <div><img src="icons/shield-star.svg"><span>小队奖励池<br>每月分配</span></div>
        <div><img src="icons/task-receipt.svg"><span>荣誉证书<br>队长认可</span></div>
        <div><img src="icons/gift.svg"><span>小队纪念品<br>专属礼遇</span></div>
      </div>
    </header>
    <section class="home-gift">
      <div class="gift-copy"><div class="gift-kicker">🎁 本月小队纪念品</div><h3>小凤小队 · 暖心纪念杯</h3><p>完成真实反馈，领取专属纪念品</p><button data-page="team">查看领取条件 ›</button></div>
      <img src="images/souvenir-home.png">
    </section>
    <div class="home-section"><h2>选择你想加入的小队</h2><span>可同时加入多个小队</span></div>
    <div class="home-team-grid">
      <article class="home-team-card"><img src="images/leader-xiaofeng.png"><div><h3>小凤小队 <em>♛ 队长</em></h3><p>奖励池 <b>¥5,000</b></p><small>👥 128人活跃</small><small>♙ 6/10 本月活动</small></div><button data-modal="join">加入小队</button></article>
      <article class="home-team-card"><img src="images/leader-jinge.png"><div><h3>金哥小队 <em>♛ 队长</em></h3><p>奖励池 <b>¥4,500</b></p><small>👥 96人活跃</small><small>♙ 5/10 本月活动</small></div><button data-modal="join">加入小队</button></article>
      <article class="home-team-card"><img src="images/leader-najie.png"><div><h3>娜姐小队 <em>♛ 队长</em></h3><p>奖励池 <b>¥4,200</b></p><small>👥 142人活跃</small><small>♙ 7/10 本月活动</small></div><button data-modal="join">加入小队</button></article>
      <article class="home-team-card"><img src="images/leader-pangayi.png"><div><h3>胖阿姨小队 <em>♛ 队长</em></h3><p>奖励池 <b>¥3,800</b></p><small>👥 110人活跃</small><small>♙ 6/10 本月活动</small></div><button data-modal="join">加入小队</button></article>
      <article class="home-team-card"><img src="images/leader-zhouayi.png"><div><h3>周阿姨小队 <em>♛ 队长</em></h3><p>奖励池 <b>¥3,600</b></p><small>👥 85人活跃</small><small>♙ 5/10 本月活动</small></div><button data-modal="join">加入小队</button></article>
      <article class="home-team-card"><img src="images/leader-hongjie.png"><div><h3>红姐小队 <em>♛ 队长</em></h3><p>奖励池 <b>¥3,500</b></p><small>👥 98人活跃</small><small>♙ 6/10 本月活动</small></div><button data-modal="join">加入小队</button></article>
      <article class="home-team-card"><img src="images/leader-hongjie.png"><div><h3>徐红小队 <em>♛ 队长</em></h3><p>奖励池 <b>¥3,300</b></p><small>👥 76人活跃</small><small>♙ 4/10 本月活动</small></div><button data-modal="join">加入小队</button></article>
      <article class="home-team-card"><img src="images/leader-najie.png"><div><h3>冷眉小队 <em>♛ 队长</em></h3><p>奖励池 <b>¥3,200</b></p><small>👥 64人活跃</small><small>♙ 5/10 本月活动</small></div><button data-modal="join">加入小队</button></article>
    </div>
    <button class="more-leaders">查看全部带头人⌄</button>
    <section class="home-rule"><img src="icons/shield-star.svg"><div><h3>产品归属规则</h3><p>同一产品只能在一个小队录入，已被其他小队录入的产品，无法重复录入。</p></div><button data-modal="rules">去了解 ›</button></section>
  </section>

  <section class="page" id="team">
    <div class="top"><button class="btn ghost" data-page="home">首页</button><button class="btn ghost" data-modal="switch">切换小队</button><div class="top-icons"><img class="ico" src="icons/bell.svg"><img class="ico" src="icons/settings.svg"></div></div>
    <section class="card team-head"><div class="switch-strip"><div class="face-stack"><img src="images/leader-xiaofeng.png"><img src="images/leader-najie.png"><img src="images/leader-hongjie.png"></div><span class="muted">已加入 3 个小队</span><button class="btn" data-modal="switch">切换</button></div><div class="profile-row"><img class="avatar" src="images/leader-xiaofeng.png"><div><h1>小凤小队 <span class="tag">队长</span></h1><p class="muted">一起推荐好物，认真反馈拿认可</p></div><button class="btn ghost" data-modal="settings">小队设置</button></div><div class="stats"><div class="stat"><img src="icons/star.svg"><span class="muted">本月总奖金</span><b class="money">¥8,000</b></div><div class="stat"><img src="icons/bag.svg"><span class="muted">活动产品</span><b>8/10</b></div><div class="stat"><img src="icons/team.svg"><span class="muted">队员</span><b>128</b></div><div class="stat"><img src="icons/shield-star.svg"><span class="muted">我的排名</span><b>12</b></div></div></section>
    <div class="actions"><button class="card action" data-modal="recommend"><img src="icons/gift.svg"><span>推荐产品</span></button><button class="card action" data-modal="feedback"><img src="icons/task-feedback.svg"><span>写真反馈</span></button><button class="card action" data-page="rank"><img src="icons/star.svg"><span>看总榜</span></button></div>
    <section class="card souvenir"><img class="photo" src="images/souvenir-cup.png"><div><div class="tag">本月小队纪念品</div><h3>小凤暖心纪念杯</h3><p class="muted">真实反馈 + 产品实拍可申请领取</p></div><button class="btn" data-modal="claim">申请领取</button></section>
    <div class="section"><h2>本月活动产品</h2><span class="link" data-page="products">全部产品</span></div>
    <section class="card product-list">
      <div class="product-row"><img src="images/product-shampoo.png"><div><h3>氨基酸柔顺洗发水套装</h3><p class="muted">产品榜奖金池 <b class="money">¥1,000</b> · 236人参与</p></div><div class="side"><span class="status green">征集中</span><button class="btn" data-page="product">参与</button></div></div>
      <div class="product-row"><img src="images/product-kettle.png"><div><h3>养生壶 1.5L</h3><p class="muted">产品榜奖金池 <b class="money">¥800</b> · 189人参与</p></div><div class="side"><span class="status orange">价格投票中</span><button class="btn" data-page="product">参与</button></div></div>
      <div class="product-row"><img src="images/product-cream.png"><div><h3>保湿修护面霜</h3><p class="muted">产品榜奖金池 <b class="money">¥600</b> · 132人参与</p></div><div class="side"><span class="status red">直播预告</span><button class="btn" data-page="product">参与</button></div></div>
    </section>
  </section>

  <section class="page" id="products">
    <div class="top"><div class="title"><h1>小队产品</h1><div class="sub"><span class="slash"></span>大家选出来的好物</div></div><button class="btn" data-modal="recommend">推荐产品</button></div>
    <div class="toolbar"><span class="chip active">全部</span><span class="chip">征集中</span><span class="chip">价格投票</span><span class="chip">直播预告</span></div>
    <section class="card product-list">
      <div class="product-row"><img src="images/product-shampoo.png"><div><h3>氨基酸柔顺洗发水套装</h3><p class="muted">128人想买 · 42条真实反馈</p><b class="money">奖金池 ¥1,000</b></div><button class="btn" data-page="product">查看</button></div>
      <div class="product-row"><img src="images/product-kettle.png"><div><h3>养生壶 1.5L</h3><p class="muted">89人想买 · 28条反馈</p><b class="money">奖金池 ¥800</b></div><button class="btn" data-page="product">查看</button></div>
      <div class="product-row"><img src="images/product-cream.png"><div><h3>保湿修护面霜</h3><p class="muted">72人想买 · 19条反馈</p><b class="money">奖金池 ¥600</b></div><button class="btn" data-page="product">查看</button></div>
    </section>
  </section>

  <section class="page" id="product">
    <div class="top"><button class="btn ghost" data-page="products">返回</button><div class="tag">小凤小队</div></div>
    <section class="detail-hero"><img class="main-img" src="images/product-shampoo.png"><div><span class="status green">征集中</span><h2>氨基酸柔顺洗发水套装</h2><p class="muted">温和清洁 · 柔顺蓬松不毛躁</p><p>❤️ 128人想买　💬 42条真实反馈</p><div class="pool"><span>本产品榜奖金池</span><br><b>¥1,000</b></div></div></section>
    <section class="card tool-card"><button data-modal="want"><img src="icons/heart-soft.svg">我想买</button><button data-modal="feedback"><img src="icons/task-feedback.svg">写真反馈</button><button data-modal="upload"><img src="icons/task-camera.svg">上传实拍</button></section>
    <section class="card vote"><h2>你能接受的价格？</h2><div class="vote-grid"><div class="vote-option">69元内<br><span class="muted">68票</span></div><div class="vote-option active">79元内<br><span class="muted">112票</span></div><div class="vote-option">99元内<br><span class="muted">39票</span></div><div class="vote-option">看直播优惠<br><span class="muted">17票</span></div></div></section>
    <section class="card rank"><div class="section" style="margin:0 0 10px"><h2>产品贡献榜 TOP5</h2><span class="link">完整榜单</span></div><div class="rank-row"><div><img src="images/leader-najie.png"><b>小雨滴</b><br>128分</div><div><img src="images/leader-xiaofeng.png"><b>花花</b><br>96分</div><div><img src="images/leader-hongjie.png"><b>小美</b><br>78分</div><div><img src="images/leader-pangayi.png"><b>阳光</b><br>56分</div></div></section>
    <section class="card form"><h2>提交真实反馈</h2><div class="field"><span>用了多久 *</span><span class="link">请选择使用时长 ›</span></div><div class="field"><span>喜欢哪里 *</span><span class="link">说说优点 ›</span></div><div class="field"><span>不满意哪里</span><span class="link">说说可改进 ›</span></div><div class="field"><span>购物截图</span><button class="btn soft" data-modal="upload">去上传</button></div></section>
  </section>

  <section class="page" id="mine">
    <div class="top"><div class="title"><h1>我的小队身份</h1><div class="sub"><span class="slash"></span>一起选好物，一起被看见 <img class="heart" src="icons/heart-soft.svg"></div></div><div class="top-icons"><img class="ico" src="icons/bell.svg"><img class="ico" src="icons/settings.svg"></div></div>
    <section class="card mine-card"><div class="mine-top"><img class="avatar" src="images/leader-najie.png"><div><h1>小美 <span class="verify">已认证</span></h1><p class="muted">认真生活，热爱分享好物</p></div><button class="btn ghost" data-page="profile">个人资料</button></div><div class="stats"><div class="stat"><img src="icons/joined-teams.svg"><span class="muted">已加入小队</span><b>3</b></div><div class="stat"><img src="icons/star.svg"><span class="muted">本月总贡献</span><b>286</b></div><div class="stat"><img src="icons/shield-star.svg"><span class="muted">获得证书</span><b>2</b></div><div class="stat"><img src="icons/gift.svg"><span class="muted">待领纪念品</span><b>1</b></div></div></section>
    <div class="section"><h2>我加入的小队</h2><span class="link" data-modal="switch">全部小队</span></div>
    <section class="card product-list"><div class="product-row"><img src="images/leader-xiaofeng.png"><div><h3>小凤小队 <span class="tag">队长</span></h3><p class="muted">本月总奖金 <b class="money">¥5,000</b> · 我的贡献128 · 排名12</p></div><button class="btn" data-page="team">进入小队</button></div><div class="product-row"><img src="images/leader-najie.png"><div><h3>娜姐小队 <span class="tag">队长</span></h3><p class="muted">本月总奖金 <b class="money">¥3,000</b> · 我的贡献86 · 排名18</p></div><button class="btn" data-page="team">进入小队</button></div></section>
    <section class="card souvenir"><img class="photo" src="images/souvenir-cup.png"><div><div class="tag">待领取的小队纪念品</div><h3>小凤暖心纪念杯</h3><p class="muted">完成条件，可申请领取</p></div><button class="btn" data-modal="claim">申请领取</button></section>
    <div class="section"><h2>我的荣誉证书</h2><span class="link" data-page="certs">全部证书</span></div>
    <section class="card"><div class="cert-grid"><div class="cert">真实体验官<span class="muted">小凤小队</span></div><div class="cert purple">认证真实体验官<span class="muted">娜姐小队</span></div><div class="cert locked">小队贡献之星<span class="muted">达成条件后解锁</span></div><div class="cert">真实体验官<span class="muted">红姐小队</span></div><div class="cert purple">优选推荐官<span class="muted">小凤小队</span></div><div class="cert locked">金牌体验官<span class="muted">达成条件后解锁</span></div></div><div class="dots"><span class="dot on"></span><span class="dot"></span><span class="dot"></span></div></section>
    <div class="section"><h2>本月待完成</h2><span class="muted">完成可获得贡献值</span></div>
    <section class="card product-list"><div class="task"><img src="icons/task-feedback.svg"><div><b>写1条真实反馈</b><br><span class="muted">分享你的使用感受</span></div><span class="money score">+20</span><button class="btn soft" data-modal="feedback">去完成</button></div><div class="task"><img src="icons/task-camera.svg"><div><b>上传产品实拍</b><br><span class="muted">拍下你正在用的产品</span></div><span class="money score">+10</span><button class="btn soft" data-modal="upload">去上传</button></div></section>
  </section>

  <section class="page" id="certs"><div class="top"><button class="btn ghost" data-page="mine">返回</button><div class="title"><h1>全部证书</h1><div class="sub"><span class="slash"></span>你的真实体验记录</div></div></div><section class="card"><div class="cert-grid" style="flex-wrap:wrap;overflow:visible"><div class="cert">真实体验官<span class="muted">小凤小队</span></div><div class="cert purple">认证真实体验官<span class="muted">娜姐小队</span></div><div class="cert locked">小队贡献之星<span class="muted">达成条件后解锁</span></div><div class="cert">优选推荐官<span class="muted">红姐小队</span></div><div class="cert purple">认真反馈官<span class="muted">胖阿姨小队</span></div><div class="cert locked">金牌体验官<span class="muted">达成条件后解锁</span></div></div></section></section>

  <section class="page" id="profile"><div class="top"><button class="btn ghost" data-page="mine">返回</button><div class="title"><h1>设置头像昵称</h1><div class="sub"><span class="slash"></span>让队长和队友认识你</div></div></div><section class="card auth"><h2>完善资料</h2><div class="avatar-picker"><img class="active" src="images/leader-najie.png"><img src="images/leader-xiaofeng.png"><img src="images/leader-hongjie.png"></div><input class="input" value="小美"><input class="input" value="认真生活，热爱分享好物"><button class="btn" style="width:100%;margin-top:16px" data-page="mine">保存资料</button></section></section>

  <section class="page" id="auth"><div class="top"><div class="title"><h1>欢迎加入看中小队</h1><div class="sub"><span class="slash"></span>一起选好物，一起被看见</div></div></div><section class="card auth"><h2>手机号登录 / 注册</h2><input class="input" placeholder="请输入手机号"><input class="input" placeholder="验证码"><button class="btn" style="width:100%;margin-top:16px" data-page="profile">登录并设置头像</button></section></section>
  <section class="page" id="rank"><div class="top"><button class="btn ghost" data-page="team">返回</button><div class="title"><h1>小队总榜</h1><div class="sub"><span class="slash"></span>看大家的真实贡献</div></div></div><section class="card product-list"><div class="product-row"><img src="images/leader-najie.png"><div><h3>小雨滴</h3><p class="muted">反馈12条 · 实拍8张</p></div><b>328分</b></div><div class="product-row"><img src="images/leader-xiaofeng.png"><div><h3>花花</h3><p class="muted">反馈9条 · 实拍6张</p></div><b>286分</b></div><div class="product-row"><img src="images/leader-hongjie.png"><div><h3>小美</h3><p class="muted">反馈6条 · 实拍4张</p></div><b>236分</b></div></section></section>
</main>

<nav class="bottom"><button class="nav active" data-page="home"><img src="icons/home.svg">首页</button><button class="nav" data-page="team"><img src="icons/team.svg">小队</button><button class="nav" data-page="products"><img src="icons/bag.svg">产品</button><a class="nav" href="../kanzhong-redesigned-pages/04-mine-v2/design-source.html"><img src="icons/mine-active.svg">我的</a></nav>

<div class="modal" id="modal"><div class="sheet"><h3 id="modalTitle">标题</h3><div id="modalBody"></div><button class="btn" style="width:100%;margin-top:14px" data-close>完成</button></div></div>
<div class="toast" id="toast">已完成</div>
<script>
const pages=[...document.querySelectorAll('.page')], navs=[...document.querySelectorAll('.nav')];
function showPage(id){pages.forEach(p=>p.classList.toggle('active',p.id===id));navs.forEach(n=>n.classList.toggle('active',n.dataset.page===id));window.scrollTo({top:0,behavior:'smooth'});}
document.addEventListener('click',e=>{const p=e.target.closest('[data-page]');if(p){showPage(p.dataset.page)} const m=e.target.closest('[data-modal]');if(m){openModal(m.dataset.modal)} if(e.target.closest('[data-close]')) closeModal();});
const modal=document.getElementById('modal'), modalTitle=document.getElementById('modalTitle'), modalBody=document.getElementById('modalBody');
const modalContent={
rules:['规则说明','<p class="muted">同一产品只能由一个小队录入；每队每月最多选择10个活动产品。贡献来自想买、真实反馈、产品实拍、价格投票等行为。</p>'],
join:['加入小队','<p>已为你加入小凤小队。</p><p class="muted">你可以同时加入多个小队，但同一产品只归属一个小队。</p>'],
switch:['切换小队','<div class="team-option"><img src="images/leader-xiaofeng.png"><div><b>小凤小队</b><br><span class="muted">128位队员</span></div></div><div class="team-option"><img src="images/leader-najie.png"><div><b>娜姐小队</b><br><span class="muted">96位队员</span></div></div><div class="team-option"><img src="images/leader-hongjie.png"><div><b>红姐小队</b><br><span class="muted">72位队员</span></div></div>'],
feedback:['写真反馈','<textarea class="input" style="height:110px;padding-top:12px" placeholder="说说真实使用感受"></textarea><input class="input" placeholder="用了多久"><input class="input" placeholder="喜欢哪里">'],
upload:['上传实拍 / 购物截图','<p class="muted">上传后更容易通过真实体验认证。</p><button class="btn soft">选择图片</button>'],
claim:['申请领取纪念品','<p>小凤暖心纪念杯</p><p class="muted">你已完成真实反馈和产品实拍，可申请领取。剩余名额：12份。</p>'],
recommend:['推荐产品','<input class="input" placeholder="产品名称"><input class="input" placeholder="推荐理由"><p class="muted">队长可从推荐中选择10个进入本月奖金池活动。</p>'],
settings:['小队设置','<p class="muted">队长可设置本月纪念品、证书名称、专属奖励和活动产品名额。</p>'],
want:['我想买','<p>已记录你的想买意向。</p><p class="muted">人数达到一定数量后，小队会预告直播时间。</p>']
};
function openModal(key){const [t,b]=modalContent[key]||['提示','<p>已完成</p>'];modalTitle.textContent=t;modalBody.innerHTML=b;modal.classList.add('show')}
function closeModal(){modal.classList.remove('show');toast.classList.add('show');setTimeout(()=>toast.classList.remove('show'),1400)}
modal.addEventListener('click',e=>{if(e.target===modal)closeModal()});
document.querySelectorAll('.cert-grid').forEach(grid=>{let down=false,x=0,left=0;grid.addEventListener('pointerdown',e=>{down=true;x=e.clientX;left=grid.scrollLeft;grid.setPointerCapture?.(e.pointerId)});grid.addEventListener('pointermove',e=>{if(down)grid.scrollLeft=left-(e.clientX-x)});['pointerup','pointercancel','pointerleave'].forEach(ev=>grid.addEventListener(ev,()=>down=false));});
</script>
</body></html>'''

(ROOT / "index.html").write_text(html, encoding="utf-8")

if HOME_SRC.exists():
    home_asset_dir = ROOT / "team-page-assets"
    if home_asset_dir.exists():
        shutil.rmtree(home_asset_dir)
    if HOME_ASSET_SRC.exists():
        shutil.copytree(HOME_ASSET_SRC, home_asset_dir)

    home_html = HOME_SRC.read_text(encoding="utf-8")
    mine_url = "../kanzhong-redesigned-pages/04-mine-v2/design-source.html"
    home_html = re.sub(
        r'<button class="tab" type="button" data-tab="我的">\s*'
        r'<img src="\./team-page-assets/bottom-mine\.png" alt="" />\s*'
        r"<span>我的</span>\s*</button>",
        f'<a class="tab" href="{mine_url}">\n'
        '      <img src="./team-page-assets/bottom-mine.png" alt="" />\n'
        "      <span>我的</span>\n"
        "    </a>",
        home_html,
        flags=re.S,
    )
    home_html = home_html.replace(
        "</style>",
        """
    html,
    body {
      width: 100%;
      max-width: 100vw;
      overflow-x: hidden;
    }

    .phone {
      width: 100%;
      max-width: 426px;
      padding-left: clamp(10px, 3.5vw, 15px);
      padding-right: clamp(10px, 3.5vw, 15px);
    }

    .topbar,
    .section-head,
    .team-card,
    .team-main,
    .team-foot,
    .tabbar {
      min-width: 0;
    }

    .logo {
      width: clamp(116px, 34vw, 130px);
      flex: 0 1 auto;
    }

    .top-actions {
      flex: 0 0 auto;
      gap: clamp(6px, 2.4vw, 10px);
    }

    .icon-image-button {
      width: clamp(34px, 9.4vw, 36px);
      height: clamp(34px, 9.4vw, 36px);
      overflow: visible;
    }

    .badge {
      top: -4px;
      right: -4px;
    }

    .rule-button {
      width: clamp(78px, 22vw, 83px);
      height: clamp(27px, 7.8vw, 29px);
      flex: 0 0 auto;
    }

    .headline {
      font-size: clamp(22px, 6.4vw, 24px);
      overflow-wrap: anywhere;
    }

    .subtitle {
      max-width: min(255px, 78vw);
      font-size: clamp(12px, 3.4vw, 13px);
    }

    .benefits {
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 0;
    }

    .benefit {
      grid-template-columns: clamp(30px, 9.4vw, 44px) minmax(0, 1fr);
      gap: clamp(4px, 1.8vw, 8px);
      padding: 0 clamp(2px, 1.2vw, 4px);
    }

    .benefit + .benefit {
      padding-left: clamp(7px, 3vw, 13px);
    }

    .benefit img {
      width: clamp(30px, 10vw, 40px);
      height: clamp(30px, 10vw, 40px);
    }

    .benefit-title {
      font-size: clamp(11px, 3.2vw, 13px);
    }

    .benefit-sub {
      font-size: clamp(9px, 2.8vw, 11px);
    }

    .promo {
      max-width: 100%;
    }

    .section-head h2 {
      font-size: clamp(14px, 4vw, 15px);
    }

    .section-head span {
      flex: 0 0 auto;
      white-space: nowrap;
      font-size: clamp(11px, 3.2vw, 12px);
    }

    .team-grid {
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: clamp(7px, 2.2vw, 9px);
    }

    .team-card {
      padding: clamp(7px, 2.5vw, 9px);
      min-height: clamp(102px, 29vw, 108px);
    }

    .team-main {
      grid-template-columns: clamp(44px, 14vw, 54px) minmax(0, 1fr);
      gap: clamp(6px, 2.2vw, 9px);
    }

    .avatar {
      width: clamp(44px, 14vw, 54px);
      height: clamp(44px, 14vw, 54px);
    }

    .team-name {
      font-size: clamp(12px, 3.5vw, 13px);
    }

    .leader {
      padding: 0 clamp(3px, 1.4vw, 5px);
      font-size: clamp(9px, 2.7vw, 10px);
    }

    .reward-label,
    .stats {
      font-size: clamp(9px, 2.8vw, 10px);
    }

    .reward {
      font-size: clamp(14px, 4.4vw, 16px);
    }

    .join {
      min-width: clamp(54px, 16vw, 62px);
      height: clamp(24px, 7vw, 26px);
      padding: 0 clamp(7px, 2.6vw, 10px);
      font-size: clamp(11px, 3.2vw, 12px);
    }

    .more {
      width: min(190px, 58vw);
    }

    .tabbar {
      width: 100%;
      max-width: 426px;
      padding-left: clamp(12px, 4vw, 16px);
      padding-right: clamp(12px, 4vw, 16px);
    }

    .tab {
      text-decoration: none;
      color: inherit;
    }

    @media (max-width: 340px) {
      .team-grid {
        gap: 7px;
      }

      .team-card {
        padding: 7px 6px;
      }

      .team-main {
        grid-template-columns: 40px minmax(0, 1fr);
      }

      .avatar {
        width: 40px;
        height: 40px;
      }

      .benefit {
        display: block;
        text-align: center;
      }

      .benefit img {
        display: block;
        margin: 0 auto 4px;
      }
    }

    :root {
      --fit-scale: 1;
    }

    .phone {
      width: 426px !important;
      max-width: none !important;
      left: 50%;
      margin-left: -213px;
      transform: scale(var(--fit-scale, 1));
      transform-origin: top center;
    }

    .tabbar {
      width: 426px !important;
      max-width: none !important;
      transform: translateX(-50%) scale(var(--fit-scale, 1));
      transform-origin: bottom center;
    }

    @media (max-width: 425px) { :root { --fit-scale: .998; } }
    @media (max-width: 414px) { :root { --fit-scale: .972; } }
    @media (max-width: 400px) { :root { --fit-scale: .939; } }
    @media (max-width: 390px) { :root { --fit-scale: .915; } }
    @media (max-width: 375px) { :root { --fit-scale: .88; } }
    @media (max-width: 360px) { :root { --fit-scale: .845; } }
    @media (max-width: 340px) { :root { --fit-scale: .798; } }
    @media (max-width: 320px) { :root { --fit-scale: .751; } }

    .phone {
      width: 100% !important;
      max-width: 640px !important;
      left: auto !important;
      margin: 0 auto !important;
      transform: none !important;
    }

    .tabbar {
      width: 100% !important;
      max-width: 640px !important;
      transform: translateX(-50%) !important;
    }

    @media (max-width: 640px) {
      .tabbar {
        left: 0 !important;
        transform: none !important;
      }
    }

    .tabbar {
      position: fixed !important;
      left: 50% !important;
      bottom: 0 !important;
      width: 100% !important;
      max-width: 640px !important;
      height: 72px !important;
      padding: 0 !important;
      border-top: 1px solid #eadbd2 !important;
      background: rgba(255, 255, 255, .95) !important;
      box-shadow: none !important;
      display: grid !important;
      grid-template-columns: repeat(4, 1fr) !important;
      z-index: 10 !important;
      transform: translateX(-50%) !important;
    }

    .tab {
      display: grid !important;
      place-items: center !important;
      align-content: center !important;
      gap: 4px !important;
      padding: 0 !important;
      color: #544842 !important;
      background: transparent !important;
      border: 0 !important;
      font-size: 12px !important;
      line-height: 1.2 !important;
      text-decoration: none !important;
    }

    .tab img {
      width: 25px !important;
      height: 25px !important;
      object-fit: contain !important;
      opacity: 1 !important;
    }

    .tab.active {
      color: #ef4f52 !important;
      font-weight: 900 !important;
    }

    @media (max-width: 640px) {
      .tabbar {
        left: 0 !important;
        width: 100% !important;
        max-width: 100% !important;
        transform: none !important;
      }
    }
  </style>""",
        1,
    )
    home_html = home_html.replace(
        '<img src="./team-page-assets/bottom-home.png" alt="" />',
        '<img src="icons/home.svg" alt="" />',
    ).replace(
        '<img src="./team-page-assets/bottom-team.png" alt="" />',
        '<img src="icons/team.svg" alt="" />',
    ).replace(
        '<img src="./team-page-assets/bottom-product.png" alt="" />',
        '<img src="icons/bag.svg" alt="" />',
    ).replace(
        '<img src="./team-page-assets/bottom-mine.png" alt="" />',
        '<img src="icons/mine-active.svg" alt="" />',
    )
    home_html = home_html.replace(
        "</body>",
        """  <script>
    (function () {
      const BASE_WIDTH = 426;

      function fitHome() {
        const phone = document.querySelector(".phone");
        if (!phone) return;
        const cssScale = parseFloat(getComputedStyle(document.documentElement).getPropertyValue("--fit-scale")) || 1;
        const fullHeight = phone.scrollHeight;
        phone.style.marginBottom = Math.round(fullHeight * (cssScale - 1)) + "px";
        document.body.style.minHeight = Math.ceil(fullHeight * cssScale) + "px";
      }

      window.addEventListener("resize", fitHome, { passive: true });
      window.addEventListener("orientationchange", fitHome, { passive: true });
      fitHome();
      requestAnimationFrame(fitHome);
      window.addEventListener("load", fitHome, { once: true });
    })();
  </script>
</body>""",
        1,
    )
    (ROOT / "index.html").write_text(home_html, encoding="utf-8")

readme = """# 看中小队标准版手机端交互原型

- `index.html`：整套手机端交互页面
- `images/`：页面图片素材
- `icons/`：独立 SVG 图标素材
- `suite-preview.png`：首页预览截图

包含：首页、小队、产品列表、产品详情、我的、全部证书、登录注册、头像昵称设置、榜单，以及切换小队、规则、反馈、上传、领取、推荐产品等弹窗交互。
"""
(ROOT / "README.md").write_text(readme, encoding="utf-8")

edge = Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")
if edge.exists():
    subprocess.run([
        str(edge), "--headless", "--disable-gpu", "--hide-scrollbars",
        "--window-size=430,1500",
        f"--screenshot={(ROOT / 'suite-preview.png').resolve()}",
        "file:///" + str((ROOT / "index.html").resolve()).replace("\\", "/")
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)

zip_path = ROOT.parent / "kanzhong-standard-mobile-suite.zip"
if zip_path.exists():
    zip_path.unlink()
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
    for f in ROOT.rglob("*"):
        if f.is_file():
            z.write(f, f.relative_to(ROOT))

print("folder:", ROOT.resolve())
print("html:", (ROOT / "index.html").resolve())
print("zip:", zip_path.resolve(), zip_path.stat().st_size)
