# Implementation history

The repository is the source of Git history. This dated summary preserves the
conversation's main direction and links every merged PR returned at preparation.

The project started as an uploaded MVP ZIP and was developed into the current
GitHub Pages application. Early design experiments were superseded by the user's
approved Mali/watermelon/navy paper-collage direction. Later work concentrated on
verifiable collection, source freshness and practical calendar/place navigation.

| PR | Merged | Change |
| --- | --- | --- |
| [#1](https://github.com/silviafernandes/pequenos-fins-de-semana/pull/1) | 2026-11-09 | Monitor Florbela Espanca events and show upcoming registration openings |
| [#2](https://github.com/silviafernandes/pequenos-fins-de-semana/pull/2) | 2026-11-10 | Enforce the 15 km radius and verify individual sessions |
| [#3](https://github.com/silviafernandes/pequenos-fins-de-semana/pull/3) | 2026-11-10 | Read ALLEGROW public activity schedules and report eligibility |
| [#4](https://github.com/silviafernandes/pequenos-fins-de-semana/pull/4) | 2026-11-10 | Add Telegram configuration checks and a controlled delivery test |
| [#5](https://github.com/silviafernandes/pequenos-fins-de-semana/pull/5) | 2026-11-12 | Give the agenda an illustrated weekend notebook design |
| [#6](https://github.com/silviafernandes/pequenos-fins-de-semana/pull/6) | 2026-11-12 | Refresh the agenda with bold colour and original patterns |
| [#7](https://github.com/silviafernandes/pequenos-fins-de-semana/pull/7) | 2026-11-12 | Refine the UI with warm editorial styling and illustrated category cards |
| [#8](https://github.com/silviafernandes/pequenos-fins-de-semana/pull/8) | 2026-11-13 | Apply the approved pink-and-navy collage design |
| [#9](https://github.com/silviafernandes/pequenos-fins-de-semana/pull/9) | 2026-11-13 | Recover seasonal programmes and improve source collection coverage |
| [#10](https://github.com/silviafernandes/pequenos-fins-de-semana/pull/10) | 2026-11-13 | Collect official library posters and preserve sold-out status |
| [#11](https://github.com/silviafernandes/pequenos-fins-de-semana/pull/11) | 2026-11-13 | Use a labelled one-hour estimate for unpublished end times |
| [#12](https://github.com/silviafernandes/pequenos-fins-de-semana/pull/12) | 2026-11-13 | Add four paper collages and a header randomizer |
| [#13](https://github.com/silviafernandes/pequenos-fins-de-semana/pull/13) | 2026-11-13 | Refine the butterfly and add seven matching activity thumbnails |
| [#14](https://github.com/silviafernandes/pequenos-fins-de-semana/pull/14) | 2026-11-13 | Check PlayLab's official agenda and monthly programmes |
| [#15](https://github.com/silviafernandes/pequenos-fins-de-semana/pull/15) | 2026-11-16 | Add eight upcoming PlayLab sessions and recurring programme imports |
| [#16](https://github.com/silviafernandes/pequenos-fins-de-semana/pull/16) | 2026-11-16 | Add verified family outings and Christmas programme collection |
| [#17](https://github.com/silviafernandes/pequenos-fins-de-semana/pull/17) | 2026-11-16 | Collapse source details and add year-round family suggestions |
| [#18](https://github.com/silviafernandes/pequenos-fins-de-semana/pull/18) | 2026-11-16 | Replace Novos anúncios with recent-event badges |
| [#19](https://github.com/silviafernandes/pequenos-fins-de-semana/pull/19) | 2026-11-17 | Make year-round suggestions compact with Waze navigation |
| [#20](https://github.com/silviafernandes/pequenos-fins-de-semana/pull/20) | 2026-11-18 | Expand year-round ideas with filters and pagination |
| [#21](https://github.com/silviafernandes/pequenos-fins-de-semana/pull/21) | 2026-11-18 | Audit missing playgrounds, family facilities and event details |
| [#22](https://github.com/silviafernandes/pequenos-fins-de-semana/pull/22) | 2026-11-18 | Fix broken discovery links and expose collection coverage gaps |
| [#23](https://github.com/silviafernandes/pequenos-fins-de-semana/pull/23) | 2026-11-18 | Track Knock-Knock calendar and PlayLab programme changes |
| [#24](https://github.com/silviafernandes/pequenos-fins-de-semana/pull/24) | 2026-11-18 | Use PlayLab published revisions to avoid false change warnings |
| [#25](https://github.com/silviafernandes/pequenos-fins-de-semana/pull/25) | 2026-11-18 | Add Serralves Christmas market and track nearby markets |
| [#26](https://github.com/silviafernandes/pequenos-fins-de-semana/pull/26) | 2026-11-19 | Remove rainy-day suggestion banner |
| [#27](https://github.com/silviafernandes/pequenos-fins-de-semana/pull/27) | 2026-11-19 | Fix stale UI state, feed resilience and publication consistency |
| [#28](https://github.com/silviafernandes/pequenos-fins-de-semana/pull/28) | 2026-11-19 | Clarify unavailable agenda diagnostics |
| [#29](https://github.com/silviafernandes/pequenos-fins-de-semana/pull/29) | 2026-11-19 | Open Google Calendar drafts from activity cards |
| [#30](https://github.com/silviafernandes/pequenos-fins-de-semana/pull/30) | 2026-11-20 | Add Guli and indoor play options to Há sempre um plano |
| [#31](https://github.com/silviafernandes/pequenos-fins-de-semana/pull/31) | 2026-11-22 | Recover Maia baby events from monthly and festival programmes |
| [#32](https://github.com/silviafernandes/pequenos-fins-de-semana/pull/32) | 2026-11-22 | Track official agendas across Porto, Matosinhos and Maia |

The latest feature merge is #32, commit
67ded9cbce6741319841ab589f82f662b12202b9. All subsequent main commits returned by
the recent-history query, through the packaged base, are generated agenda/source
data updates. The packaged latest data commit is dcdc813c7ee2b5d6a5f9fa51599ab64d069aee37.

Important later corrections supersede earlier experiments: no manual collage
button; no stats strip; no separate Novos anúncios; no rain banner; no default
optional filters; Google Calendar drafts from the calendar icon; and compact
permanent suggestions with Waze. Preserve the final decisions in PROJECT_CONTEXT,
not every earlier intermediate design.

Historical validation: PR #32's full pipeline passed 143 Python tests, 11
JavaScript tests, the production build and browser regression checks. Latest
production validation is documented separately in VALIDATION.md.
