# Product context and decisions

## Purpose

Pequenos fins de semana helps one family find nearby activities for children
younger than three. The site and event copy use Portuguese from Portugal; the
owner commonly chats in English. The geographical centre is CTT 4 Caminhos in
Senhora da Hora, with an exact 15 km straight-line radius. Porto, Matosinhos,
Maia and nearby parts of Gaia can qualify. Do not substitute driving time or a
city-centre coordinate for a verified venue.

The user's strongest recurring concern is collection quality: an attractive
dashboard is not enough if suitable library, club and municipal programmes are
missed. Prioritize original organisers and distinguish discovery from extraction.

## Admission and evidence

- The minimum age must be below 36 months. “A partir dos 3 anos”, 3+, and 36–48
  months do not qualify. Ranges such as 6–36 months and 2–6 years include younger
  children and can qualify.
- “Famílias”, “Geral”, a family category, or free child admission does not prove
  an activity admits babies. An explicit all-age statement can prove admission;
  Visit Maia preserves “Todas as idades” and uses a finite childhood subset
  internally for the existing eligibility representation.
- Require a real weekend date, actual start time, exact venue, explicit admission
  evidence and current source verification. A month-long agenda or a midnight
  calendar placeholder is not a timed baby session.
- Venue coordinates and provenance live in public/data/venues.json. Exact room
  aliases can belong to the same verified building. An unknown venue stays
  pending; don't geocode it to the city or a nearby street to make it qualify.
- Normal session evidence expires after 48 hours without a successful recheck.
  Keep evidence synchronized with the session fields. Do not refresh checkedAt
  simply because an old record still exists.
- PlayLab alone has a narrowly validated, time-bounded reviewed-programme fallback.
  Its review time must remain the real review time, not a fictional live check.
- The collector preserves cancelled/sold-out evidence and reports failed requests,
  partial discovery, inaccessible forms and artwork needing human review.
- A public page, form or purchase interface does not guarantee open vacancies.
  Keep booking uncertainty explicit; preserve a sold-out state over an old
  advertised registration opening.

## Timing, filters and calendar behaviour

The family prefers about 10:00, with sessions finishing before a 12:00 nap.
“Antes da sesta” uses the existing 11:30 finish threshold and includes labelled
estimates. These are preferences and optional filters, not a ban on afternoon
events. Defaults are no search/category/weekend/nap/indoor/favourites/opening
filters. The agenda initially renders 12 ranked cards; “Ver mais” and search can
expose additional matches. A card absent from the first twelve is not necessarily
missing from the database.

When an end time is not published, the source record keeps end=null. The UI,
nap filters and Google Calendar assume one elapsed hour, including clock changes,
and label the estimate. A published end takes precedence.

The calendar-plus icon opens a Google Calendar TEMPLATE draft in a new tab with
title, Lisbon time, venue, description, ages, price and source/booking links.
The visitor clicks Save. This requires no Google Calendar connector or OAuth
configuration, and no event is silently created in an account. The old ICS
helper remains tested; ICS download is not the card icon's current action.

Favourites are local to the visitor, stored under pfds-favorites. Portuguese
search is accent-insensitive. Date calculations and the displayed six-weekend
window use Lisbon, with a minute clock and visibility refresh.

## Approved appearance

The accepted direction is playful hand-cut paper collage with visible painted
or crayon-like texture, original child-friendly shapes and strong contrast.
Headings use Mali through the local Weekend font alias. The principal approved
colours are watermelon pink #f298ae and navy #18234b with a light background.
The user rejected strongly pastel, yellow-dominant and warm-brown treatments.

The earlier Margarida Sampaio direction was superseded. Reference links later
provided by the user were Melanie Johnsson, Halcyon Nights and Emma Tripolone:
https://www.melaniejohnsson.com/
https://www.halcyonnights.com.au/
https://www.emmatripolone.com/
These document visual taste, not an instruction to copy an artist's work.

The header title is “Planos pequenos. Manhãs grandes.” No underline beneath the
title. The illustrations are large. Four header collages—bird, city, butterfly
and music—randomize between visits and avoid the previous one via sessionStorage.
There is no manual “Mudar colagem” button. The butterfly eyes were refined to
simple handmade dots. Seven matching activity illustrations cover art, music,
sports, festivals, stories, nature and sensory play.

The CSS contains historical overrides: its first declarations do not describe
the final visual theme. Inspect the final cascade before editing it. A future
cleanup should preserve the current rendered appearance.

## Removed elements: do not accidentally restore

The user removed the “A nossa agenda” label, the radius/time-preference strip,
the “Menores de 3 anos · Matosinhos & arredores” eyebrow, the original large hero
scene/caption, introductory agenda copy/session count, availability/notification
explanatory panels, the stats strip, and the rain suggestion banner.
The “Novos anúncios” section was replaced by a small Novo badge on event cards
added in the last seven days. It uses immutable addedAt, not a changing scan time.

The behind-the-agenda/source details are a native collapsed disclosure. Its
navigation item opens it. Don't turn it back into a large permanently open panel.

## Permanent places

“Há sempre um plano” is independent of the dated calendar. It offers compact
cards, source information and direct Waze driving links, with search, municipality
and type filters and six items per page. It has 17 places, including Matosinhos
parks, SEA LIFE, Guli Family Club, KidsZone Matosinhos and Camelot Park. Use
“Brincar no interior” to find the indoor options.

Guli has a 0–2 baby zone and a 2–5 explorer area; KidsZone restricts under-twos
to Baby Zones; Camelot starts at age two and requires a telephone reservation.
The cards retain these distinctions and the organiser's conditions.

Facilities are recorded per place with evidence and explicit unknown/closed
states. Jardim Basílio Teles does have a playground, but its municipal equipment
age classification is 3–12; the park itself can still be a general outing.
A playground flag does not establish that its equipment suits an under-three.
Do not invent WC, changing tables, cafe availability or stroller access.
SEA LIFE appears here and is deliberately hidden from the seasonal outing grid.
“Outings collected” in the JSON can therefore exceed visible seasonal cards.

## Collaboration preferences

The user wants action and reviewable results, not repeated permission prompts or
general plans. Earlier turns repeatedly authorized implementation, checks and
publication to this same project. Treat that as conversation history; the next
session's actual authorization and tool permissions still govern its actions.
Explain genuine blockers, look up accessible context before asking, and keep
updates concise. Telegram/account messages are not routine test side effects.
