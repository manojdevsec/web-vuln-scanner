import requests


class SensitiveFilesScanner:

    COMMON_FILES = [
        "/robots.txt",
        "/sitemap.xml",
        "/.env",
        "/.git/",
        "/backup.zip",
        "/backup.tar.gz",
        "/db.sql",
        "/database.sql",
        "/config.php",
        "/phpinfo.php",
        "/admin",
        "/login",
    ]

    HIGH_RISK = [
        "/.env",
        "/.git/",
        "/backup.zip",
        "/backup.tar.gz",
        "/db.sql",
        "/database.sql",
        "/config.php",
        "/phpinfo.php"
    ]

    @classmethod
    def scan(cls, target_url):

        findings = []

        target_url = target_url.rstrip("/")

        for path in cls.COMMON_FILES:

            try:

                url = target_url + path

                response = requests.get(
                    url,
                    timeout=5,
                    allow_redirects=False
                )

                if response.status_code == 200:

                    severity = (
                        "High"
                        if path in cls.HIGH_RISK
                        else "Info"
                    )

                    findings.append(
                        {
                            "title":
                                "Sensitive Resource Found",

                            "severity":
                                severity,

                            "description":
                                f"Accessible resource: {url}",

                            "url":
                                url
                        }
                    )

            except Exception:
                pass

        return findings