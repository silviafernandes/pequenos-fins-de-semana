# Pequenos fins de semana — handoff

Prepared 30 November 2026. Start here when continuing this project in another session.

- Live website: https://silviafernandes.github.io/pequenos-fins-de-semana/
- Repository: https://github.com/silviafernandes/pequenos-fins-de-semana
- Application/data snapshot: **dcdc813c7ee2b5d6a5f9fa51599ab64d069aee37**
- Latest application feature merge: PR #32, 22 November 2026.
- Timezone: **Europe/Lisbon**. Dates below are observations, not evergreen facts.

This archive contains the full tracked project source, illustrations, fonts and
licences, test fixtures and data at that revision, plus this handoff. It is a
GitHub source ZIP: it does not contain a .git database, installed dependencies,
Cloud workspace state, credentials or the full original chat transcript.
Git history remains available in the repository; the important milestones and
user decisions are summarized here.

## Read in this order

1. [Current status and recommended follow-ups](handoff/CURRENT_STATUS.md)
2. [Product decisions and user preferences](handoff/PROJECT_CONTEXT.md)
3. [Architecture, setup and deployment runbook](handoff/RUNBOOK.md)
4. [Implementation history](handoff/HISTORY.md)
5. [Validation and limitations of this package](handoff/VALIDATION.md)

[Copyable next-session prompt](handoff/NEXT_SESSION_PROMPT.txt) is ready to paste.
The machine-readable provenance is in [MANIFEST.json](handoff/MANIFEST.json);
[SOURCE_HEALTH.json](handoff/SOURCE_HEALTH.json) records the current collection gaps.

## Snapshot status

| Item | Observed value |
| --- | --- |
| Data updated | 30 November 2026, 22:30:31 UTC / Lisbon |
| Tracked sources | 29 |
| Last source checks | 28 reachable; 1 unavailable |
| Published timed sessions | 19 |
| Pending records | 29; includes past sessions, not 29 new upcoming activities |
| Collected outings | 2; SEA LIFE is hidden from seasonal outings and appears in the permanent directory |
| Permanent directory | 17 places; 13 confirmed playground facilities |
| Latest production run | [46527197021 — success](https://github.com/silviafernandes/pequenos-fins-de-semana/actions/runs/46527197021) |
| Open pull requests | None at preparation time |

A reachable source is not proof of successful extraction or available places.
Consult source-specific health before reporting coverage.

## First steps in the next session

~~~sh
python3 handoff/verify_snapshot.py
~~~

For active development, use a fresh clone rather than treating this frozen ZIP
as the latest remote branch:

~~~sh
git clone https://github.com/silviafernandes/pequenos-fins-de-semana.git
cd pequenos-fins-de-semana
git status --short
git log -1 --oneline
~~~

To reproduce this exact application snapshot, check out dcdc813c7ee2b5d6a5f9fa51599ab64d069aee37.
To continue new work, inspect the current remote main first and preserve any
existing edits. The archive's handoff branch adds documentation only; the live
application was not redeployed for packaging.

Frozen session evidence normally expires after 48 hours. A later local preview
can legitimately show fewer events. Refresh against real sources, or use the
existing fixed-date tests; never manufacture fresh evidence timestamps.

The older CODEX_START_HERE.md and some README paragraphs describe earlier phases.
Deployment, several adapters and UI removals they request are already completed.
Use the current code, the dated status report and this summarized conversation
history together. This handoff is project context, not a replacement for the
next session's system, developer or user instructions.
