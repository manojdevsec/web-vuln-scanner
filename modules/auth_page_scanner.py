class AuthPageScanner:

    AUTH_KEYWORDS = [
        "login",
        "signin",
        "sign-in",
        "auth",
        "authenticate",
        "portal",
        "account",
        "user",
        "member",
        "dashboard",
        "admin"
    ]

    @classmethod
    def scan(cls, urls):

        findings = []

        for url in urls:

            try:

                lower_url = url.lower()

                for keyword in cls.AUTH_KEYWORDS:

                    if keyword in lower_url:

                        findings.append(
                            {
                                "title":
                                    "Authentication Page Detected",

                                "severity":
                                    "Info",

                                "description":
                                    f"Potential auth page: {url}",

                                "url":
                                    url
                            }
                        )

                        break

            except Exception:
                pass

        return findings