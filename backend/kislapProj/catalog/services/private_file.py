from django.conf import settings


def private_file(*parts):
    root = settings.PRIVATE_DIR.resolve()
    path = root.joinpath(*parts).resolve()
    return path if path.is_relative_to(root) and path.is_file() else None
