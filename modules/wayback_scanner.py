import requests
import re
from urllib.parse import urlparse

class WaybackScanner:

    MAX_RESULTS = 20

    INVALID_PATTERNS = [
        "opacity",
        "style.",
        "document.",
        "javascript",
        "function(",
        "{",
        "}",
        "%",
        "\"",
        "'",
        "&&",
        "===",
        ",,"
    ]

    @classmethod
    def is_valid_url(cls, url):

        try:
            parsed = urlparse(url)

            if not parsed.scheme:
                return False

            if not parsed.netloc:
                return False

            path = parsed.path.lower()

            if len(path) > 200:
                return False

            for pattern in cls.INVALID_PATTERNS:
                if pattern.lower() in url.lower():
                    return False

            if re.search(
                r'[^a-zA-Z0-9/_\-.:?=&]',
                path
            ):
                return False

            return True

        except Exception:
            return False

    @classmethod
    def scan(cls, target_url):

        findings = []

        try:

            domain = (
                target_url
                .replace("https://", "")
                .replace("http://", "")
                .split("/")[0]
            )

            print(
                f"[DEBUG] Searching Wayback URLs for {domain}"
            )

            url = (
                "https://web.archive.org/cdx/search/cdx"
                f"?url=*.{domain}/*"
                "&output=json"
                "&fl=original"
                "&collapse=urlkey"
            )

            response = requests.get(
                url,
                timeout=30
            )

            if response.status_code != 200:
                return findings

            data = response.json()

            unique_urls = set()

            for row in data[1:]:

                if not row:
                    continue

                archived_url = row[0]

                if not cls.is_valid_url(
                    archived_url
                ):
                    continue

                unique_urls.add(
                    archived_url
                )

            interesting = []

            keywords = [
                "admin",
                "login",
                "portal",
                "dashboard",
                "api",
                "backup",
                "swagger",
                "graphql",
                "auth"
            ]

            for url in unique_urls:

                if any(
                    keyword in url.lower()
                    for keyword in keywords
                ):
                    interesting.append(url)

            if not interesting:
                interesting = list(unique_urls)

            for archived_url in (
                interesting[:cls.MAX_RESULTS]
            ):

                findings.append(
                    {
                        "title": "Historical Endpoint",
                        "severity": "Info",
                        "description": archived_url,
                        "url": archived_url
                    }
                )

        except Exception as ex:

            print(
                f"[!] Wayback Error: {ex}"
            )

        return findings