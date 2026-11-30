# Status as of 30 November 2026

This report is pinned to dcdc813c7ee2b5d6a5f9fa51599ab64d069aee37. Recheck remote main and source freshness when
resuming; current dates matter for all event and evidence windows.

## Completed, live work

The live website has the approved Mali/watermelon/navy collage design, randomized
large header artwork without the shuffle button, matching activity thumbnails,
no default optional filters, favourites, accent-insensitive search, recent-event
badges, Google Calendar draft links, labelled one-hour end estimates, a collapsed
source panel, dated outings, and a compact 17-place permanent directory with Waze,
filters, six-item pagination and evidence-backed facilities.

The collector covers 29 sources, including official Porto family listings,
Matosinhos municipal/culture listings, Maia culture/tourism/library programmes,
and the existing clubs, libraries, museums and provider catalogues. PRs #1–#32
are merged. No open PR was returned during preparation. There is no known
unfinished feature branch that the next session must merge.

The current request was only to prepare this handoff. The follow-ups below are
recommendations grounded in current evidence, not a claim that the user has
assigned a new feature during this packaging step.

## Latest observed data and automation

- events.json and history lastRun: 2026-11-30T22:30:31+00:00.
- Published timed sessions: 19, with dates 6 December 2026–10 January 2027.
- Pending records: 29, including 22 with an out-of-weekend-window reason.
  Reasons can overlap; don't advertise these as 29 missing future activities.
- Published records by sourceType: auto-jsonld 14, playlab-programme 4,
  visitmaia-calendar 1.
- Collected outings: SEA LIFE (valid through 14 January 2027) and Maia market
  (through 3 January 2027). The UI excludes SEA LIFE from seasonal outings because
  it belongs in the permanent directory.
- Sources: 28 reachable, one unavailable. Health totals: review-needed 7, partial 6,
  discovery-only 8, collected 5, no-sessions 2, unavailable 1.
- Latest production run: https://github.com/silviafernandes/pequenos-fins-de-semana/actions/runs/46527197021
  completed successfully, including collection, audit, build and publication.
- Its recorded creation time was 22:27 UTC despite the configured daily 09:13
  schedule. Recent daily runs also started late. Investigate actual scheduling
  if time-critical alerts become the next priority; do not promise exact delivery.

The successful workflow is evidence of execution, not evidence that every
reachable source produced suitable events or that registrations have places.

## Collection follow-ups

### 1. Review current Matosinhos artwork

Bibliotecas de Matosinhos reports four poster candidates needing review across:
- https://www.bibliotecasearquivosmatosinhos.pt/evento-44/oficinas-de-natal-2026-a-magia-do-natal
- https://www.bibliotecasearquivosmatosinhos.pt/evento-44/bebeteca-magica-yoga-de-encantar-65

Two linked forms.gle URLs failed the collector's robots check with HTTP 400.
Do not bypass that policy or infer vacancies. Review the organiser's original
poster details, literal admission age and event date before updating the hash-bound
review file. Zero sessions were extracted from this source in the latest run;
this does not mean the library has no events.

### 2. Renew or verify PlayLab's programme

The live form returns HTTP 401. The report has programmeChangePending=true after
a new newsletter signal, liveSessions=0, reviewedSessions=4 and reviewNeeded=true.
The fallback's real review date is 16 November 2026; validUntil is 13 December.
The four remaining reviewed sessions are:
- 6 December 10:00: Baby Messy Play de Natal.
- 12 December 10:00: Baby Lab de Natal.
- 12 December 11:00: Christmas story time.
- 13 December 10:00: Messy Play de Natal.

The source's mistaken 12/11 Christmas-story date was explicitly corrected to
12/12 by the user. The fallback includes the original screenshot choices and the
documented correction. Do not invent a successful live check or extend expiry.
New programme/form/age evidence is needed before later sessions are added.

### 3. Verify the separate Maia Christmas concert

The screenshot lead “Uma História (de Natal) Cantata” says 6 December at 16:00,
Auditório do Fórum da Maia. It does not establish a year or numerical admission
age. The previous session requested the Instagram post link; it has not been
provided in this conversation. The lead remains in maia-programmes.json and the
source report. Do not silently turn it into a 2026 baby session.

This is distinct from the verified Visit Maia Christmas parade on 6 December
2026, 17:30–18:30 at Praça Dr. José Vieira de Carvalho, displayed as all ages.
The “Joaninha voa, voa” show successfully added on 22 November was on 28 November;
it is now past and must not be reinserted into the future calendar.

### 4. Repair the outdated Pumpkin entry

https://pumpkin.pt/agenda/ returns HTTP 404 in the latest run. Verify a current
public agenda endpoint before replacing or retiring this watchlist URL. Other
sources are available, so this is not a global collection outage.

### 5. Recheck seasonal outing gaps and extraction coverage

Serralves Christmas market, Matosinhos Christmas market, Zoo da Maia and Mercado
Ferreira Borges report review-needed and no verified outing in the latest run.
Earlier work did add or investigate them; do not treat older dates/hours/age
claims as current proof when the adapter now refuses publication.

Knock-Knock's public calendar was reachable but returned no upcoming sessions.
The correct result is not to extend its historical recurrences.

Several municipal/aggregator sources are reachable but discovery-only or partial.
Improve concrete extraction and original-provider follow-through where evidence
allows; adding a link to the watchlist is not the same as importing its programme.
Keep the per-source reports explicit.

### 6. Documentation and maintainability

CODEX_START_HERE.md lists already-completed early tasks. README still mentions a
separate “Novos anúncios” section and a 13 November reminder. Those are historical
documentation drift; the current UI uses seven-day Novo badges and the reminder
is past. The stylesheet retains superseded declarations beneath later overrides.
If documentation or CSS cleanup is requested, preserve the actual current UI.

## No silent scope changes

Do not redesign the approved theme, re-add removed panels, change the target age,
substitute broader driving distances, mass-import vague family activities, run
old seed data over the live dataset, or send account messages merely to show
progress. Choose the next concrete task according to the next user request and
current evidence.
