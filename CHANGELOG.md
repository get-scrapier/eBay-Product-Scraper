# Changelog

All notable changes to `scrapier-ebay-product` are recorded here. This
project follows [Semantic
Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-10-28

First release. Wraps the `ebay-product-details-scraper` endpoint.

### Added

- `EbayProduct` and `AsyncEbayProduct`, with identical surfaces.
- `product` and `product_page`.
- `bulk()` and `job()` for the v1 background job form, with `Job`/`AsyncJob` handles that poll, wait and reattach by id.
- A typed error hierarchy under `ScrapierError`, including `InsufficientCreditsError` carrying `.balance` and `.required`, and `RateLimitError` carrying `.retry_after`. 429/503/5xx and transport failures retry with jittered backoff; 400/401/404 and a 402 about the balance do not.
- `scrapier-ebay-product` command-line tool, JSON-only on stdout.
- `fetch()` as an escape hatch for parameters not yet wrapped.
- `py.typed`, so type checkers see the annotations.

### Renamed parameters

The wire name is kept in `_params.py` and nowhere else:

- `item` for the wire's `urls`.

### Notes on the API

Measured against the live endpoint and documented in the README rather
than smoothed over:

- ``price_value`` and ``price_currency`` are the parsed pair;
``product_price`` is the display string. The search endpoint only gives
you the display form, so this is where numbers come from.

- An item id or a full URL both work, and a URL from any regional eBay
site is accepted.

[0.1.0]: https://github.com/devscraper-007/scrapier-ebay-product/releases/tag/v0.1.0
