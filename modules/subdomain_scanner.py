import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse


class SubdomainScanner:

    @classmethod
    def scan(cls, target_url):

        findings = []

        try:

            parsed = urlparse(target_url)
            hostname = parsed.netloc

            if hostname.startswith("www."):
                hostname = hostname[4:]

            print(
                f"[DEBUG] Searching subdomains for {hostname}"
            )

            crtsh_url = (
                f"https://crt.sh/?q=%25.{hostname}&output=json"
            )

            response = requests.get(
                crtsh_url,
                timeout=15
            )

            if response.status_code != 200:
                return findings

            data = response.json()

            discovered = set()

            for item in data:

                name = item.get(
                    "name_value",
                    ""
                )

                for sub in name.split("\n"):

                    sub = sub.strip().lower()

                    if (
                        hostname in sub
                        and "*" not in sub
                    ):
                        discovered.add(sub)

            for subdomain in sorted(discovered):

                findings.append(
                    {
                        "title":
                            "Subdomain Discovered",

                        "severity":
                            "Info",

                        "description":
                            f"Subdomain discovered: {subdomain}",

                        "url":
                            f"https://{subdomain}"
                    }
                )

            print(
                f"[OK] Found {len(discovered)} subdomains"
            )

        except Exception as ex:

            print(
                f"[!] Subdomain Error: {ex}"
            )

        return findings