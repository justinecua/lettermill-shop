from .private_file import private_file


def describe_file(*parts):
    path = private_file(*parts)
    return {"name": parts[-1], "size": path.stat().st_size if path else None}
