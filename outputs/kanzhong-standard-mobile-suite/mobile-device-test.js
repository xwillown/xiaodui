const fs = require("fs");
const path = require("path");
const { chromium } = require("C:/Users/Administrator/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright");

const root = __dirname;
const outDir = path.join(root, "..", "qa-screenshots", "mobile-fit", "current");
fs.mkdirSync(outDir, { recursive: true });

const devices = [
  ["iphone-se", 375, 667],
  ["iphone-15", 390, 844],
  ["xiaomi-14", 393, 873],
  ["huawei-mate", 412, 915],
  ["vivo-x", 430, 932],
  ["wide-800", 800, 1180]
];

const pages = [
  "index.html",
  "team.html",
  "product.html",
  "switch-team.html",
  "souvenir-claim.html",
  "team-settings.html",
  "message-list.html",
  "message-detail.html",
  "products-list.html",
  "product-library.html",
  "captain-dashboard.html"
];

function fileUrl(name) {
  return "file:///" + path.join(root, name).replace(/\\/g, "/");
}

(async () => {
  const browser = await chromium.launch({ channel: "msedge", headless: true });
  const results = [];
  for (const [device, width, height] of devices) {
    const context = await browser.newContext({
      viewport: { width, height },
      deviceScaleFactor: 2,
      isMobile: true,
      hasTouch: true
    });
    const page = await context.newPage();
    for (const name of pages) {
      await page.goto(fileUrl(name));
      await page.waitForLoadState("load");
      await page.waitForTimeout(700);
      const metrics = await page.evaluate(() => {
        const doc = document.documentElement;
        const body = document.body;
        const overflowX = Math.max(doc.scrollWidth, body.scrollWidth) - window.innerWidth;
        const nav = document.querySelector(".bottom-nav,.tabbar,nav[class*='bottom']");
        const productNav = Array.from(document.querySelectorAll(".bottom-nav a,.bottom-nav button,.tabbar a,.tabbar button,.nav-item,.tab-item,.bottom-item"))
          .find((el) => (el.innerText || el.textContent || "").includes("产品"));
        const productHref = productNav ? (productNav.getAttribute("href") || productNav.dataset.kzLinked || "") : "";
        const visibleTextNodes = Array.from(document.querySelectorAll("h1,h2,h3,button,a,.row-label,.row-value,.team-name,.product-title,.participants,.rule-btn,.sort"))
          .filter((el) => {
            const rect = el.getBoundingClientRect();
            return rect.width > 0 && rect.height > 0 && rect.top < window.innerHeight + 100;
          })
          .map((el) => {
            const text = (el.innerText || el.textContent || "").replace(/\s+/g, " ").trim();
            const rect = el.getBoundingClientRect();
            return {
              text,
              tag: el.tagName,
              cls: el.className,
              overflow: Math.max(0, el.scrollWidth - Math.ceil(rect.width)),
              height: Math.round(rect.height),
              lineHeight: parseFloat(getComputedStyle(el).lineHeight) || 0
            };
          })
          .filter((item) => item.text && item.text.length <= 30 && (item.overflow > 2 || item.height > item.lineHeight * 1.8))
          .slice(0, 20);
        return {
          overflowX,
          nav: Boolean(nav),
          productHref,
          suspects: visibleTextNodes
        };
      });
      const shotName = `${device}-${name.replace(".html", "")}.png`;
      if (["team.html", "switch-team.html", "souvenir-claim.html", "team-settings.html", "message-detail.html", "index.html"].includes(name)) {
        await page.screenshot({ path: path.join(outDir, shotName), fullPage: false });
      }
      results.push({ device, width, height, page: name, ...metrics });
    }
    await context.close();
  }
  await browser.close();
  fs.writeFileSync(path.join(outDir, "device-matrix.json"), JSON.stringify(results, null, 2), "utf8");
  const bad = results.filter((r) => r.overflowX > 2 || r.suspects.length);
  console.log(JSON.stringify({
    checked: results.length,
    overflowPages: results.filter((r) => r.overflowX > 2).length,
    suspectPages: bad.length,
    screenshots: outDir,
    examples: bad.slice(0, 12)
  }, null, 2));
})();
