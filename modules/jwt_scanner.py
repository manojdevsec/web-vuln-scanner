import re
import requests


class JWTScanner:

    JWT_PATTERN = (
        r"eyJ[A-Za-z0-9_-]+\."
        r"[A-Za-z0-9_-]+\."
        r"[A-Za-z0-9_-]+"
    )

    @classmethod
    def scan(cls, scripts):

        findings = []

        for script_url in scripts:

            try:

                response = requests.get(
                    script_url,
                    timeout=10
                )

                matches = re.findall(
                    cls.JWT_PATTERN,
                    response.text
                )

                for token in matches:

                    findings.append(
                        {
                            "title":
                                "JWT Token Exposed",

                            "severity":
                                "High",

                            "description":
                                "JWT token found in JavaScript",

                            "url":
                                script_url
                        }
                    )

            except Exception:
                pass

        return findings