from pathlib import Path
import re

ROOT = Path("outputs/kanzhong-standard-mobile-suite")
MINE = "../kanzhong-redesigned-pages/04-mine-v2/design-source.html"

NAV_CSS = """
<style id="kz-unified-bottom-nav-css">
.bottom{position:fixed;left:50%;bottom:0;transform:translateX(-50%);width:100%;max-width:640px;height:72px;border-top:1px solid #eadbd2;background:rgba(255,255,255,.95);display:grid;grid-template-columns:repeat(4,1fr);z-index:100}
.bottom .nav{display:grid;place-items:center;align-content:center;gap:4px;color:#544842;text-decoration:none;font-size:12px;background:transparent;border:0;-webkit-tap-highlight-color:transparent}
.bottom .nav img{width:25px;height:25px;display:block;object-fit:contain}
.bottom .nav.active{color:#ef4f52;font-weight:900}
</style>
"""

def nav_html(active: str) -> str:
    active_icons = {
        "home": "home-assets/icons/home-active.svg",
        "team": "home-assets/icons/team-active.svg",
        "product": "home-assets/icons/bag-active.svg",
        "mine": "home-assets/icons/mine-active.svg",
    }
    items = [
        ("home", "index.html", "home-assets/icons/home.svg", "首页"),
        ("team", "team.html", "home-assets/icons/team.svg", "小队"),
        ("product", "product.html", "home-assets/icons/bag.svg", "产品"),
        ("mine", MINE, "home-assets/icons/mine.svg", "我的"),
    ]
    links = []
    for key, href, icon, label in items:
        cls = "nav active" if key == active else "nav"
        icon_src = active_icons[key] if key == active else icon
        links.append(f'<a class="{cls}" href="{href}"><img src="{icon_src}" alt=""><span>{label}</span></a>')
    return '<nav class="bottom">\n    ' + "\n    ".join(links) + "\n  </nav>"

ACTION_MAP = {
    "login.html": {"submit": "profile-setup.html", "rules": "rules.html"},
    "profile-setup.html": {"save": "identity.html", "skip": "identity.html", "back": "login.html"},
    "identity.html": {"finish": "index.html", "later": "index.html", "back": "profile-setup.html", "upload": "upload-proof.html"},
    "index.html": {"rules": "rules.html", "notify": "message-list.html"},
    "team.html": {
        "switch": "switch-team.html", "settings": "team-settings.html", "notify": "message-list.html", "recommend": "recommend-product.html",
        "feedback": "feedback.html", "rank": "leaderboard.html", "bonus": "leaderboard.html",
        "claim": "souvenir-claim.html", "all-products": "products-list.html", "products": "products-list.html",
        "finish": "certificate.html", "manage": "my-teams.html", "members": "my-teams.html", "rules": "rules.html",
    },
    "product.html": {
        "back": "team.html", "feedback": "feedback.html", "upload": "upload-proof.html", "photo": "upload-proof.html",
        "cert": "certificate.html", "full-rank": "product-leaderboard.html", "rules": "rules.html",
    },
    "products-list.html": {"back": "team.html", "switch": "switch-team.html", "join": "product.html", "rank": "product-leaderboard.html"},
    "product-leaderboard.html": {"back": "products-list.html", "switch": "switch-team.html", "improve": "feedback.html", "team-rank": "leaderboard.html"},
    "leaderboard.html": {"back": "team.html", "team": "switch-team.html", "view": "product-leaderboard.html", "boost": "feedback.html", "all": "products-list.html"},
    "recommend-product.html": {"submit": "submit-success.html", "team": "switch-team.html"},
    "feedback.html": {"rules": "rules.html", "guide": "rules.html", "photo": "upload-proof.html", "receipt": "upload-proof.html", "certificate": "certificate.html", "submit": "feedback-submit-success.html"},
    "upload-proof.html": {"back": "feedback.html", "help": "rules.html", "save": "submit-success.html", "upload-product": "upload-proof-sheet.html", "upload-receipt": "upload-proof-sheet.html"},
    "certificate.html": {"save": "certificate-received-modal.html", "share": "certificate-received-modal.html", "all": "all-certificates.html"},
    "all-certificates.html": {"back": MINE, "save": "certificate-received-modal.html", "share": "certificate-received-modal.html"},
    "souvenir-claim.html": {"rules": "rules.html", "submit": "souvenir-apply-modal.html"},
    "souvenir-progress.html": {"contact": "team.html"},
    "switch-team.html": {"join": "team-modal-join-confirm.html", "switch": "team.html", "rules": "rules.html"},
    "my-teams.html": {"back": MINE, "enter": "team.html", "exit": "team-modal-exit-confirm.html", "join": "team-modal-join-confirm.html", "leaders": "index.html", "rules": "rules.html"},
    "captain-dashboard.html": {
        "back": "team.html", "switch": "switch-team.html", "settings": "team-settings.html",
        "todo": "review-recommendations.html", "all-todo": "review-recommendations.html", "more-data": "leaderboard.html",
    },
    "review-recommendations.html": {"pass": "captain-approve-product-modal.html", "reject": "captain-reject-reason-modal.html", "bulk": "captain-approve-product-modal.html", "detail": "product-library.html"},
    "review-feedback.html": {"pass": "captain-approve-feedback-modal.html", "reject": "feedback-supplement-request.html", "supplement": "feedback-supplement-request.html", "filter": "rules.html"},
    "select-monthly-products.html": {"confirm": "captain-save-config-success-modal.html", "data": "product-library.html"},
    "product-library.html": {"set": "select-monthly-products.html", "filter": "rules.html"},
    "team-settings.html": {"save": "captain-save-config-success-modal.html", "limit": "select-monthly-products.html", "welcome": "rules.html"},
    "certificate-settings.html": {"save": "captain-save-config-success-modal.html", "preview": "certificate.html", "add": "certificate-settings.html"},
    "souvenir-settings.html": {"save": "captain-save-config-success-modal.html", "preview": "souvenir-claim.html", "finish": "souvenir-claim.html"},
    "bonus-ranking-settings.html": {"save": "captain-save-config-success-modal.html", "add": "select-monthly-products.html"},
    "rules.html": {"back": "index.html", "ok": "index.html", "rule": "rules.html"},
    "message-list.html": {"back": "index.html", "detail": "message-detail.html", "team": "team.html", "product": "product.html", "mine": MINE},
    "message-detail.html": {"back": "message-list.html", "list": "message-list.html", "team": "team.html", "product": "product.html", "certificate": "certificate.html", "souvenir": "souvenir-progress.html"},
}

ENHANCER = """
<script id="kz-link-enhancer">
(function(){
  const page = location.pathname.split('/').pop();
  const links = __MAP__;
  const map = links[page] || {};
  document.addEventListener('click', function(event){
    const el = event.target.closest('[data-action]');
    if(!el) return;
    const href = map[el.dataset.action];
    if(!href) return;
    event.preventDefault();
    event.stopImmediatePropagation();
    location.href = href;
  }, true);
})();
</script>
"""

def normalize_bottom_nav(path: Path, active: str) -> None:
    text = path.read_text(encoding="utf-8", errors="replace")
    text = re.sub(r"<nav class=\"bottom\">.*?</nav>", nav_html(active), text, flags=re.S)
    if "kz-unified-bottom-nav-css" in text:
        text = re.sub(r"<style id=\"kz-unified-bottom-nav-css\">.*?</style>", NAV_CSS.strip(), text, flags=re.S)
    else:
        text = text.replace("</head>", NAV_CSS + "\n</head>")
    path.write_text(text, encoding="utf-8")

def add_enhancer(path: Path) -> None:
    text = path.read_text(encoding="utf-8", errors="replace")
    import json
    script = ENHANCER.replace("__MAP__", json.dumps(ACTION_MAP, ensure_ascii=False))
    if "kz-link-enhancer" in text:
        text = re.sub(r"<script id=\"kz-link-enhancer\">.*?</script>", script.strip(), text, flags=re.S)
    else:
        text = text.replace("</body>", script + "\n</body>")
    path.write_text(text, encoding="utf-8")

def fix_absolute_mine_links(path: Path) -> None:
    text = path.read_text(encoding="utf-8", errors="replace")
    text = text.replace(
        "C:/Users/Administrator/Documents/Codex/2026-06-10/product-design-plugin-product-design-openai/outputs/kanzhong-redesigned-pages/04-mine-v2/design-source.html",
        MINE,
    )
    path.write_text(text, encoding="utf-8")

def main():
    for name, active in [("index.html", "home"), ("team.html", "team"), ("product.html", "product")]:
        normalize_bottom_nav(ROOT / name, active)
    for path in ROOT.glob("*.html"):
        fix_absolute_mine_links(path)
        add_enhancer(path)
    print("wired standard mobile suite links and bottom nav")

if __name__ == "__main__":
    main()
