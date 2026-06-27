import requests


class DirectoryScanner:

    COMMON_PATHS = [

        "/admin",
        "/login",
        "/dashboard",

        "/api",
        "/api/v1",

        "/uploads",
        "/images",

        "/backup",
        "/backups",

        "/dev",
        "/test",

        "/staging",

        "/portal",

        "/user",

        "/staff",

        "/assets"
    ]

    @classmethod
    def scan(cls, target_url):

        findings = []

        for path in cls.COMMON_PATHS:

            try:

                url = target_url.rstrip("/") + path

                response = requests.get(
                    url,
                    timeout=5,
                    allow_redirects=False
                )

                if response.status_code in [
                    200,
                    301,
                    302,
                    401,
                    403
                ]:

                    findings.append(
                        {
                            "title":
                            "Interesting Directory Found",

                            "severity":
                            "Info",

                            "description":
                            f"{path} returned HTTP {response.status_code}"
                        }
                    )

            except Exception:
                pass

        return findings