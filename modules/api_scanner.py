import re
import requests


class APIScanner:

    API_PATTERNS = [

        r"/api/[A-Za-z0-9_\-/]+",

        r"/v1/[A-Za-z0-9_\-/]+",

        r"/v2/[A-Za-z0-9_\-/]+",

        r"/graphql",

        r"/rest/[A-Za-z0-9_\-/]+",

        r"/service/[A-Za-z0-9_\-/]+"
    ]

    @classmethod
    def scan(cls, scripts):

        findings = []

        discovered = set()

        for script_url in scripts:

            try:

                response = requests.get(
                    script_url,
                    timeout=10
                )

                content = response.text

                for pattern in cls.API_PATTERNS:

                    matches = re.findall(
                        pattern,
                        content
                    )

                    for match in matches:

                        if match in discovered:
                            continue

                        discovered.add(match)

                        findings.append(
                            {
                                "title":
                                    "API Endpoint Discovered",

                                "severity":
                                    "Info",

                                "description":
                                    f"API endpoint found: {match}",

                                "url":
                                    script_url
                            }
                        )

            except Exception:
                pass

        return findings