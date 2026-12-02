"""eBay Product Scraper: quickstart.

    export SCRAPIER_API_KEY=sk_live_...
    python examples/quickstart.py
"""
from scrapier_ebay_product import EbayProduct

client = EbayProduct()  # reads SCRAPIER_API_KEY

item = client.product("123456789012")
print(item["product_title"], item["price_value"],
      item["price_currency"], item["seller_feedback_score"])
