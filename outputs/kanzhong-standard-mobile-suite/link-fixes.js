(function () {
  const mineUrl = "../kanzhong-redesigned-pages/04-mine-v2/design-source.html";
  const page = (location.pathname.split("/").pop() || "index.html").toLowerCase();

  window.KANZHONG_PAGE_REGISTRY = [
    "index.html",
    "team.html",
    "product.html",
    "login.html",
    "profile-setup.html",
    "identity.html",
    "switch-team.html",
    "leaderboard.html",
    "recommend-product.html",
    "feedback.html",
    "souvenir-claim.html",
    "certificate.html",
    "rules.html",
    "rule-detail.html",
    "message-list.html",
    "message-detail.html",
    "products-list.html",
    "product-leaderboard.html",
    "all-certificates.html",
    "my-teams.html",
    "captain-dashboard.html",
    "submit-success.html",
    "upload-proof.html",
    "souvenir-progress.html",
    "team-settings.html",
    "team-setting-edit.html",
    "product-library.html",
    "select-monthly-products.html",
    "review-recommendations.html",
    "review-feedback.html",
    "certificate-settings.html",
    "souvenir-settings.html",
    "bonus-ranking-settings.html",
    "team-action-modals.html",
    "feedback-upload-modals.html",
    "certificate-souvenir-reminder-modals.html",
    "captain-review-config-modals.html"
  ];

  function go(url) {
    if (url) location.href = url;
  }

  function textOf(el) {
    return (el && (el.innerText || el.textContent) || "").replace(/\s+/g, " ").trim();
  }

  function setClick(el, url) {
    if (!el || !url || el.dataset.kzLinked === url) return;
    el.dataset.kzLinked = url;
    el.style.cursor = "pointer";
    if (el.tagName === "A") {
      el.href = url;
      return;
    }
    el.addEventListener("click", function (event) {
      const target = event.target;
      if (target && target.closest && target.closest("a[href], input, textarea, select")) return;
      event.preventDefault();
      go(url);
    });
  }

  function candidates(root) {
    return Array.from((root || document).querySelectorAll(
      "a,button,[role='button'],.nav,.nav-item,.tab-item,.bottom-item,.bottom-nav a,.bottom-nav button,.tabbar a,.tabbar button,.action-card,.quick-card,.task-row,.team-card,.recommend-card,.product-row,.row,.rule-row,.message-card,.more,.promo,.cert,.claim-card"
    ));
  }

  function wireText(label, url, root) {
    candidates(root).forEach(function (el) {
      if (textOf(el).includes(label)) setClick(el, url);
    });
  }

  function wireAny(labels, url, root) {
    labels.forEach(function (label) {
      wireText(label, url, root);
    });
  }

  function injectStyle(id, css) {
    if (document.getElementById(id)) return;
    const style = document.createElement("style");
    style.id = id;
    style.textContent = css;
    document.head.appendChild(style);
  }

  function injectResponsiveStyle() {
    injectStyle("kz-common-responsive-style", `
      :root { --kz-red:#ef4f52; --kz-text:#2b1712; --kz-muted:#7d7470; }
      * { box-sizing: border-box; }
      html, body { max-width: 100%; overflow-x: hidden; }
      body { padding-bottom: 72px; }
      img { max-width: 100%; }
      body > .phone, body > main.phone, body > .page > .phone {
        width: min(100vw, 640px) !important;
        max-width: 640px !important;
        margin-left: auto !important;
        margin-right: auto !important;
      }
      .bottom, .bottom-nav, .tabbar, nav.bottom-nav, footer.bottom-nav {
        position: fixed !important;
        left: 50% !important;
        right: auto !important;
        bottom: 0 !important;
        transform: translateX(-50%) !important;
        width: 100% !important;
        max-width: 640px !important;
        height: 72px !important;
        z-index: 80 !important;
        display: grid !important;
        grid-template-columns: repeat(4, 1fr) !important;
        align-items: center !important;
        background: rgba(255,255,255,.95) !important;
        border-top: 1px solid #eadbd2 !important;
        backdrop-filter: none !important;
        box-shadow: none !important;
      }
      .bottom a, .bottom button, .bottom-nav a, .bottom-nav button, .tabbar a, .tabbar button,
      .nav, .nav-item, .tab-item, .bottom-item {
        min-width: 0 !important;
        height: 72px !important;
        display: grid !important;
        place-items: center !important;
        align-content: center !important;
        align-items: center !important;
        justify-content: center !important;
        gap: 4px !important;
        color: #544842 !important;
        font-size: 12px !important;
        font-weight: 600 !important;
        text-decoration: none !important;
        background: transparent !important;
        border: 0 !important;
        white-space: nowrap !important;
        line-height: 1.15 !important;
      }
      .bottom img, .bottom-nav img, .tabbar img, .nav img, .nav-item img, .tab-item img, .bottom-item img,
      .bottom svg, .bottom-nav svg, .tabbar svg, .nav svg {
        width: 25px !important;
        height: 25px !important;
        object-fit: contain !important;
        flex: 0 0 25px !important;
        color: currentColor !important;
      }
      .bottom .active, .bottom [aria-current="page"],
      .bottom-nav .active, .bottom-nav [aria-current="page"],
      .tabbar .active, .tabbar [aria-current="page"],
      .nav.active, .nav-item.active, .tab-item.active, .bottom-item.active {
        color: var(--kz-red) !important;
        font-weight: 700 !important;
      }
      .bottom-nav .active img, .tabbar .active img, .nav-item.active img,
      .tab-item.active img, .bottom-item.active img {
        filter: invert(45%) sepia(93%) saturate(2420%) hue-rotate(333deg) brightness(102%) contrast(94%) !important;
      }
      button, a, .tag, .pill, .status, .badge, .limit, .sort, .rule-btn,
      .row-label, .row-value, .team-name, .product-title, .participants {
        max-width: 100%;
      }
      .notify {
        overflow: visible !important;
        isolation: isolate !important;
      }
      .notify > img {
        position: relative !important;
        z-index: 1 !important;
      }
      .notify > .badge {
        position: absolute !important;
        right: -5px !important;
        top: -8px !important;
        min-width: 24px !important;
        width: 24px !important;
        height: 24px !important;
        display: grid !important;
        place-items: center !important;
        border-radius: 50% !important;
        border: 2px solid #fff9f4 !important;
        background: #ff5e62 !important;
        color: #fff !important;
        font-size: 13px !important;
        font-weight: 900 !important;
        line-height: 1 !important;
        z-index: 3 !important;
        box-shadow: 0 2px 5px rgba(239, 79, 82, .2) !important;
        pointer-events: none !important;
      }
      @media (min-width: 700px) {
        body > .phone, body > main.phone, body > .page > .phone { width: min(86vw, 640px) !important; }
      }
      @media (max-width: 430px) {
        body > .phone, body > main.phone, body > .page > .phone { padding-left: 16px !important; padding-right: 16px !important; }
      }
    `);
  }

  function injectPageSpecificStyle() {
    const byPage = {
      "team.html": `
        @media (max-width: 640px) {
          .topbar{gap:8px!important}
          .icon-btn{width:34px!important;height:34px!important;flex:0 0 34px!important}
          .icon-btn img{width:28px!important;height:28px!important}
          .notify img{width:22px!important;height:22px!important}
          .badge{right:-5px!important;top:-8px!important;min-width:22px!important;height:22px!important;font-size:14px!important}
          .team-select{height:44px!important;max-width:148px!important;padding:0 14px!important;font-size:20px!important;gap:9px!important}
          .team-select::after{width:9px!important;height:9px!important}
          .switch-label{font-size:15px!important;gap:4px!important;min-width:74px!important;margin-right:0!important}
          .switch-label img{width:24px!important;height:24px!important;flex:0 0 24px!important}
          .switch-label{font-size:0!important;min-width:54px!important}
          .switch-label::after{content:"切换";font-size:15px!important;white-space:nowrap!important}
          .joined-panel{min-height:154px!important;padding:16px!important}
          .joined-head{font-size:16px!important}
          .mini-list{gap:18px!important;margin-top:18px!important;padding-right:130px!important}
          .mini img{width:52px!important;height:52px!important;aspect-ratio:1/1!important;border-radius:50%!important;object-fit:cover!important;flex:0 0 52px!important}
          .switch-btn{right:18px!important;bottom:48px!important;width:108px!important;height:44px!important;font-size:18px!important}
          .team-hero{padding:20px 18px 18px!important}
          .hero-main{grid-template-columns:100px minmax(0,1fr)!important;gap:14px!important;align-items:start!important}
          .leader{width:100px!important;height:100px!important}
          .hero-title h1{font-size:26px!important;white-space:nowrap!important;line-height:1.1!important;margin-top:10px!important}
          .captain{font-size:14px!important;margin-left:8px!important;padding:3px 7px!important;vertical-align:middle!important;white-space:nowrap!important}
          .hero-title p{font-size:13px!important;white-space:nowrap!important;margin-top:12px!important;line-height:1.3!important}
          .settings{grid-column:1/3!important;justify-self:end!important;margin-top:-2px!important;height:36px!important;padding:0 12px!important;font-size:15px!important}
          .settings img{width:18px!important;height:18px!important}
          .heart-line{position:absolute!important;right:92px!important;top:158px!important;margin:0!important;font-size:24px!important}
          .stats{grid-template-columns:repeat(4,minmax(0,1fr))!important}
          .stat{min-height:94px!important}
          .stat label{font-size:13px!important;white-space:nowrap!important}
          .stat b{font-size:23px!important}
          .stat:first-child b{font-size:22px!important}
          .hero-foot{font-size:15px!important;align-items:center!important;gap:8px!important}
          .hero-foot span,.hero-foot button{white-space:nowrap!important}
          .actions{grid-template-columns:repeat(3,minmax(0,1fr))!important;gap:8px!important}
          .action-card{height:auto!important;min-height:76px!important;grid-template-columns:38px minmax(0,1fr)!important;padding:9px 8px!important;gap:7px!important;overflow:hidden!important}
          .action-card img{width:38px!important;height:38px!important;object-fit:contain!important}
          .action-card h3{font-size:16px!important;white-space:nowrap!important;line-height:1.08!important;margin:0 0 3px!important}
          .action-card p{font-size:11px!important;line-height:1.18!important;display:-webkit-box!important;-webkit-line-clamp:2!important;-webkit-box-orient:vertical!important;overflow:hidden!important}
          .promo-copy{width:60%!important;padding:18px!important}
          .promo h2{font-size:24px!important;white-space:nowrap!important}
          .promo p{font-size:14px!important;white-space:nowrap!important}
          .product-row{grid-template-columns:104px minmax(0,1fr) 88px!important;gap:10px!important;align-items:center!important}
          .product-img{width:104px!important;height:82px!important}
          .product-actions{grid-column:3!important;grid-template-columns:1fr!important;gap:8px!important}
          .product-actions button{width:78px!important;height:36px!important;font-size:15px!important}
          .tag{grid-column:1!important;justify-self:end!important;font-size:12px!important;padding:5px 8px!important;white-space:nowrap!important}
          .product-title{font-size:18px!important;white-space:nowrap!important;overflow:hidden!important;text-overflow:ellipsis!important;margin-bottom:8px!important}
          .participants{font-size:13px!important;white-space:nowrap!important}
          .section-title button{background:transparent!important}
          .cert{grid-template-columns:56px minmax(0,1fr) 68px 76px!important;padding:12px!important;gap:8px!important}
          .cert img{width:50px!important;height:50px!important}
          .cert h3{font-size:15px!important;white-space:nowrap!important}
          .cert p{font-size:12px!important;line-height:1.25!important}
          .progress b{font-size:22px!important}
          .bar{width:64px!important}
          .finish{grid-column:4!important;width:72px!important;height:38px!important;font-size:14px!important}
        }
      `,
      "switch-team.html": `
        @media (max-width: 680px) {
          .tip{font-size:clamp(12px,3.3vw,15px)!important;white-space:nowrap!important;gap:8px!important}
          .tip img{width:24px!important;height:24px!important;flex:0 0 24px!important}
          .section-head{align-items:center!important}
          .sort{white-space:nowrap!important;font-size:15px!important;display:inline-flex!important;align-items:center!important;gap:2px!important}
          .team-card{padding:14px 12px 16px!important;min-height:178px!important}
          .tag-ribbon{right:12px!important;top:12px!important;border-radius:999px!important;padding:5px 10px!important;font-size:13px!important;max-width:86px!important;transform:none!important}
          .card-main{grid-template-columns:72px minmax(0,1fr)!important;gap:10px!important;align-items:center!important}
          .team-name{display:flex!important;align-items:center!important;flex-wrap:nowrap!important;font-size:18px!important;white-space:nowrap!important;gap:6px!important;line-height:1.2!important;max-width:none!important;overflow:visible!important}
          .leader{height:22px!important;font-size:12px!important;padding:0 6px!important;white-space:nowrap!important;flex:0 0 auto!important}
          .leader img{width:14px!important;height:14px!important}
          .switch-btn{position:absolute!important;right:14px!important;top:70px!important;grid-column:auto!important;margin-top:0!important;width:96px!important;height:42px!important;font-size:16px!important}
          .stats{grid-template-columns:repeat(4,minmax(0,1fr))!important;gap:0!important}
          .stat label{font-size:11px!important;white-space:nowrap!important;gap:2px!important}
          .stat img{width:16px!important;height:16px!important}
          .stat b{font-size:20px!important}
          .recommend-card{grid-template-columns:72px minmax(0,1fr) 96px!important;padding:14px!important;gap:10px!important;align-items:center!important}
          .recommend-card .avatar{width:68px!important;height:68px!important}
          .rec-title h3{font-size:17px!important;white-space:nowrap!important;display:flex!important;align-items:center!important;gap:4px!important;overflow:hidden!important}
          .rec-title p{font-size:13px!important}
          .desc{font-size:11px!important;white-space:nowrap!important;max-width:100%!important;overflow:hidden!important;text-overflow:ellipsis!important}
          .bonus{font-size:12px!important;white-space:nowrap!important;text-align:right!important}
          .bonus b{font-size:18px!important}
          .join-btn{grid-column:3!important;width:92px!important;height:40px!important;font-size:15px!important}
        }
      `,
      "souvenir-claim.html": `
        @media (max-width: 680px) {
          .topbar{grid-template-columns:42px minmax(0,1fr) 152px!important}
          .rule-btn{font-size:13px!important;white-space:nowrap!important;gap:4px!important;padding:0 8px!important}
          .rule-btn img{width:18px!important;height:18px!important;flex:0 0 18px!important}
          .condition-left{grid-template-columns:56px minmax(0,1fr)!important}
          .checks{grid-column:1/3!important;min-width:0!important}
          .check-row{grid-template-columns:24px minmax(0,1fr) 48px!important;height:48px!important;padding:0 10px!important;font-size:14px!important;white-space:nowrap!important;gap:6px!important}
          .check-row img{width:20px!important;height:20px!important}
          .check-row span{white-space:nowrap!important}
          .quota{display:grid!important;grid-template-columns:48px 1fr!important;align-items:center!important;text-align:left!important;gap:10px!important}
          .quota img{width:42px!important;height:42px!important}
          .quota label{margin:0!important;font-size:14px!important}
          .quota b{font-size:42px!important}
          .quota p{grid-column:2!important;font-size:13px!important;margin:0!important}
        }
      `,
      "team-settings.html": `
        @media (max-width: 560px) {
          .row{grid-template-columns:auto minmax(0,1fr) 22px!important}
          .row-label{font-size:18px!important;white-space:nowrap!important}
          .row-value{font-size:clamp(12px,3.2vw,16px)!important;white-space:nowrap!important;overflow:hidden!important;text-overflow:ellipsis!important;overflow-wrap:normal!important;line-height:1.15!important}
          .switch-row{grid-template-columns:minmax(0,1fr) 72px!important}
        }
      `,
      "message-detail.html": `
        .badge img{filter:brightness(0) invert(1) drop-shadow(0 2px 3px rgba(111,55,8,.3))!important;opacity:1!important;width:46px!important;height:46px!important}
        @media (max-width: 430px) {
          .hero{grid-template-columns:74px minmax(0,1fr)!important}
          .hero h2{font-size:18px!important;line-height:1.22!important;white-space:normal!important;overflow:visible!important;text-overflow:clip!important}
          .hero p{font-size:14px!important;line-height:1.45!important}
          .score{position:static!important;width:max-content!important;margin-top:10px!important}
          .related-product{grid-template-columns:96px minmax(0,1fr)!important;gap:12px!important}
          .related-product img{width:92px!important;height:76px!important}
          .related-product h3{font-size:17px!important;line-height:1.2!important}
          .related-product p{font-size:13px!important;line-height:1.3!important}
        }
      `
    };
    if (byPage[page]) injectStyle("kz-page-specific-style", byPage[page]);
  }

  function markActive(el, active) {
    el.classList.toggle("active", active);
    if (active) el.setAttribute("aria-current", "page");
    else el.removeAttribute("aria-current");
  }

  function ensureBottomNav() {
    const tabPages = ["index.html", "team.html", "product.html"];
    const hasNav = document.querySelector(".bottom-nav,.tabbar,nav[class*='bottom']");
    if (!hasNav && tabPages.includes(page)) {
      const nav = document.createElement("nav");
      nav.className = "bottom-nav";
      nav.innerHTML = `
        <a data-kz-tab="home"><span>⌂</span><em>首页</em></a>
        <a data-kz-tab="team"><span>♟</span><em>小队</em></a>
        <a data-kz-tab="product"><span>▢</span><em>产品</em></a>
        <a data-kz-tab="mine"><span>♙</span><em>我的</em></a>
      `;
      document.body.appendChild(nav);
    }
  }

  function wireBottomNav() {
    ensureBottomNav();
    const items = Array.from(document.querySelectorAll(
      ".bottom-nav a,.bottom-nav button,.tabbar a,.tabbar button,.nav-item,.tab-item,.bottom-item"
    ));
    const tabLabels = { home: "首页", team: "小队", product: "产品", mine: "我的" };
    const tabUrls = { home: "index.html", team: "team.html", product: "product.html", mine: mineUrl };
    items.forEach(function (el) {
      const tab = el.dataset.kzTab;
      if (!tab || !tabLabels[tab]) return;
      const icon = el.querySelector("span");
      const text = el.querySelector("em") || el;
      if (icon && !icon.textContent.trim()) icon.textContent = tab === "home" ? "⌂" : tab === "team" ? "♟" : tab === "product" ? "□" : "♙";
      if (text) text.textContent = tabLabels[tab];
      setClick(el, tabUrls[tab]);
      markActive(el, tab === "home" ? page === "index.html" : tab === "team" ? page === "team.html" : tab === "product" ? (page === "product.html" || page === "products-list.html") : page === "my-teams.html");
    });
    const map = [
      { keys: ["首页"], url: "index.html", active: page === "index.html" },
      { keys: ["小队"], url: "team.html", active: page === "team.html" },
      { keys: ["产品"], url: "product.html", active: page === "product.html" || page === "products-list.html" },
      { keys: ["我的"], url: mineUrl, active: page === "my-teams.html" }
    ];
    items.forEach(function (el) {
      const label = textOf(el);
      map.forEach(function (item) {
        if (item.keys.some(function (key) { return label.includes(key); }) || el.dataset.kzTab === item.keys[0]) {
          setClick(el, item.url);
          markActive(el, item.active);
        }
      });
    });
  }

  function kzBottomIcon(tab) {
    const common = "viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='1.9' stroke-linecap='round' stroke-linejoin='round' aria-hidden='true'";
    const icons = {
      home: `<svg ${common}><path d="M3 10.7 12 3l9 7.7"/><path d="M5.5 9.5V21h13V9.5"/><path d="M9.2 21v-6.8h5.6V21"/></svg>`,
      team: `<svg ${common}><path d="M16 19.5c0-2.1-1.8-3.7-4-3.7s-4 1.6-4 3.7"/><circle cx="12" cy="9.2" r="3.2"/><path d="M5.4 18.5c0-1.6 1.2-2.9 2.9-3.2"/><path d="M18.6 18.5c0-1.6-1.2-2.9-2.9-3.2"/><circle cx="5.8" cy="10.8" r="2.3"/><circle cx="18.2" cy="10.8" r="2.3"/></svg>`,
      product: `<svg ${common}><path d="M6.5 8.4h11l1 12.1h-13l1-12.1Z"/><path d="M9 8.2C9 5.9 10.2 4 12 4s3 1.9 3 4.2"/></svg>`,
      mine: `<svg ${common}><circle cx="12" cy="8.2" r="3.5"/><path d="M5.6 20c.7-3.5 3.1-5.4 6.4-5.4s5.7 1.9 6.4 5.4"/></svg>`
    };
    return icons[tab] || "";
  }

  function kzBottomActive(tab) {
    if (tab === "home") return page === "index.html";
    if (tab === "team") return page === "team.html";
    if (tab === "product") return page === "product.html" || page === "products-list.html" || page === "product-library.html";
    return false;
  }

  ensureBottomNav = function () {
    const tabPages = ["index.html", "team.html", "product.html", "products-list.html", "product-library.html"];
    const nav = document.querySelector(".bottom,.bottom-nav,.tabbar,nav[class*='bottom']") || (tabPages.includes(page) ? document.createElement("nav") : null);
    if (!nav) return null;
    if (!nav.parentNode) document.body.appendChild(nav);
    nav.className = "bottom bottom-nav kz-standard-bottom";
    nav.innerHTML = [
      ["home", "\u9996\u9875", "index.html"],
      ["team", "\u5c0f\u961f", "team.html"],
      ["product", "\u4ea7\u54c1", "product.html"],
      ["mine", "\u6211\u7684", mineUrl]
    ].map(function (item) {
      const active = kzBottomActive(item[0]) ? " active" : "";
      const current = active ? ` aria-current="page"` : "";
      return `<a class="nav${active}" data-kz-tab="${item[0]}" href="${item[2]}"${current}>${kzBottomIcon(item[0])}<span>${item[1]}</span></a>`;
    }).join("");
    return nav;
  };

  wireBottomNav = function () {
    ensureBottomNav();
    const tabUrls = { home: "index.html", team: "team.html", product: "product.html", mine: mineUrl };
    Array.from(document.querySelectorAll(".kz-standard-bottom [data-kz-tab]")).forEach(function (el) {
      const tab = el.dataset.kzTab;
      setClick(el, tabUrls[tab]);
      markActive(el, kzBottomActive(tab));
    });
  };

  function fitOneLineText() {
    const selector = [
      "h1", "h2", "h3", "button", "a",
      ".row-label", ".row-value", ".team-name", ".product-title", ".title", ".subtitle",
      ".tag", ".pill", ".status", ".badge", ".limit", ".sort", ".rule-btn",
      ".section-title button", ".participants", ".captain", ".team-pill", ".team-select"
    ].join(",");
    Array.from(document.querySelectorAll(selector)).forEach(function (el) {
      const text = textOf(el);
      if (!text || text.length > 38 || el.closest("textarea")) return;
      el.style.whiteSpace = "nowrap";
      el.style.minWidth = "0";
      if (!el.dataset.kzBaseSize) {
        el.dataset.kzBaseSize = String(parseFloat(getComputedStyle(el).fontSize) || 16);
      }
      const base = parseFloat(el.dataset.kzBaseSize) || 16;
      el.style.fontSize = base + "px";
      let size = base;
      while (el.scrollWidth > el.clientWidth + 1 && size > 10) {
        size -= 1;
        el.style.fontSize = size + "px";
      }
      if (el.scrollWidth > el.clientWidth + 1) {
        el.style.overflow = "hidden";
        el.style.textOverflow = "ellipsis";
      }
    });
  }

  function wireCommon() {
    wireBottomNav();
    document.querySelectorAll("[data-go]").forEach(function (el) {
      setClick(el, el.dataset.go);
    });
    document.querySelectorAll("[data-tip]").forEach(function (el) {
      el.addEventListener("click", function (event) {
        event.preventDefault();
        showToast(el.dataset.tip || "已完成");
      });
    });
    document.querySelectorAll("[data-open-modal]").forEach(function (el) {
      el.addEventListener("click", function (event) {
        event.preventDefault();
        const target = document.querySelector(el.dataset.openModal);
        if (target) target.classList.add("show", "active");
      });
    });
    document.querySelectorAll("[data-close-modal],.modal .close,.dialog .close").forEach(function (el) {
      el.addEventListener("click", function () {
        const target = el.closest(".modal,.dialog,.overlay");
        if (target) target.classList.remove("show", "active");
      });
    });
    wireText("规则说明", "rules.html");
    wireText("消息", "message-list.html");
    wireText("通知", "message-list.html");
    wireText("个人资料", "profile-setup.html");
    wireText("全部证书", "all-certificates.html");
    wireText("全部小队", "my-teams.html");
    wireText("管理我的小队", "my-teams.html");
    wireText("切换小队", "switch-team.html");
  }

  function pageWires() {
    if (page === "index.html") {
      wireText("规则说明", "rules.html");
      wireText("查看领取条件", "souvenir-claim.html");
      wireText("查看全部带头人", "switch-team.html");
      wireText("去了 解", "rules.html");
      wireText("去了解", "rules.html");
    }

    if (page === "login.html") {
      wireText("登录 / 注册", "profile-setup.html");
      wireText("规则说明", "rules.html");
      wireAny(["用户协议", "隐私说明"], "rules.html");
    }
    if (page === "profile-setup.html") {
      wireText("保存并继续", "identity.html");
      wireText("跳过", "identity.html");
    }
    if (page === "identity.html") {
      wireText("完成设置，进入首页", "index.html");
      wireText("稍后", "index.html");
    }

    if (page === "team.html") {
      wireText("推荐产品", "recommend-product.html");
      wireText("写真反馈", "feedback.html");
      wireText("看总榜", "leaderboard.html");
      wireText("全部产品", "products-list.html");
      wireText("参与", "product.html");
      wireText("看榜", "product-leaderboard.html");
      wireText("去完成", "feedback.html");
      wireText("查看领取条件", "souvenir-claim.html");
      wireText("小队设置", "team-settings.html");
      wireText("切换", "switch-team.html");
    }

    if (page === "product.html") {
      wireText("我想买", "product-leaderboard.html");
      wireText("写真反馈", "feedback.html");
      wireText("上传实拍", "upload-proof.html");
      wireText("查看完整榜单", "product-leaderboard.html");
      wireText("完成可领取证书", "certificate.html");
      wireText("规则说明", "rules.html");
    }

    if (page === "switch-team.html") {
      wireText("切换进入", "team.html");
      wireText("加入小队", "team-modal-join-confirm.html");
    }

    if (page === "captain-dashboard.html") {
      wireText("小队设置", "team-settings.html");
      wireText("选择本月产品", "select-monthly-products.html");
      wireText("审核推荐", "review-recommendations.html");
      wireText("审核反馈", "review-feedback.html");
      wireText("设置证书", "certificate-settings.html");
      wireText("设置纪念品", "souvenir-settings.html");
      wireText("榜单奖金配置", "bonus-ranking-settings.html");
      wireText("查看全部待办", "review-recommendations.html");
      wireText("查看更多数据", "leaderboard.html");
    }

    if (page === "team-settings.html") {
      wireText("小队名称", "team-setting-edit.html?field=name");
      wireText("小队介绍", "team-setting-edit.html?field=intro");
      wireText("队长头像", "team-setting-edit.html?field=avatar");
      wireText("入队欢迎语", "team-setting-edit.html?field=welcome");
      wireText("每月活动产品上限", "select-monthly-products.html");
      wireText("贡献规则", "rules.html");
      wireText("保存设置", "captain-save-config-success-modal.html");
    }

    if (page === "team-setting-edit.html") wireAny(["保存", "保存修改", "完成"], "team-settings.html");

    if (page === "product-library.html") {
      wireText("新增产品", "recommend-product.html");
      wireText("设为活动", "select-monthly-products.html");
      wireText("查看规则说明", "rules.html");
      wireText("查看", "product.html");
    }
    if (page === "products-list.html") {
      wireText("参与", "product.html");
      wireText("看榜", "product-leaderboard.html");
    }
    if (page === "recommend-product.html") wireText("提交给队长确认", "team-modal-product-duplicate.html");
    if (page === "feedback.html") {
      wireAny(["上传照片", "上传截图"], "upload-proof.html");
      wireText("提交真实反馈", "feedback-submit-success.html");
    }
    if (page === "upload-proof.html") wireText("保存上传", "submit-success.html");
    if (page === "souvenir-claim.html") {
      wireText("提交领取申请", "souvenir-apply-success-modal.html");
      wireText("领取进度", "souvenir-progress.html");
      wireText("查看领取规则", "rules.html");
    }
    if (page === "souvenir-progress.html") {
      wireText("联系队长", "message-list.html");
      wireText("返回我的", mineUrl);
      wireText("修改地址", "souvenir-claim.html");
    }
    if (page === "certificate.html") {
      wireText("保存证书图", "all-certificates.html");
      wireText("分享给朋友", "certificate-received-modal.html");
      wireText("全部证书", "all-certificates.html");
      wireText("上传购物截图", "upload-proof.html");
    }
    if (page === "all-certificates.html") wireAny(["保存证书", "分享证书"], "certificate.html");
    if (page === "leaderboard.html") {
      wireText("去提升", "feedback.html");
      wireText("看榜", "product-leaderboard.html");
      wireText("全部产品榜", "products-list.html");
    }
    if (page === "product-leaderboard.html") {
      wireText("去提升", "feedback.html");
      wireText("去看总榜", "leaderboard.html");
    }
    if (page === "select-monthly-products.html") {
      wireText("查看规则", "rules.html");
      wireText("查看数据", "product-leaderboard.html");
      wireText("确认本月产品", "captain-save-config-success-modal.html");
    }
    if (page === "review-recommendations.html") {
      wireText("通过入库", "captain-approve-product-modal.html");
      wireText("拒绝", "captain-reject-reason-modal.html");
      wireText("查看详情", "recommend-product.html");
      wireText("批量通过", "captain-approve-product-modal.html");
    }
    if (page === "review-feedback.html") {
      wireText("通过", "captain-approve-feedback-modal.html");
      wireText("要求补充", "feedback-supplement-request.html");
      wireText("驳回", "captain-reject-reason-modal.html");
      wireText("查看隐私说明", "rules.html");
    }
    if (page === "certificate-settings.html") {
      wireText("编辑条件", "team-setting-edit.html?field=certificate");
      wireText("预览证书", "certificate.html");
      wireText("新增证书模板", "team-setting-edit.html?field=certificate-new");
      wireText("保存设置", "captain-save-config-success-modal.html");
      wireText("证书说明", "rules.html");
    }
    if (page === "souvenir-settings.html") {
      wireText("修改条件", "team-setting-edit.html?field=souvenir");
      wireText("预览效果", "souvenir-claim.html");
      wireText("保存纪念品设置", "captain-save-config-success-modal.html");
    }
    if (page === "bonus-ranking-settings.html") {
      wireText("添加产品榜", "select-monthly-products.html");
      wireText("保存配置", "captain-save-config-success-modal.html");
    }
    if (page === "rules.html") {
      wireAny([
        "可以加入多个小队",
        "同一产品只能由一个小队录入",
        "每队每月最多选择10个活动产品",
        "每个活动产品都有产品榜",
        "10个产品榜",
        "真实反馈可解锁证书和纪念品"
      ], "rule-detail.html");
      wireText("我知道了", "index.html");
    }
    if (page === "message-list.html") {
      wireText("队长已确认", "message-detail.html");
      wireText("纪念品", "souvenir-progress.html");
      wireText("开播", "live-reminder-modal.html");
    }
    if (page === "message-detail.html") {
      wireText("列表", "message-list.html");
      wireText("查看证书", "certificate.html");
      wireText("进入小队", "team.html");
      wireText("相关产品", "product.html");
    }

    if (page.endsWith("-modal.html") || page.includes("-modals.html")) {
      wireText("返回工作台", "captain-dashboard.html");
      wireText("继续编辑", "team-settings.html");
      wireText("进入小队", "team.html");
      wireText("继续看看", "index.html");
      wireText("我知道了", "index.html");
      wireText("查看进度", "souvenir-progress.html");
      wireText("返回我的", mineUrl);
      wireText("查看产品", "product.html");
      wireText("去补充资料", "upload-proof.html");
      wireText("继续参与产品", "products-list.html");
      wireText("查看我的贡献", "leaderboard.html");
    }
  }

  function showToast(message) {
    let toast = document.getElementById("kz-toast");
    if (!toast) {
      toast = document.createElement("div");
      toast.id = "kz-toast";
      toast.style.cssText = "position:fixed;left:50%;bottom:92px;transform:translateX(-50%);z-index:200;background:rgba(43,23,18,.88);color:#fff;padding:10px 16px;border-radius:999px;font-size:14px;opacity:0;transition:.2s;pointer-events:none;";
      document.body.appendChild(toast);
    }
    toast.textContent = message || "已完成";
    toast.style.opacity = "1";
    clearTimeout(window.__kzToastTimer);
    window.__kzToastTimer = setTimeout(function () {
      toast.style.opacity = "0";
    }, 1400);
  }

  function run() {
    injectResponsiveStyle();
    injectPageSpecificStyle();
    wireCommon();
    pageWires();
    fitOneLineText();
    setTimeout(fitOneLineText, 120);
    setTimeout(fitOneLineText, 420);
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", run);
  else run();
  window.addEventListener("resize", function () {
    clearTimeout(window.__kzFitTimer);
    window.__kzFitTimer = setTimeout(fitOneLineText, 80);
  });
})();

(function () {
  const page = (location.pathname.split("/").pop() || "index.html").toLowerCase();
  const tabPages = ["index.html", "team.html", "product.html", "products-list.html", "product-library.html"];
  const mineBase = "../kanzhong-redesigned-pages/04-mine-v2/";
  const tabs = [
    { key: "home", label: "\u9996\u9875", href: "index.html", icon: mineBase + "icons/svg/home.svg", activeIcon: mineBase + "icons/svg/home-active.svg" },
    { key: "team", label: "\u5c0f\u961f", href: "team.html", icon: mineBase + "icons/svg/team.svg", activeIcon: mineBase + "icons/svg/team-active.svg" },
    { key: "product", label: "\u4ea7\u54c1", href: "product.html", icon: mineBase + "icons/svg/bag.svg", activeIcon: mineBase + "icons/svg/bag-active.svg" },
    { key: "mine", label: "\u6211\u7684", href: mineBase + "design-source.html", icon: mineBase + "icons/svg/mine.svg", activeIcon: mineBase + "icons/svg/mine-active.svg" }
  ];

  function activeTab(key) {
    if (key === "home") return page === "index.html";
    if (key === "team") return page === "team.html";
    if (key === "product") return page === "product.html" || page === "products-list.html" || page === "product-library.html";
    return false;
  }

  function injectMineBottomStyle() {
    if (document.getElementById("kz-mine-bottom-nav-style")) return;
    const style = document.createElement("style");
    style.id = "kz-mine-bottom-nav-style";
    style.textContent = `
      .kz-mine-bottom {
        position: fixed !important;
        left: 50% !important;
        right: auto !important;
        bottom: 0 !important;
        transform: translateX(-50%) !important;
        width: 100% !important;
        max-width: 640px !important;
        height: 72px !important;
        padding: 0 !important;
        margin: 0 !important;
        background: rgba(255,255,255,.95) !important;
        border-top: 1px solid #eadbd2 !important;
        display: grid !important;
        grid-template-columns: repeat(4,1fr) !important;
        align-items: stretch !important;
        box-shadow: none !important;
        backdrop-filter: none !important;
        z-index: 100 !important;
      }
      .kz-mine-bottom .nav {
        min-width: 0 !important;
        height: 72px !important;
        display: grid !important;
        place-items: center !important;
        align-content: center !important;
        justify-content: center !important;
        gap: 4px !important;
        padding: 0 !important;
        margin: 0 !important;
        border: 0 !important;
        background: transparent !important;
        box-shadow: none !important;
        color: #544842 !important;
        font-size: 12px !important;
        font-weight: 600 !important;
        line-height: 1.15 !important;
        text-decoration: none !important;
        white-space: nowrap !important;
      }
      .kz-mine-bottom .nav img {
        width: 25px !important;
        height: 25px !important;
        min-width: 25px !important;
        max-width: 25px !important;
        min-height: 25px !important;
        max-height: 25px !important;
        display: block !important;
        object-fit: contain !important;
        flex: 0 0 25px !important;
        filter: none !important;
        transform: none !important;
        transform-origin: center center !important;
      }
      .kz-mine-bottom .nav span {
        display: block !important;
        height: 14px !important;
        line-height: 14px !important;
        font-size: 12px !important;
        font-weight: 600 !important;
        white-space: nowrap !important;
      }
      .kz-mine-bottom .nav.active {
        color: #ef4f52 !important;
        font-weight: 600 !important;
      }
      .kz-mine-bottom .nav.active img {
        filter: none !important;
      }
    `;
    document.head.appendChild(style);
  }

  function syncMineBottomNav() {
    const existing = document.querySelector(".bottom,.bottom-nav,.tabbar,nav[class*='bottom']");
    if (!existing && !tabPages.includes(page)) return;
    const nav = existing || document.createElement("nav");
    if (!nav.parentNode) document.body.appendChild(nav);
    nav.className = "bottom kz-mine-bottom";
    nav.innerHTML = tabs.map(function (tab) {
      const active = activeTab(tab.key);
      const icon = active ? tab.activeIcon : tab.icon;
      const current = active ? ' aria-current="page"' : "";
      const activeClass = active ? " active" : "";
      return '<a class="nav' + activeClass + '" data-kz-tab="' + tab.key + '" href="' + tab.href + '"' + current + '><img src="' + icon + '" alt=""><span>' + tab.label + '</span></a>';
    }).join("");
  }

  function run() {
    injectMineBottomStyle();
    syncMineBottomNav();
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", run);
  else run();
  window.addEventListener("resize", run);
})();
