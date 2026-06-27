import re


class IDORScanner:

    @classmethod
    def scan(cls, urls):

        findings = []

        patterns = [

            r"/user/\d+",
            r"/profile/\d+",
            r"/account/\d+",
            r"/order/\d+",
            r"/invoice/\d+",
            r"id=\d+"
        ]

        for url in urls:

            try:

                for pattern in patterns:

                    if re.search(
                        pattern,
                        url,
                        re.I
                    ):

                        findings.append(
                            {
                                "title":
                                    "Potential IDOR Pattern",

                                "severity":
                                    "Medium",

                                "description":
                                    f"Numeric object reference found: {url}",

                                "url":
                                    url
                            }
                        )

                        break

            except Exception:
                pass

        return findings