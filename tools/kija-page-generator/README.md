# Kija Page Generator

Builds a custom Kija Creative landing page for one Cliqbux prospect restaurant.
The page lives on cliqbuxsites.com, is linked from the Kija email (Touch 4, sent as Kiel),
and books Kiel's Calendly.

## Web version (host this)
`web/index.html` is a single self-contained file. Host it anywhere static
(for example cliqbuxsites.com/tools/kija-generator/) and it runs entirely
in the browser: fill in the restaurant, preview live, download the finished
page as `kija-<restaurant>-<token>.html`.

## Command line version
`python3 generate_kija_page.py sample-data.json`
or `--batch restaurants.json` with a JSON list. Same template, same output.

## Per restaurant you need
Restaurant name, owner first name, city, cuisine, Order Readiness Score,
weakest category, and the three failed findability checks (title + one line each).
That is the same data the story is built from, so one record makes both.
