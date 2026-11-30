# Architecture and runbook

## Stack and entry points

React 19 + Vite 7, JavaScript ES modules, lucide-react; a Python collector using
requests, BeautifulSoup, icalendar and recurring-ical-events. CI uses Node 22 and
Python 3.13. Vite's base is './', so the GitHub Pages subpath works.

| Area | Files |
| --- | --- |
| Main dashboard | src/App.jsx, src/styles.css |
| Header artwork | src/HeaderCollage.jsx, src/collages.js, public/illustrations/ |
| Category artwork | src/activityArtwork.js, public/illustrations/activity-*.webp |
| Dates and estimates | src/dates.js, src/timing.js |
| Calendar drafts | src/calendar.js |
| Client eligibility | src/age.js, src/eligibility.js |
| Feed/favourite resilience | src/feeds.js, src/favorites.js |
| Search, new badge | src/search.js, src/recency.js |
| Permanent directory | src/evergreenIdeas.json, src/ideas.js, src/navigation.js |
| Main collection | scripts/update.py |
| Publication gate/geography | scripts/eligibility.py, public/data/venues.json |
| Labelled provider programmes | scripts/adapters.py |
| Public provider catalogues | scripts/allegrow.py, scripts/knockknock.py |
| PlayLab | scripts/playlab.py, public/data/playlab-programme.json |
| Matosinhos posters | scripts/posters.py, public/data/poster-reviews.json |
| Maia monthly/PDF programmes | scripts/maia.py, public/data/maia-programmes.json |
| City agendas | scripts/official_agendas.py |
| Flexible seasonal outings | scripts/outings.py |
| Health/audit | scripts/source_health.py, scripts/audit_database.py |
| Telegram delivery | scripts/telegram_alerts.py |
| Safe deployment reuse | scripts/deployment_changes.py |

## Local setup

Use the repository's lockfile and the CI runtimes when possible.

~~~sh
npm ci --no-audit --no-fund
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
npm run dev
~~~

For Matosinhos OCR, the system packages are tesseract-ocr and tesseract-ocr-por
(the workflow installs them). A reviewed image can still be rechecked by its
bytes when OCR isn't installed. OCR candidates alone are never publication proof.

## Verification

~~~sh
python -m unittest discover -s tests -v
python scripts/audit_database.py
npm run test:unit
npm run build
npx playwright install chromium
npm run test:browser
~~~

If using an existing system Chromium instead of Playwright's browser, set
CHROMIUM_PATH to its actual path. BROWSER_TEST_PORT can choose a free preview
port; the test manages its own server. In the previous environment this was
/usr/bin/chromium, but verify paths in a new environment.

Browser regressions use controlled fixtures/time and intercept Google Calendar;
they don't sign in or save calendar events. Do not send real Telegram messages
to make a normal test pass.

A frozen data snapshot later than its evidence TTL can legitimately render fewer
cards. Use current verified collection or fixed-date test fixtures; don't bump
timestamps to make the page look populated.

## Collection flow

public/data/watchlist.json currently defines 29 sources. update.py uses bounded,
gentle public checks and respects its public-access/robots policy. It discovers
links, reads specific adapters or published structured calendars, refreshes or
invalidates session evidence, preserves first-added times and classifies records
against the venue registry. Core outputs:

- public/data/events.json: events, pendingEvents, excludedEvents, outings and
  eligibility summary.
- public/data/discoveries.json: per-source access, parsing, review, partial-crawl
  and failure reports plus qualified leads.
- public/data/history.json: opening/form observations, programme revisions,
  last-run stats and collection input/output digests.

Normal local refresh: python scripts/update.py. It writes these JSONs and can
use configured Telegram delivery for actionable signals. For a read-only or
test collection, don't provide messaging secrets; inspect scan() and the tests'
temporary DATA pattern. Do not use scripts/seed.py as a routine fresh scan.

The frontend starts with src/initial*.json fallbacks, then reads the public data
feeds independently, preserving the last good feed if another fails. It refreshes
every ten minutes and when visibility changes. Source reachability, actual
extraction, verified publication and booking availability are different states.

## Special collectors to preserve

- Knock-Knock reads only the organiser's public ICS export, expanding recurrence
  and respecting exceptions/cancellations. Never extend an old calendar into
  future sessions based on an assumed weekly pattern.
- PlayLab watches the public agenda/newsletter/form and detects changes. A
  specific reviewed fallback is allowed only within its bounded validity window.
  A replaced programme or changed live choices cannot inherit old confirmation.
- Matosinhos image reviews bind facts to the exact page, title/date and SHA-256
  of re-fetched artwork. New images go to review. A cancelled/sold-out page cannot
  inherit an “open” status from an old form.
- Maia PDF reviews bind the exact linked document, bytes, page title and date
  range; removal/replacement/change invalidates prior facts. Expired reviews and
  archive listings cannot crowd out current programmes.
- Wider municipal discovery must not revoke evidence checked by the dedicated
  Maia PDF adapter. This is covered by a combined-source regression.
- City agenda discovery understands Porto's empty relative overlay links,
  council aliases and Matosinhos numeric dates. It follows at most three unique
  explicit information links to known original providers per city source.
- Visit Maia calendars require a true start time, Lisbon timezone, matching
  venue and per-event admission evidence. Multi-day calendars do not become
  assumed one-hour activities.

## Automation and publication

.github/workflows/site.yml runs:
- Daily: 09:13 Europe/Lisbon.
- Additional Fridays: 10:07, 10:37, 11:07, 13:07 and 16:07 Europe/Lisbon.
- Pushes to main, pull requests, and manual dispatch.

PR checks run Python, JavaScript, build and browser regressions. Source/data
changes and scheduled/manual runs refresh the collector. UI-only pushes can
reuse data only when its input fingerprints and canonical output digests match
and its last successful collection is within 24 hours.

The source-data commit rebases on current main before pushing. Publication fetches
main again and verifies the data/input relationship before building and deploying
dist to GitHub Pages. Don't bypass deployment_changes.py checks, force-push over
a concurrent update, or publish a stale source/data pairing.

For changes: use a fresh branch, meaningful validation and the repo's PR/check
workflow. Follow current authorization for merging/publication and verify the
live behaviour after deployment. The GitHub connector successfully handled
commits/branches/PRs/merges in the previous session when shell write auth wasn't
available. Public clone/read access doesn't establish write permission.

## Telegram

Existing GitHub secrets are named TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID.
Their values and present validity were not exported or independently reverified
for this handoff. The user previously completed the setup. The separate
.github/workflows/telegram.yml supports configuration diagnostics and an opt-in
single test message. Its send_test input defaults to false. Normal checks and
source-change push builds don't need a real message; site.yml disables these
secrets for push-triggered collection. Source schedules/manual runs may use the
configured alerts according to the existing code.

## Operational notes

The original Cloud workspace could not start during packaging (provider
container-creation failure, gateway_unavailable / HTTP 503). This archive was
assembled through GitHub, not recovered from an available local filesystem.
Old /workspace checkouts, installed dependencies, screenshots and browser state
are not portable project state. The repository and this pinned archive are the
reliable starting point.
