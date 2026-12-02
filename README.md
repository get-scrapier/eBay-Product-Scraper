[![eBay Product Scraper API by Scrapier](assets/banner.svg)](https://scrapier.io?utm_source=github&utm_medium=referral&utm_content=ebay-product-scraper)

# eBay Product Scraper for Python

Scrape one eBay item to JSON: price, condition, item specifics, delivery terms and seller feedback. Built on the [Scrapier API](https://scrapier.io?utm_source=github&utm_medium=referral&utm_content=ebay-product-scraper):
one HTTPS request, no headless browser to run, no parser to maintain.

[![tests](https://github.com/get-scrapier/eBay-Product-Scraper/actions/workflows/test.yml/badge.svg)](https://github.com/get-scrapier/eBay-Product-Scraper/actions/workflows/test.yml)
[![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue)](pyproject.toml)
[![Get a free API key](https://img.shields.io/badge/Get_a_free_API_key-F4511E)](https://app.scrapier.io/dashboard/api-keys?utm_source=github&utm_medium=referral&utm_content=ebay-product-scraper)

[Quickstart](#quickstart) · [Fields](#what-it-does) · [CLI](#command-line) · [FAQ](#faq)

## Quickstart

1. Get an API key from the [Scrapier dashboard](https://app.scrapier.io/dashboard/api-keys?utm_source=github&utm_medium=referral&utm_content=ebay-product-scraper). No credit card needed to start.
2. Install:

   ```bash
   pip install git+https://github.com/get-scrapier/eBay-Product-Scraper
   ```

3. Run:

```python
from scrapier_ebay_product import EbayProduct

client = EbayProduct(api_key="sk_live_...")   # or set SCRAPIER_API_KEY

item = client.product("123456789012")
print(item["product_title"], item["price_value"],
      item["price_currency"], item["seller_feedback_score"])
```

The same code is in [`examples/quickstart.py`](examples/quickstart.py).

## Use cases

- **Price monitoring**
- **Resale research**
- **Competitor tracking**
- **Catalog enrichment**

## What it does

Reads one eBay item in full -- the parsed price, the condition
description, the item specifics table, the delivery and return terms,
and the seller's feedback standing.

Wraps the Scrapier `ebay-product-details-scraper` endpoint.

## Calling it

```python
record = client.product(item)   # a plain dict
page = client.product_page(item)
page.item           # the same record
page.data           # the whole envelope
```

One request, one record. An input the API has no record for comes back
as an empty dict rather than raising.

## Fields you actually get back

Observed on live responses, not copied from a schema.

| Field | Notes |
|---|---|
| `item_id`, `item_number`, `detail_url` | identity |
| `product_title` | the listing title |
| `product_price` | the display string |
| `price_value`, `price_currency` | **the parsed pair** -- use these for arithmetic |
| `product_condition`, `condition_description` | the condition |
| `item_description` | the seller's description |
| `item_specifics` | the specifications table |
| `brand`, `availability` | about the item |
| `delivery_info`, `return_policy` | the terms |
| `seller_feedback_score`, `positive_feedback` | the seller's standing |
| `product_image` | the main image |

## Quirks worth knowing

``price_value`` and ``price_currency`` are the parsed pair;
``product_price`` is the display string. The search endpoint only gives
you the display form, so this is where numbers come from.

An item id or a full URL both work, and a URL from any regional eBay
site is accepted.

## Async

`AsyncEbayProduct` exposes every method `EbayProduct` does, with
identical arguments.

```python
import asyncio
from scrapier_ebay_product import AsyncEbayProduct

async def main():
    async with AsyncEbayProduct() as client:
        rows = await client.product(item)

asyncio.run(main())
```

## Bulk jobs

For hundreds of inputs, submit one background job instead of paging:

```python
job = client.bulk([...], max_items=1000)   # up to 10,000 per input
print(job.job_id, job.status)

rows = job.wait(timeout=1800, poll_interval=5)
```

Reattach from another process with `client.job(job_id)`, then read
`job.data`.

Submits are deduplicated server-side on the request parameters, so an
identical submit returns the job the first one created — including when
that job **failed**. Vary a parameter to force a fresh attempt.

## Errors

Everything derives from `ScrapierError`, so one `except` can catch the
lot while you still get to be specific when it matters.

```python
from scrapier_ebay_product import InsufficientCreditsError, RateLimitError, ScrapierError

try:
    rows = client.product(item)
except InsufficientCreditsError as exc:
    print(f"out of credits: {exc.balance} left, {exc.required} needed")
except RateLimitError as exc:
    print(f"slow down for {exc.retry_after}s")
except ScrapierError as exc:
    print(f"something else: {exc}")
```

| Exception | When |
|---|---|
| `ConfigurationError` | no API key, or a reserved parameter was passed |
| `TransportError` | the request never got a response |
| `BadRequestError` | 400 — bad input |
| `AuthenticationError` | 401 — bad or missing key |
| `InsufficientCreditsError` | 402 with a balance — carries `.balance` and `.required` |
| `NotFoundError` | 404 |
| `RateLimitError` | 429 — carries `.retry_after` |
| `ScrapeTimeoutError` | 504 — the scrape itself ran out of time |
| `ServiceUnavailableError` | 503 |
| `ServerError` | 5xx |
| `JobFailedError` | a bulk job finished in `failed` — carries `.errors` |
| `APIError` | the base for anything with a status code |

429, 503, 5xx and transport failures are retried automatically with
jittered backoff that honours `Retry-After`. 400, 401, 404 and a 402
about your balance are not — retrying those only wastes time.

## Command line

```bash
export SCRAPIER_API_KEY=sk_live_...

scrapier-ebay-product <item>
```

JSON on stdout and nothing else, so it pipes. Global flags (`--api-key`,
`--base-url`, `--timeout`, `--jsonl`, `--indent`) work anywhere on the
line. Exit codes: `0` success, `2` usage or configuration, `3` API
error.

## Client reference

```python
EbayProduct(
    api_key=None,        # falls back to $SCRAPIER_API_KEY
    base_url=None,       # falls back to $SCRAPIER_BASE_URL, then the default
    timeout=120.0,
    max_retries=3,       # for 429/503/5xx and transport failures
    http_client=None,    # bring your own httpx.Client
)
```

The key is sent in the `X-API-Key` header only — never in a URL or a
request body, so it will not end up in a proxy log.

Every call also accepts `method="GET"` if you would rather the
parameters went in the query string, `use_proxy=True` to route the
scrape through Scrapier's proxy pool, and `raw_data=True` to get the
upstream payloads instead of parsed rows.

Python 3.9+. The only dependency is `httpx`. Ships `py.typed`.

## FAQ

### Is this eBay Product Scraper free?
The client code is MIT-licensed. It needs a Scrapier API key, and requests are
billed in credits; failed requests are not billed. See
[pricing](https://scrapier.io/pricing?utm_source=github&utm_medium=referral&utm_content=ebay-product-scraper). You can start without a credit card.

### Do I need proxies or a headless browser?
No. The scrape runs on Scrapier's servers and returns JSON.

### How do I scrape in bulk?
Use [bulk jobs](#bulk-jobs): submit many inputs as one background job, then `job.wait()`.

### Can an AI agent use this?
Yes. See [`AGENTS.md`](AGENTS.md), or connect the
[Scrapier MCP server](https://docs.scrapier.io/ai/mcp/?utm_source=github&utm_medium=referral&utm_content=ebay-product-scraper).

## More from Scrapier

180+ endpoints across 35+ platforms: [browse them all](https://github.com/get-scrapier).

## Support

[Open an issue](https://github.com/get-scrapier/eBay-Product-Scraper/issues) or read the [docs](https://docs.scrapier.io/?utm_source=github&utm_medium=referral&utm_content=ebay-product-scraper).

## License

MIT. See [LICENSE](LICENSE).
