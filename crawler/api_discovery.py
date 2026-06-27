import re


class APIDiscovery:

    API_PATTERN = re.compile(
        r"/api/[A-Za-z0-9_/\-]+"
    )

    @classmethod
    def extract(cls, html):

        return list(
            set(
                cls.API_PATTERN.findall(
                    html
                )
            )
        )