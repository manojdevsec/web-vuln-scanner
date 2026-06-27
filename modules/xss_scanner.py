import requests
from urllib.parse import urlencode


class XSSScanner:

    TEST_PAYLOADS = [
        "<xss-test>",
        "\"xss-test",
        "'xss-test",
    ]

    @classmethod
    def scan(cls, target_url, forms):

        findings = []

        if not forms:
            return findings

        for form in forms:

            method = (
                form.get("method", "GET")
                .upper()
            )

            inputs = form.get(
                "inputs",
                []
            )

            if not inputs:
                continue

            for payload in cls.TEST_PAYLOADS:

                try:

                    data = {}

                    for field in inputs:

                        if field:
                            data[field] = payload

                    if method == "POST":

                        response = requests.post(
                            target_url,
                            data=data,
                            timeout=10,
                            allow_redirects=True
                        )

                    else:

                        response = requests.get(
                            target_url,
                            params=data,
                            timeout=10,
                            allow_redirects=True
                        )

                    if payload in response.text:

                        findings.append({

                            "title":
                                "Possible Reflected XSS",

                            "severity":
                                "High",

                            "description":
                                (
                                    f"User-controlled input "
                                    f"appears reflected in "
                                    f"the response. "
                                    f"Payload: {payload}"
                                )
                        })

                        break

                except requests.RequestException:
                    continue

                except Exception:
                    continue

        return findings