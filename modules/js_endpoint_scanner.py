import re
import requests


class JSEndpointScanner:

    ENDPOINT_PATTERNS = [

        r'["\'](/api/[^"\']+)["\']',

        r'["\'](/v1/[^"\']+)["\']',

        r'["\'](/v2/[^"\']+)["\']',

        r'["\'](/graphql[^"\']*)["\']',

        r'["\'](/auth/[^"\']+)["\']',

        r'https?://[^"\']+/api/[^"\']*'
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

                for pattern in cls.ENDPOINT_PATTERNS:

                    matches = re.findall(
                        pattern,
                        content,
                        re.IGNORECASE
                    )

                    for match in matches:

                        if match in discovered:
                            continue

                        discovered.add(match)

                        findings.append({

                            "title":
                            "JavaScript Endpoint Discovered",

                            "severity":
                            "Info",

                            "description":
                            f"Endpoint found in JS: {match}",

                            "url":
                            script_url
                        })

            except Exception:
                continue

        return findings