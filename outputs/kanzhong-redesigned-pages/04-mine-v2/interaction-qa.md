# Mine Page Interaction QA

## 2026-06-17

- Added `mine-page-links` script to `design-source.html`.
- Wired top icons: notification -> `live-reminder-modal.html`, settings -> `profile-setup.html`.
- Wired profile card: avatar, edit icon, and personal info -> `profile-setup.html`.
- Wired profile stats: joined teams -> `my-teams.html`, contribution -> `leaderboard.html`, certificates -> `all-certificates.html`, souvenir -> `souvenir-claim.html`.
- Wired team section: all teams -> `my-teams.html`, joined team rows/buttons -> `team.html`.
- Wired souvenir card and claim button -> `souvenir-claim.html`.
- Wired certificates with event delegation so original and carousel-cloned cards are covered.
- Wired monthly tasks: feedback -> `feedback.html`, product photo and receipt upload -> `upload-proof.html`.
- Wired product ownership rule strip -> `rules.html`.
- Bottom navigation links remain active: home, team, product, mine.
- Static target check: all referenced suite pages exist.
- Browser click check: profile, stats, all teams, team row, souvenir, certificate, tasks, rule strip, top icons, and bottom nav sampled successfully.
- final result: passed
