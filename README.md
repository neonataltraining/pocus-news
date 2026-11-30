# POCUS 2027 news

News posts for the "News & updates" page on neonataltraining.org.

The page reads `news.json` from this repository and shows the posts, newest first. To add a post, add an entry to `news.json` with `date` (YYYY-MM-DD), `title`, `text` and optionally `link` and `linkText`.

## Sponsors

The "Our sponsors" page reads `sponsors.json`. Each sponsor has `name`, and optionally `logo` (image URL, e.g. a file in the `logos/` folder) `url` (sponsor website) and `bg` (card background colour, for logos with a coloured background). Sponsors are shown in the order of the list. Remove an entry to take a sponsor off the page.

## PDF files

The download buttons on the website link to the PDFs in `files/`. Replace a file under the same name to update it; the link stays the same.

## Event calendar

The "Event calendar" page (`pages/events.html`) reads `events.json`. Each event has `title`, `start`, `end` (YYYY-MM-DD), `city`, `country`, `format` (in person / online / hybrid), `type` (course / conference / webinar), `topic` (pocus / neonatology / paediatrics), `organiser`, `url`, and optionally `featured` (shown at the top), `text` and `language` ("sv" = Swedish-speaking, shown with a Swedish badge and filter). Past events are hidden automatically.

Suggestions from the page's form arrive in `data/event-submissions.jsonl` (collected every 2 hours by `.github/workflows/events.yml`) with status `pending`. They are checked against the organiser's own website, but **never published without Frank's approval** (rule from Frank, 30 Nov 2026). At each update: verify each `pending` suggestion, set its status to `checked` (or `rejected` if it is spam, a test, irrelevant or cannot be verified) and add a short `note`. Do NOT add submitted events to `events.json` yourself. Instead, list every `checked` suggestion in the run's reply to Frank (title, dates, place, organiser, link, what you verified) and ask which to publish. Only after Frank says yes: add it to `events.json` and set status to `added`; if he says no, set `rejected`. Events you find yourself in the web search (sources below) may still be added directly as before. The workflow also rebuilds `events.ics`, a calendar feed people can subscribe to.

Sources to check at every update (in addition to a general web search):
- Svenska Neonatalföreningen: the "Kalender" list on https://neo.barnlakarforeningen.se/ and each event page under https://neo.barnlakarforeningen.se/kalender/. Add neonatal, paediatric and POCUS events with `"source":"neonatalforeningen"`. Events held in Swedish (Swedish title or national Swedish meeting) get `"language":"sv"`; English-language international events listed there do not. Merge duplicate listings of the same event.
- https://www.neoguide.org/neoguide-conferences.html and https://99nicu.org/calendar/

## Useful links

The "Useful links" page (`pages/links.html`) reads `links.json`: a list of groups, each with `group` and `links` (`name`, `text` = one neutral sentence, `url` (https only), `kind`, `language` "en"/"sv"). At every calendar update, also check that each link still works and still shows the described content; fix moved links, remove dead ones, and mention changes in the summary. Only add new links that are clearly useful, free or reputable, and verified (no commercial sales pages).
