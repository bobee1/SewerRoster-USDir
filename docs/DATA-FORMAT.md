# Listing data format

One file per city: `data/<state>/<city>.json`, for example `data/co/denver.json`.

```json
{
  "city_key": "co/denver",
  "listings": [
    {
      "slug": "acme-sewer-and-drain",
      "name": "Acme Sewer and Drain",
      "area": "Serves all of Denver",
      "street_address": "",
      "website": "https://acmesewer.com/",
      "services": ["repair", "trenchless", "camera"],
      "specialist": true,
      "emergency_24_7": false,
      "featured": false,
      "license": {"number": "PC.0000000", "status": "active", "checked": "2027-01-05"},
      "hours": "Mon-Fri 7am-6pm",
      "phone": "",
      "summary": "<p>Hand-written facts about this company.</p>",
      "last_checked": "2027-01-05",
      "sources": ["license board record", "company website", "map listing"]
    }
  ]
}
```

| Field | Required | Notes |
| --- | --- | --- |
| slug | yes | URL part, unique within the city |
| name | yes | Legal or trading name, as on the license record or website |
| area | yes | Street area or service-area wording shown on the card |
| street_address | no | Only if the company shows one publicly; used in schema |
| website | yes | Must start with http(s):// |
| services | yes | Slugs from `src/services.json`: repair, replacement, trenchless, lining, bursting, camera, jetting, cleaning |
| specialist | no | true for sewer or trenchless specialists; they are sorted first |
| emergency_24_7 | no | true only when the company itself says it offers 24/7 service |
| featured | no | Paid spot; max 3 per city (`max_featured`); always labeled "Featured" |
| license | no | number, status, date checked on the state board |
| hours | no | From the company's website |
| phone | no | Shown only if `show_company_phones` is true in `src/site.json` (owner decision, off for now) |
| summary | no | Hand-written. A business page is indexed only with a summary of 50+ words, a license number and 3+ services; otherwise it is noindex |
| last_checked | yes | YYYY-MM-DD. Older than `recheck_days` (90) makes the audit fail until rechecked or removed |
| sources | no | Where the facts were checked; not shown on the site |

Never copy star ratings or review text from Google, Yelp or other sites.

## When a city page goes live

A city page (and its state page and business pages) is built only when the city has at least
`city_min_listings` (20) valid listings **and** an `intro` in `src/cities.json`.
The call box and quote form appear only once the city has a tracked number
(`tracked_phone_display` and `tracked_phone_e164` in `src/cities.json`).

## City copy in src/cities.json

`intro`, `cost_range`, `lateral_owner`, `permit_office` (HTML strings), `faq` (list of `{"q", "a"}`),
`nearby` (other city keys). Empty sections are left off the page.
