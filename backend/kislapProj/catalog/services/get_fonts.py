from kislapProj.db import endpoint, fetch_all

from .. import sql
from .load_bundle import load_bundle


@endpoint()
def get_fonts():
    bundle = load_bundle()
    return {
        "fonts": fetch_all(sql.SHOP_FONTS),
        "bundle": {
            "price_label": bundle["price_label"],
            "checkout_url": bundle["checkout_url"],
            "font_count": bundle["font_count"],
        },
    }
