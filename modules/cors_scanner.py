import requests


class CORSScanner:

    TEST_ORIGIN = "https://evil.com"

    @classmethod
    def scan(cls, target_url):

        findings = []

        try:

            response = requests.get(
                target_url,
                headers={
                    "Origin":
                    cls.TEST_ORIGIN
                },
                timeout=10
            )

            origin = response.headers.get(
                "Access-Control-Allow-Origin",
                ""
            )

            credentials = (
                response.headers.get(
                    "Access-Control-Allow-Credentials",
                    ""
                )
            )

            if origin == "*":

                findings.append(
                    {
                        "title":
                            "Wildcard CORS Policy",

                        "severity":
                            "High",

                        "description":
                            "Access-Control-Allow-Origin=*",

                        "url":
                            target_url
                    }
                )

            elif origin == cls.TEST_ORIGIN:

                findings.append(
                    {
                        "title":
                            "Origin Reflection Detected",

                        "severity":
                            "High",

                        "description":
                            "Origin reflected by server",

                        "url":
                            target_url
                    }
                )

            if (
                origin == cls.TEST_ORIGIN
                and
                credentials.lower() == "true"
            ):

                findings.append(
                    {
                        "title":
                            "Dangerous CORS Configuration",

                        "severity":
                            "Critical",

                        "description":
                            (
                                "Origin reflection "
                                "with credentials"
                            ),

                        "url":
                            target_url
                    }
                )

        except Exception:
            pass

        return findings