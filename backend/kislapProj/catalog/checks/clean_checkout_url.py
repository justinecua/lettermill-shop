from urllib.parse import urlparse

from kislapProj.validators import fail

from ..messages import BAD_CHECKOUT_URL

MAX_URL_LENGTH = 500


def clean_checkout_url(value):
    url = value.strip() if isinstance(value, str) else None
    if url is None:
        fail(BAD_CHECKOUT_URL)
    if not url:
        return ""
    parts = urlparse(url)
    if len(url) > MAX_URL_LENGTH or parts.scheme != "https" or not parts.netloc or any(c.isspace() for c in url):
        fail(BAD_CHECKOUT_URL)
    return url
