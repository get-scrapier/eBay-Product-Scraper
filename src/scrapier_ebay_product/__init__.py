"""Official Python client for the Scrapier ``ebay-product-details-scraper`` endpoint.

Scrape one eBay item in full: price, condition, specifics and seller
feedback.

Reads one eBay item in full -- the parsed price, the condition
description, the item specifics table, the delivery and return terms,
and the seller's feedback standing.

::

    from scrapier_ebay_product import EbayProduct

    client = EbayProduct(api_key="sk_live_...")   # or $SCRAPIER_API_KEY

    item = client.product("123456789012")
    print(item["product_title"], item["price_value"],
          item["price_currency"], item["seller_feedback_score"])

For many inputs at once there is ``client.bulk(...)``, which submits a
background job instead of paging.

:class:`AsyncEbayProduct` is the same surface, awaited.

One package per endpoint: this one wraps
``ebay-product-details-scraper`` and nothing else. See the README for
the other Scrapier endpoint packages.

Create a key at https://app.scrapier.io/dashboard/api-keys.
"""
from ._endpoints import ENDPOINT, ITEMS_KEY, SLUG, BULK_INPUT_KEY
from ._http import DEFAULT_BASE_URL, ENV_API_KEY, ENV_BASE_URL
from ._version import __version__
from .async_client import AsyncEbayProduct
from .client import EbayProduct
from .errors import (
    APIError,
    AuthenticationError,
    BadRequestError,
    ConfigurationError,
    InsufficientCreditsError,
    JobFailedError,
    NotFoundError,
    RateLimitError,
    ScrapeTimeoutError,
    ScrapierError,
    ServerError,
    ServiceUnavailableError,
    TransportError,
)
from .jobs import AsyncJob, Job
from .models import Page

__all__ = [
    "__version__",
    "EbayProduct",
    "AsyncEbayProduct",
    "Page",
    "Job",
    "AsyncJob",
    "ScrapierError",
    "ConfigurationError",
    "TransportError",
    "APIError",
    "BadRequestError",
    "AuthenticationError",
    "InsufficientCreditsError",
    "NotFoundError",
    "RateLimitError",
    "ServiceUnavailableError",
    "ScrapeTimeoutError",
    "ServerError",
    "JobFailedError",
    "DEFAULT_BASE_URL",
    "ENV_API_KEY",
    "ENV_BASE_URL",
    "ENDPOINT",
    "SLUG",
    "ITEMS_KEY",
    "BULK_INPUT_KEY",
]
