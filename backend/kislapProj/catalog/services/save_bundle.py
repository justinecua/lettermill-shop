from django.utils import timezone

from kislapProj.db import endpoint, fetch_one
from kislapProj.validators import clean_text

from .. import sql
from ..validators import clean_checkout_url


@endpoint()
def save_bundle(data):
    price_label = clean_text(data.get("price_label"), "Price", 40)
    checkout_url = clean_checkout_url(data.get("checkout_url"))

    bundle = fetch_one(sql.SAVE_BUNDLE, [price_label, checkout_url, timezone.now()])

    return {"bundle": bundle}
