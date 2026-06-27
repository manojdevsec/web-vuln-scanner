import requests

from bs4 import BeautifulSoup

from crawler.url_manager import URLManager
from crawler.form_parser import FormParser
from crawler.js_parser import JSParser
from crawler.api_discovery import APIDiscovery


class WebCrawler:

    def __init__(self):
        self.visited = set()

    def crawl(self, url):

        results = {
            "urls": [],
            "forms": [],
            "scripts": [],
            "apis": []
        }

        try:

            headers = {
                "User-Agent": (
                    "Mozilla/5.0 "
                    "(Windows NT 10.0; Win64; x64) "
                    "AppleWebKit/537.36 "
                    "(KHTML, like Gecko) "
                    "Chrome/125.0 Safari/537.36"
                )
            }

            session = requests.Session()

            response = session.get(
                url,
                headers=headers,
                timeout=(5, 10),   # connect timeout, read timeout
                allow_redirects=True
            )

            response.raise_for_status()

            html = response.text

            soup = BeautifulSoup(
                html,
                "html.parser"
            )

            urls = set()

            # -------------------------
            # Extract URLs
            # -------------------------

            for link in soup.find_all("a", href=True):

                href = link["href"].strip()

                if (
                    href.startswith("javascript:")
                    or href.startswith("mailto:")
                    or href.startswith("tel:")
                    or href.startswith("#")
                ):
                    continue

                try:

                    full_url = URLManager.normalize(
                        response.url,
                        href
                    )

                    full_url = full_url.split("#")[0]

                    if URLManager.same_domain(
                        response.url,
                        full_url
                    ):
                        urls.add(full_url)

                except Exception:
                    pass

            results["urls"] = sorted(list(urls))

            # -------------------------
            # Forms
            # -------------------------

            try:
                results["forms"] = FormParser.extract(
                    html
                )
            except Exception as ex:
                print(
                    f"Form parser error: {ex}"
                )

            # -------------------------
            # Scripts
            # -------------------------

            try:
                results["scripts"] = list(
                    set(
                        JSParser.extract(html)
                    )
                )
            except Exception as ex:
                print(
                    f"JS parser error: {ex}"
                )

            # -------------------------
            # APIs
            # -------------------------

            try:
                results["apis"] = list(
                    set(
                        APIDiscovery.extract(html)
                    )
                )
            except Exception as ex:
                print(
                    f"API discovery error: {ex}"
                )

        except requests.exceptions.Timeout:

            print(
                "Crawler timeout exceeded."
            )

        except requests.exceptions.ConnectionError as ex:

            print(
                f"Connection error: {ex}"
            )

        except requests.exceptions.RequestException as ex:

            print(
                f"HTTP error: {ex}"
            )

        except Exception as ex:

            print(
                f"Crawler error: {ex}"
            )

        return results