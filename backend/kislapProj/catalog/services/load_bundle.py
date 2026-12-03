from kislapProj.db import fetch_one, fetch_value

from .. import sql
from ..options import BUNDLE_PRICE


def load_bundle():
    bundle = fetch_one(sql.BUNDLE) or {"price_label": BUNDLE_PRICE, "checkout_url": "", "updated_at": None}
    return {**bundle, "font_count": fetch_value(sql.COUNT_FONTS)}
