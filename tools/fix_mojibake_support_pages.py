from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "outputs" / "kanzhong-standard-mobile-suite"

LINKS = """
<script>
document.addEventListener('click', function(event){
  const el = event.target.closest('[data-action]');
  if(!el) return;
  const map = {
    back: 'index.html',
    list: 'message-list.html',
    detail: 'message-detail.html',
    team: 'team.html',
    product: 'product.html',
    certificate: 'certificate.html',
    rules: 'rules.html'
  };
  const href = map[el.dataset.action];
  if(href){ event.preventDefault(); location.href = href; }
});
</script>
"""

def write(name: str, html: str) -> None:
    (ROOT / name).write_text(html.strip() + "\n", encoding="utf-8")

message_list = r"""
<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
  <title>消息通知 - 看中小队</title>
  <style>
    *{box-sizing:border-box}body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif;color:#2b1712;background:#f7efe9}.phone{width:100%;max-width:640px;margin:0 auto;min-height:100vh;padding:22px 24px 34px;background:linear-gradient(135deg,#fffaf6 0%,#fff 52%,#fff1e8 100%)}button,a{font:inherit;color:inherit;text-decoration:none}button{border:0;background:none;padding:0}.topbar{display:grid;grid-template-columns:44px 1fr 86px;align-items:center;gap:12px;margin-bottom:20px}.back{width:44px;height:44px;display:grid;place-items:center}.back:before{content:"";width:17px;height:17px;border-left:4px solid #2b1712;border-bottom:4px solid #2b1712;transform:rotate(45deg)}h1{margin:0;text-align:center;font-size:30px;font-weight:950}.clear{height:38px;border:1px solid #ecd9cf;border-radius:999px;background:rgba(255,255,255,.68);color:#8a5d42;font-size:15px;white-space:nowrap}.hero{position:relative;overflow:hidden;border:1px solid #f0d7c7;border-radius:16px;background:linear-gradient(100deg,#fff5ea,#fff 55%,#ffe9df);padding:20px 22px;margin-bottom:18px;box-shadow:0 10px 28px rgba(121,72,41,.07)}.hero:after{content:"";position:absolute;right:-28px;top:-30px;width:160px;height:160px;border-radius:50%;background:radial-gradient(circle,#ffd6c4 0%,rgba(255,214,196,0) 68%)}.hero-title{display:flex;align-items:center;gap:12px;font-size:22px;font-weight:900}.bell{width:46px;height:46px;border-radius:50%;display:grid;place-items:center;background:#fff;box-shadow:inset 0 0 0 1px #f0d9cf}.bell img{width:26px;height:26px}.hero p{margin:10px 0 0;color:#7b6258;font-size:16px;line-height:1.6}.tabs{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin:18px 0}.tab{height:42px;border-radius:999px;background:#f7f2ef;color:#695b55;display:grid;place-items:center;font-weight:800}.tab.on{background:linear-gradient(135deg,#ff665f,#f43233);color:#fff;box-shadow:0 10px 20px rgba(244,50,51,.18)}.section-title{display:flex;justify-content:space-between;align-items:end;margin:18px 2px 10px}.section-title h2{margin:0;font-size:23px;font-weight:950}.section-title span{color:#9a8880;font-size:14px}.list{display:grid;gap:12px}.msg{position:relative;display:grid;grid-template-columns:52px 1fr auto;gap:12px;align-items:start;padding:16px;border:1px solid #f0ddd2;border-radius:16px;background:rgba(255,255,255,.88);box-shadow:0 10px 24px rgba(91,49,30,.05)}.msg.unread:before{content:"";position:absolute;left:10px;top:14px;width:8px;height:8px;border-radius:50%;background:#ff4f4f}.icon{width:52px;height:52px;border-radius:16px;display:grid;place-items:center;background:linear-gradient(135deg,#ff6b62,#f03233)}.icon img{width:28px;height:28px}.icon.gold{background:linear-gradient(135deg,#ffb33d,#f08b16)}.icon.green{background:linear-gradient(135deg,#8ccf5a,#51ad42)}.icon.purple{background:linear-gradient(135deg,#9b83ff,#6d55dc)}.msg h3{margin:0 0 5px;font-size:18px;font-weight:950}.msg p{margin:0;color:#725f58;font-size:14px;line-height:1.55}.time{color:#a99890;font-size:13px;white-space:nowrap}.tag{display:inline-flex;margin-top:8px;padding:4px 9px;border-radius:999px;background:#fff2e8;color:#b06731;font-size:13px;font-weight:800}.empty-hint{margin-top:18px;padding:13px 14px;border-radius:14px;background:#fff5e8;color:#9a6a3b;font-size:14px;display:flex;gap:8px;align-items:center}.bottom-space{height:18px}@media(max-width:430px){.phone{padding:18px 16px 30px}.topbar{grid-template-columns:40px 1fr 78px}.clear{font-size:14px}.msg{grid-template-columns:48px 1fr;gap:10px}.msg .time{grid-column:2;justify-self:start}.icon{width:48px;height:48px}.tabs{gap:8px}.tab{font-size:14px}}
  </style>
  <link rel="stylesheet" href="mobile-adapt.css">
</head>
<body>
  <main class="phone">
    <header class="topbar">
      <button class="back" data-action="back" aria-label="返回"></button>
      <h1>消息通知</h1>
      <button class="clear" type="button">全部已读</button>
    </header>
    <section class="hero">
      <div class="hero-title"><span class="bell"><img src="home-assets/icons/bell.svg" alt=""></span><span>你有 3 条新消息</span></div>
      <p>队长确认、证书进度、开播提醒都会在这里通知你。</p>
    </section>
    <nav class="tabs" aria-label="消息分类">
      <button class="tab on" data-filter="all">全部</button>
      <button class="tab" data-filter="team">小队</button>
      <button class="tab" data-filter="product">产品</button>
      <button class="tab" data-filter="system">系统</button>
    </nav>
    <div class="section-title"><h2>最近消息</h2><span>按时间排序</span></div>
    <section class="list">
      <article class="msg unread" data-action="detail" data-type="team"><div class="icon gold"><img src="message-assets/check.svg" alt=""></div><div><h3>队长已确认你的真实反馈</h3><p>小凤小队队长已通过你的洗发水反馈，贡献值已增加。</p><span class="tag">+20 贡献值</span></div><time class="time">刚刚</time></article>
      <article class="msg unread" data-action="detail" data-type="product"><div class="icon"><img src="message-assets/live.svg" alt=""></div><div><h3>直播开播提醒已设置</h3><p>氨基酸柔顺洗发水套装将在 6月28日 20:00 开播。</p><span class="tag">直播预告</span></div><time class="time">10:20</time></article>
      <article class="msg unread" data-action="detail" data-type="team"><div class="icon green"><img src="message-assets/gift.svg" alt=""></div><div><h3>小队纪念品申请进度更新</h3><p>小凤暖心纪念杯正在等待队长确认，请留意后续通知。</p><span class="tag">审核中</span></div><time class="time">昨天</time></article>
      <article class="msg" data-action="detail" data-type="system"><div class="icon purple"><img src="message-assets/cert.svg" alt=""></div><div><h3>你获得了真实体验官证书</h3><p>证书已加入“我的荣誉证书”，可以保存或分享给朋友。</p><span class="tag">已获得</span></div><time class="time">05.26</time></article>
      <article class="msg" data-action="detail" data-type="product"><div class="icon gold"><img src="message-assets/price.svg" alt=""></div><div><h3>价格投票结果已更新</h3><p>多数队员可接受 79 元内，队长会参考大家的反馈。</p><span class="tag">价格反馈</span></div><time class="time">05.25</time></article>
    </section>
    <div class="empty-hint">重要通知会保留在这里，方便你随时查看。</div>
  </main>
  <script>
    document.querySelectorAll('.tab').forEach(tab => tab.addEventListener('click', () => {
      document.querySelectorAll('.tab').forEach(item => item.classList.remove('on'));
      tab.classList.add('on');
      const type = tab.dataset.filter;
      document.querySelectorAll('.msg').forEach(msg => msg.style.display = type === 'all' || msg.dataset.type === type ? 'grid' : 'none');
    }));
    document.querySelector('.clear').addEventListener('click', () => document.querySelectorAll('.msg.unread').forEach(msg => msg.classList.remove('unread')));
  </script>
""" + LINKS + """
</body>
</html>
"""

message_detail = r"""
<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
  <title>消息详情 - 看中小队</title>
  <style>
    *{box-sizing:border-box}body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif;color:#2b1712;background:#f7efe9}.phone{width:100%;max-width:640px;margin:0 auto;min-height:100vh;padding:22px 24px 34px;background:linear-gradient(135deg,#fffaf6 0%,#fff 52%,#fff1e8 100%)}button,a{font:inherit;color:inherit;text-decoration:none}button{border:0;background:none;padding:0}.topbar{display:grid;grid-template-columns:44px 1fr 44px;align-items:center;gap:12px;margin-bottom:18px}.back{width:44px;height:44px;display:grid;place-items:center}.back:before{content:"";width:17px;height:17px;border-left:4px solid #2b1712;border-bottom:4px solid #2b1712;transform:rotate(45deg)}h1{margin:0;text-align:center;font-size:30px;font-weight:950}.card{border:1px solid #f0ddd2;border-radius:18px;background:rgba(255,255,255,.9);box-shadow:0 12px 30px rgba(91,49,30,.06);overflow:hidden}.hero{position:relative;min-height:190px;padding:26px 28px;display:grid;grid-template-columns:104px minmax(0,1fr);gap:20px;align-items:center;text-align:left;background:radial-gradient(circle at 88% 10%,rgba(255,196,138,.34) 0 18%,transparent 38%),linear-gradient(135deg,#fff8f1 0%,#fff 48%,#fff0e6 100%);overflow:hidden}.hero::before{content:"";position:absolute;right:-34px;top:-28px;width:168px;height:168px;border-radius:50%;background:linear-gradient(145deg,rgba(255,96,90,.11),rgba(245,170,68,.16))}.score{position:absolute;right:22px;bottom:20px;height:34px;padding:0 14px;display:flex;align-items:center;border-radius:999px;background:#fff4eb;border:1px solid #f3cdb8;color:#f0443f;font-size:16px;font-weight:900}.badge{position:relative;z-index:1;width:88px;height:88px;border-radius:50%;display:grid;place-items:center;background:linear-gradient(145deg,#ffe27b,#f3a72d 52%,#d86b1d);border:5px solid #fff7ed;box-shadow:0 14px 30px rgba(216,106,28,.25),inset 0 0 0 2px rgba(255,255,255,.34)}.badge img{width:54px;height:54px;filter:drop-shadow(0 3px 4px rgba(112,55,9,.32))}.badge::before,.badge::after{content:"";position:absolute;width:28px;height:42px;bottom:-22px;background:linear-gradient(180deg,#ff6b5f,#de2f30);clip-path:polygon(0 0,100% 0,100% 100%,50% 76%,0 100%);z-index:-1}.badge::before{left:18px;transform:rotate(9deg)}.badge::after{right:18px;transform:rotate(-9deg)}.hero h2{position:relative;z-index:1;margin:0 0 10px;font-size:29px;line-height:1.22;color:#421811}.hero h2:before{content:"已确认";display:inline-flex;height:25px;padding:0 10px;margin:0 0 9px;align-items:center;border-radius:999px;background:#e9f8ee;color:#2c9a48;font-size:14px;font-weight:800;vertical-align:middle}.hero p{position:relative;z-index:1;margin:0;color:#7b6257;font-size:16px;line-height:1.7;padding-right:84px}.content{padding:22px}.meta{display:flex;justify-content:space-between;gap:16px;color:#9a8880;font-size:14px;border-bottom:1px solid #f1e3dc;padding-bottom:16px}.notice{margin:18px 0;padding:16px;border-radius:14px;background:#fff7eb;color:#87542e;line-height:1.7}.detail-title{font-size:19px;font-weight:950;margin:18px 0 8px}.product{display:grid;grid-template-columns:96px 1fr;gap:14px;align-items:center;margin-top:16px;padding:12px;border:1px solid #f0ddd2;border-radius:14px;background:#fff}.product img{width:96px;height:96px;border-radius:12px;object-fit:cover}.product h3{margin:0 0 8px;font-size:18px}.product p{margin:0;color:#7a6258;line-height:1.5}.actions{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:22px}.btn{height:50px;border-radius:999px;border:1px solid #ff5652;color:#ef3c39;font-weight:900;font-size:17px}.btn.primary{border:0;background:linear-gradient(135deg,#ff665f,#f32f31);color:#fff;box-shadow:0 12px 22px rgba(244,50,51,.18)}.timeline{margin-top:16px;display:grid;gap:10px}.step{display:grid;grid-template-columns:26px 1fr auto;gap:10px;align-items:center;color:#6d5b54}.dot{width:24px;height:24px;border-radius:50%;display:grid;place-items:center;background:#ff4f4f;color:#fff;font-size:14px;font-weight:900}.dot.gray{background:#d8d8d8}.footer-note{margin-top:18px;text-align:center;color:#9a8880;font-size:14px}@media(max-width:430px){.phone{padding:18px 16px 30px}.hero{min-height:178px;grid-template-columns:82px minmax(0,1fr);gap:14px;padding:22px 18px}.badge{width:72px;height:72px}.badge img{width:44px;height:44px}.hero h2{font-size:24px}.hero p{font-size:14px;line-height:1.6;padding-right:0}.score{right:16px;bottom:14px;height:30px;font-size:13px;padding:0 10px}.actions{grid-template-columns:1fr}.content{padding:18px}.product{grid-template-columns:84px 1fr}.product img{width:84px;height:84px}}
  </style>
  <link rel="stylesheet" href="mobile-adapt.css">
</head>
<body>
  <main class="phone">
    <header class="topbar"><button class="back" data-action="back" aria-label="返回"></button><h1>消息详情</h1><button data-action="list">列表</button></header>
    <section class="card">
      <div class="hero">
        <div class="badge"><img src="message-assets/check.svg" alt=""></div>
        <div><h2>队长已确认你的真实反馈</h2><p>这条反馈已计入小凤小队贡献，也会同步到产品榜。</p></div>
        <span class="score">+20 贡献值</span>
      </div>
      <div class="content">
        <div class="meta"><span>来自：小凤小队</span><span>今天 10:28</span></div>
        <div class="notice">恭喜你，本次真实反馈已通过队长确认，获得 <b>+20 贡献值</b>。继续参与产品反馈，可以解锁更多证书和小队纪念品。</div>
        <div class="detail-title">相关产品</div>
        <div class="product" data-action="product"><img src="product-assets/images/product-main.png" alt=""><div><h3>氨基酸柔顺洗发水套装</h3><p>温和清洁 · 柔顺蓬松不毛躁<br>本产品榜奖金池 ￥1,000</p></div></div>
        <div class="detail-title">进度变化</div>
        <div class="timeline"><div class="step"><span class="dot">✓</span><span>真实反馈审核通过</span><b>+20</b></div><div class="step"><span class="dot">2</span><span>真实体验官证书进度</span><b>2/3</b></div><div class="step"><span class="dot gray">3</span><span>再完成 1 条反馈即可申请证书</span><span></span></div></div>
        <div class="actions"><button class="btn" data-action="certificate">查看证书</button><button class="btn primary" data-action="team">进入小队</button></div>
      </div>
    </section>
    <p class="footer-note">消息会保留在列表中，方便你回看重要进度。</p>
  </main>
""" + LINKS + """
</body>
</html>
"""

rule_detail = r"""
<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
  <title>规则详情 - 看中小队</title>
  <style>
    *{box-sizing:border-box}html,body{margin:0;min-height:100%;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",Arial,sans-serif;color:#32160f;background:#fff8f3}button{font:inherit;border:0;background:transparent;cursor:pointer}.phone{width:100%;max-width:640px;margin:0 auto;min-height:100vh;padding:26px 24px 34px;background:radial-gradient(circle at 92% 4%,rgba(255,206,176,.46),transparent 170px),linear-gradient(180deg,#fffaf6 0%,#fff 54%,#fff7ef 100%);overflow:hidden}.top{display:grid;grid-template-columns:44px 1fr 44px;align-items:center}.back{width:44px;height:44px;display:grid;place-items:center}.back img{width:26px}.top h1{margin:0;text-align:center;font-size:28px;line-height:1.2}.hero{position:relative;margin-top:24px;padding:24px 22px;border:1px solid #efd9ca;border-radius:18px;background:linear-gradient(135deg,#fff 0%,#fff8ef 100%);box-shadow:0 12px 30px rgba(116,55,25,.08);overflow:hidden}.hero::after{content:"";position:absolute;right:-28px;bottom:-36px;width:170px;height:170px;border-radius:50%;background:radial-gradient(circle,rgba(255,179,126,.28),transparent 68%)}.hero-head{position:relative;z-index:1;display:flex;gap:16px;align-items:center}.num{width:48px;height:48px;border-radius:50%;display:grid;place-items:center;color:#fff;background:#ff514c;font-size:24px;font-weight:950;box-shadow:0 8px 16px rgba(255,81,76,.22)}.round{width:70px;height:70px;border-radius:50%;background:#fff5ef;border:1px solid #f3dfd2;display:grid;place-items:center;flex:0 0 auto}.round img{width:42px;height:42px}.hero h2{margin:0;font-size:25px;line-height:1.25}.hero p{position:relative;z-index:1;margin:18px 0 0;color:#635955;font-size:18px;line-height:1.75}.card{margin-top:18px;padding:22px;border-radius:18px;background:rgba(255,255,255,.96);border:1px solid #eee0d7;box-shadow:0 10px 24px rgba(116,55,25,.055)}.card h3{display:flex;align-items:center;gap:10px;margin:0 0 16px;font-size:22px}.card h3 img{width:30px;height:30px}.steps{display:grid;gap:12px}.step{display:grid;grid-template-columns:30px minmax(0,1fr);gap:12px;align-items:flex-start;padding:14px;border-radius:14px;background:#fff8f2;border:1px solid #f1dfd3}.step b{display:block;margin-bottom:4px;font-size:18px}.step span{color:#6d625d;font-size:16px;line-height:1.55}.dot{width:28px;height:28px;border-radius:50%;display:grid;place-items:center;background:#ffefe6;color:#ef4f52;font-weight:900}.tip{display:flex;gap:12px;align-items:flex-start;margin-top:18px;padding:16px;border-radius:14px;background:#fff3df;color:#9a5a24;font-size:16px;line-height:1.6}.tip img{width:24px;flex:0 0 auto}.actions{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:24px}.btn{height:52px;border-radius:999px;font-size:18px;font-weight:900}.primary{color:#fff;background:linear-gradient(90deg,#ff514a,#f52b2c);box-shadow:0 10px 22px rgba(242,48,45,.18)}.outline{color:#ef3f3b;background:#fff;border:1.4px solid #ff6b65}@media(max-width:420px){.phone{padding-left:20px;padding-right:20px}.top h1{font-size:25px}.hero{padding:20px 18px}.hero-head{gap:12px}.round{width:60px;height:60px}.round img{width:36px;height:36px}.hero h2{font-size:22px}.hero p{font-size:16px}.card{padding:18px}.actions{grid-template-columns:1fr}.btn{height:50px}}
  </style>
  <link rel="stylesheet" href="mobile-adapt.css">
</head>
<body>
  <main class="phone">
    <header class="top"><button class="back" data-go="rules.html" aria-label="返回"><img src="rules-assets/icons/back.svg" alt=""></button><h1>规则详情</h1><span></span></header>
    <section class="hero"><div class="hero-head"><span class="num" id="num">1</span><span class="round"><img id="icon" src="rules-assets/icons/team.svg" alt=""></span><h2 id="title">可以加入多个小队</h2></div><p id="summary">你可以同时加入多个小队，贡献和排名按小队分别计算。</p></section>
    <section class="card"><h3><img src="rules-assets/icons/check.svg" alt="">怎么理解</h3><div class="steps" id="steps"></div><div class="tip"><img src="rules-assets/icons/bulb.svg" alt=""><span id="tip">选择熟悉的小队加入，后续参与产品和反馈都会按小队分别记录。</span></div></section>
    <div class="actions"><button class="btn outline" data-go="rules.html">返回规则列表</button><button class="btn primary" id="primary">我知道了</button></div>
  </main>
  <script>
    const rules = {
      1:{icon:'team.svg',title:'可以加入多个小队',summary:'你可以同时加入多个小队，贡献和排名按小队分别计算。',steps:['加入多个小队后，每个小队的产品、贡献值、排名单独统计。','同一产品不能重复参与，但不同小队可以参与不同产品。','切换小队后，看到的是该小队自己的活动产品、榜单和纪念品。'],tip:'适合跟着多个熟悉的带头人参与，不会互相影响。',primary:'去切换小队',go:'switch-team.html'},
      2:{icon:'shield.svg',title:'同一产品只能由一个小队录入',summary:'同一产品只能归属一个小队，不能重复录入和重复参与。',steps:['队长或成员推荐产品后，系统会检查是否已被其他小队录入。','如果已经被别的小队录入，会提示归属小队，并引导参与已有活动或推荐其他产品。','这样能避免同一产品在多个奖金池中重复计算。'],tip:'这个规则能让产品归属更清楚，榜单也更公平。',primary:'去推荐产品',go:'recommend-product.html'},
      3:{icon:'calendar.svg',title:'每队每月最多选择10个活动产品',summary:'队长每月从产品库中选择不超过 10 个产品作为活动产品。',steps:['每月 1 号会重置可选择名额。','队长可以从产品库老产品或新推荐产品中选择。','超过 10 个的产品仍可在产品库保留，但不进入本月奖金池活动。'],tip:'活动产品少一点，大家更容易集中参与和看榜。',primary:'查看活动产品',go:'products-list.html'},
      4:{icon:'chart.svg',title:'每个活动产品都有产品榜',summary:'每个活动产品会按参与和贡献形成自己的产品榜。',steps:['我想买、写真反馈、上传产品实拍等行为都会形成贡献。','产品榜展示该产品下贡献靠前的队员。','产品榜贡献也会汇总到小队总榜。'],tip:'喜欢某个产品时，可以重点参与该产品的反馈和实拍。',primary:'去看产品榜',go:'product-leaderboard.html'},
      5:{icon:'trophy.svg',title:'10个产品榜 + 1个小队总榜 = 本月小队总奖金',summary:'本月总奖金会在 10 个产品榜和 1 个小队总榜中分配。',steps:['每个小队有自己的本月总奖金池。','队长可配置产品榜和总榜的奖金分配。','队员按榜单规则获得对应奖励或荣誉。'],tip:'榜单结构保持简单：产品榜看单品贡献，总榜看小队整体贡献。',primary:'查看总榜',go:'leaderboard.html'},
      6:{icon:'medal.svg',title:'真实反馈可解锁证书和纪念品',summary:'认真参与活动并提交真实反馈，即可解锁荣誉证书和小队纪念品。',steps:['提交真实反馈后可获得贡献值和证书进度。','上传产品实拍或购物截图，可帮助队长确认真实使用。','满足纪念品条件后，可以提交领取申请。'],tip:'真实、清楚、有参考价值的反馈最容易被队长认可。',primary:'去写真反馈',go:'feedback.html'}
    };
    const id = new URLSearchParams(location.search).get('rule') || '1';
    const data = rules[id] || rules[1];
    num.textContent = id; icon.src = 'rules-assets/icons/' + data.icon; title.textContent = data.title; summary.textContent = data.summary; tip.textContent = data.tip;
    steps.innerHTML = data.steps.map((s,i)=>`<div class="step"><span class="dot">${i+1}</span><span><b>${['规则说明','操作方式','结果展示'][i] || '补充说明'}</b>${s}</span></div>`).join('');
    primary.textContent = data.primary; primary.addEventListener('click',()=>location.href=data.go);
    document.querySelectorAll('[data-go]').forEach(el=>el.addEventListener('click',()=>location.href=el.dataset.go));
  </script>
</body>
</html>
"""

write("message-list.html", message_list)
write("message-detail.html", message_detail)
write("rule-detail.html", rule_detail)

rules_path = ROOT / "rules.html"
rules_html = rules_path.read_text(encoding="utf-8")
hook = """
<script id="rule-detail-link-fix">
document.querySelectorAll('.rule-row').forEach((row,index)=>{
  row.addEventListener('click', event => {
    event.preventDefault();
    event.stopImmediatePropagation();
    location.href = `rule-detail.html?rule=${index + 1}`;
  }, true);
});
</script>
"""
if "rule-detail-link-fix" not in rules_html:
    rules_html = rules_html.replace("</body>", hook + "\n</body>")
    rules_path.write_text(rules_html, encoding="utf-8")

print("fixed message-list.html, message-detail.html, rule-detail.html, and rules.html links")
