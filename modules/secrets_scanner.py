import re
import requests


class SecretsScanner:

    PATTERNS = {
        "AWS Access Key":
            r"AKIA[0-9A-Z]{16}",

        "Google API Key":
            r"AIza[0-9A-Za-z\-_]{35}",

        "JWT Token":
            r"eyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+",

        "GitHub Token":
            r"ghp_[A-Za-z0-9]{36}",

        "Stripe Live Key":
            r"sk_live_[A-Za-z0-9]+",

        "Bearer Token":
            r"Bearer\s+[A-Za-z0-9\-_\.]+"
    }

    @classmethod
    def scan(cls, scripts):

        findings = []

        for script_url in scripts:

            try:

                response = requests.get(
                    script_url,
                    timeout=10
                )

                content = response.text

                for name, pattern in cls.PATTERNS.items():

                    matches = re.findall(
                        pattern,
                        content
                    )

                    if matches:

                        findings.append(
                            {
                                "title":
                                    "Secret Discovered",

                                "severity":
                                    "Critical",

                                "description":
                                    f"{name} found",

                                "url":
                                    script_url
                            }
                        )

            except Exception:
                pass

        return findings