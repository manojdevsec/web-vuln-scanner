import requests


class DirectoryEnumerator:

    COMMON_PATHS = [

        "/admin",
        "/login",
        "/dashboard",
        "/backup",
        "/uploads",
        "/api",
        "/graphql",
        "/test",
        "/dev",
        "/staging",
        "/config",
        "/robots.txt",
        "/sitemap.xml"
    ]

    @classmethod
    def scan(cls, base_url):

        findings = []

        for path in cls.COMMON_PATHS:

            try:

                url = base_url.rstrip("/") + path

                response = requests.get(
                    url,
                    timeout=5,
                    allow_redirects=False
                )

                if response.status_code in [
                    200,
                    301,
                    302,
                    403
                ]:

                    findings.append({

                        "title":
                            "Interesting Endpoint",

                        "severity":
                            "Info",

                        "description":
                            f"{url} "
                            f"(HTTP {response.status_code})"
                    })

            except:
                pass

        return findings