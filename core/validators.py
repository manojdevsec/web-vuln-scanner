from urllib.parse import urlparse


def validate_url(url: str):

    parsed = urlparse(url)

    return bool(
        parsed.scheme and
        parsed.netloc
    )