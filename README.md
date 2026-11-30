# POCUS 2027 news

News posts for the "News & updates" page on neonataltraining.org.

The page reads `news.json` from this repository and shows the posts, newest first. To add a post, add an entry to `news.json` with `date` (YYYY-MM-DD), `title`, `text` and optionally `link` and `linkText`.

## Sponsors

The "Our sponsors" page reads `sponsors.json`. Each sponsor has `name`, and optionally `logo` (image URL, e.g. a file in the `logos/` folder) `url` (sponsor website) and `bg` (card background colour, for logos with a coloured background). Sponsors are shown in the order of the list. Remove an entry to take a sponsor off the page.

## PDF files

The download buttons on the website link to the PDFs in `files/`. Replace a file under the same name to update it; the link stays the same.

## Event calendar

The "Event calendar" page (`pages/events.html`) reads `events.json`. Each event has `title`, `start`, `end` (YYYY-MM-DD), `city`, `country`, `format` (in person / online / hybrid), `type` (course / conference / webinar), `topic` (pocus / neonatology / paediatrics), `organiser`, `url`, and optionally `featured` (shown at the top), `text` and `language` ("sv" = Swedish-speaking, shown with a Swedish badge and filter). Past events are hidden automatically.

Suggestions from the page's form arrive in `data/event-submissions.jsonl` (collected every 2 hours by `.github/workflows/events.yml`) with status `pending`. They are checked against the organiser's own website before being added to `events.json`; set `status` to `added` or `rejected` afterwards. The workflow also rebuilds `events.ics`, a calendar feed people can subscribe to.
