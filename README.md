<p align="center">
  <a href="https://scrapfly.io/scrapers/google"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/cover-orbweb-night.svg">
    <img src="./assets/cover-orbweb-day.svg" alt="Google Search Scraper for Python. Results, keywords and places." width="100%">
  </picture></a>
</p>

# Google Search Scraper for Python

Use `scrape_serp` for ranked results and `scrape_keywords` for suggestions. For local searches, start with `find_google_map_places` and pass the place URLs to `scrape_google_map_places`.

[Extracted fields](#extracted-fields) · [Guide](https://scrapfly.io/blog/posts/how-to-scrape-google) · [Python SDK](https://github.com/scrapfly/python-scrapfly) · [Live tests](https://github.com/scrapfly/scrapfly-scrapers/blob/ci-status/status/google-scraper.md)

## Choose a function

With Python 3.12 or later, run `python preview.py` to list the inputs without an API key. See [google.py](google.py) for types and default values.

| Function | Required inputs | Optional inputs |
|---|---|---|
| `find_google_map_places` | `query` | None |
| `scrape_ai_mode` | `query` | `hl`, `gl` |
| `scrape_google_map_places` | `urls` | None |
| `scrape_keywords` | `query` | None |
| `scrape_serp` | `query` | `max_pages`, `resolve_goto_urls` |

## Run a request

Install [Poetry](https://python-poetry.org/) and set `SCRAPFLY_KEY` in your shell using your [dashboard key](https://scrapfly.io/dashboard). Replace the uppercase values with your own inputs. The last argument is a JSON object.

```sh
poetry install --no-root
poetry run python run.py scrape_serp '{"query": "QUERY", "max_pages": 1}'
```

The command prints JSON to standard output. Add `> result.json` to save it. A single call can fetch multiple pages and use [API credits](https://scrapfly.io/pricing). Only request data you have permission to access.

If the command reports a missing argument, check the required inputs above. To test the launcher without sending requests, run `python -m unittest -v test_preview`.

## Extracted fields

Each JSON Schema lists common fields. A page may omit some of them.

### `scrape_serp`

```json
{
  "type": "array",
  "items": {
    "type": "object",
    "properties": {
      "position": {"type": "integer"},
      "title": {"type": "string"},
      "url": {"type": "string"},
      "origin": {"type": ["string", "null"]},
      "domain": {"type": "string"},
      "description": {"type": ["string", "null"]},
      "date": {"type": ["string", "null"]}
    }
  }
}
```

<details>
<summary><code>find_google_map_places</code> · place URLs</summary>

Place URLs for `scrape_google_map_places`.

```json
{"type": "array", "items": {"type": "string"}}
```

</details>

<details>
<summary><code>scrape_ai_mode</code> · query, answer, sources, captured_at</summary>

```json
{
  "type": "object",
  "properties": {
    "query": {"type": "string"},
    "answer": {"type": "string"},
    "sources": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "title": {"type": "string"},
          "url": {"type": "string"},
          "snippet": {"type": ["string", "null"]}
        }
      }
    },
    "captured_at": {"type": "string"}
  }
}
```

</details>

<details>
<summary><code>scrape_google_map_places</code> · name, category, address, website</summary>

```json
{
  "type": "array",
  "items": {
    "type": "object",
    "properties": {
      "name": {"type": "string"},
      "category": {"type": ["string", "null"]},
      "address": {"type": ["string", "null"]},
      "website": {"type": ["string", "null"]},
      "phone": {"type": ["string", "null"]},
      "review_count": {"type": ["string", "null"]},
      "stars": {"type": "string"},
      "5_stars": {"type": "string"},
      "4_stars": {"type": "string"},
      "3_stars": {"type": "string"},
      "2_stars": {"type": "string"},
      "1_stars": {"type": "string"}
    }
  }
}
```

</details>

<details>
<summary><code>scrape_keywords</code> · related_search, people_ask_for</summary>

```json
{
  "type": "object",
  "properties": {
    "related_search": {"type": "array", "items": {"type": "string"}},
    "people_ask_for": {"type": "array", "items": {"type": "string"}}
  }
}
```

</details>

## Source

The scraper lives in [the Python collection](https://github.com/scrapfly/scrapfly-scrapers/tree/main/google-scraper). This repository adds a single-function launcher and offline tests. [UPSTREAM](UPSTREAM) records the source revision.

[Report a parser issue](https://github.com/scrapfly/scrapfly-scrapers/issues/new) · [License](LICENSE)
