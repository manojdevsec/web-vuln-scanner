import requests
from urllib.parse import (
    urlparse,
    parse_qs,
    urlencode,
    urlunparse
)


class OpenRedirectScanner:

    PAYLOAD = "https://evil.com"

    REDIRECT_PARAMS = [
        "next",
        "url",
        "redirect",
        "redirect_uri",
        "return",
        "returnUrl",
        "continue",
        "dest",
        "destination"
    ]

    @classmethod
    def scan(cls, urls):

        findings = []

        for url in urls:

            try:

                parsed = urlparse(url)

                params = parse_qs(
                    parsed.query
                )

                for param in cls.REDIRECT_PARAMS:

                    if param not in params:
                        continue

                    params[param] = [
                        cls.PAYLOAD
                    ]

                    new_query = urlencode(
                        params,
                        doseq=True
                    )

                    test_url = urlunparse(
                        (
                            parsed.scheme,
                            parsed.netloc,
                            parsed.path,
                            parsed.params,
                            new_query,
                            parsed.fragment
                        )
                    )

                    response = requests.get(
                        test_url,
                        allow_redirects=False,
                        timeout=5
                    )

                    location = (
                        response.headers.get(
                            "Location",
                            ""
                        )
                    )

                    if (
                        cls.PAYLOAD
                        in location
                    ):

                        findings.append(
                            {
                                "title":
                                    "Open Redirect",
                                "severity":
                                    "High",
                                "description":
                                    f"{test_url}"
                            }
                        )

            except Exception:
                pass

        return findings