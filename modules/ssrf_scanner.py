import requests
from urllib.parse import (
    urlparse,
    parse_qs,
    urlencode,
    urlunparse
)


class SSRFScanner:

    PAYLOAD = (
        "http://127.0.0.1"
    )

    PARAM_NAMES = [
        "url",
        "uri",
        "path",
        "redirect",
        "return",
        "next",
        "dest",
        "destination",
        "site",
        "feed",
        "image",
        "link"
    ]

    @classmethod
    def scan(cls, urls):

        findings = []

        for target in urls:

            try:

                parsed = urlparse(
                    target
                )

                params = parse_qs(
                    parsed.query
                )

                for param in params:

                    if (
                        param.lower()
                        not in cls.PARAM_NAMES
                    ):
                        continue

                    modified = params.copy()

                    modified[param] = [
                        cls.PAYLOAD
                    ]

                    new_query = urlencode(
                        modified,
                        doseq=True
                    )

                    test_url = (
                        urlunparse(
                            (
                                parsed.scheme,
                                parsed.netloc,
                                parsed.path,
                                parsed.params,
                                new_query,
                                parsed.fragment
                            )
                        )
                    )

                    response = (
                        requests.get(
                            test_url,
                            timeout=10,
                            allow_redirects=False
                        )
                    )

                    if (
                        response.status_code
                        in [200, 302]
                    ):

                        findings.append(
                            {
                                "title":
                                    "Potential SSRF",

                                "severity":
                                    "High",

                                "description":
                                    f"Parameter '{param}' may be SSRF-prone",

                                "url":
                                    test_url
                            }
                        )

            except Exception:
                pass

        return findings