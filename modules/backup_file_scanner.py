import requests
from urllib.parse import urljoin


class BackupFileScanner:

    FILES = [

        "backup.zip",
        "backup.tar.gz",
        "website.zip",
        "site.zip",

        "db.sql",
        "database.sql",

        "backup.sql",

        "index.php.bak",
        "config.php.bak",

        "web.config.bak",

        ".env.bak",

        "backup.rar",

        "www.zip"
    ]

    @classmethod
    def scan(cls, target_url):

        findings = []

        for filename in cls.FILES:

            try:

                url = urljoin(
                    target_url,
                    filename
                )

                response = requests.get(
                    url,
                    timeout=5,
                    allow_redirects=True
                )

                if response.status_code == 200:

                    findings.append(
                        {
                            "title":
                                "Backup File Exposed",

                            "severity":
                                "Critical",

                            "description":
                                f"Accessible backup file: "
                                f"{filename}",

                            "url":
                                url
                        }
                    )

            except Exception:
                pass

        return findings