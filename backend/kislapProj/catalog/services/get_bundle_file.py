from kislapProj.db import endpoint
from kislapProj.validators import fail

from ..messages import BUNDLE_MISSING
from ..options import BUNDLE_FILE, BUNDLE_FOLDER, FONT_KINDS
from .private_file import private_file


@endpoint()
def get_bundle_file():
    path = private_file(BUNDLE_FOLDER, BUNDLE_FILE)

    if not path:
        fail(BUNDLE_MISSING)

    return {"path": path, "name": path.name, "content_type": FONT_KINDS["zip"]}
