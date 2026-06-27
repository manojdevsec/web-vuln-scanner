import requests


class FingerprintEngine:

    def detect(self, url):

        result = {
            "headers": {},
            "raw_headers": {},
            "technologies": [],
            "cms": None,
            "framework": None,
            "waf": []
        }

        try:

            response = requests.get(
                url,
                timeout=10,
                allow_redirects=True
            )

            headers = dict(response.headers)

            result["raw_headers"] = headers

            server = headers.get(
                "Server",
                ""
            )

            if server:
                result["headers"]["server"] = (
                    server.lower()
                )

            html = response.text.lower()

            # Technology Detection

            if "angular" in html:
                result["technologies"].append(
                    "Angular"
                )

            if "react" in html:
                result["technologies"].append(
                    "React"
                )

            if "vue" in html:
                result["technologies"].append(
                    "Vue.js"
                )

            # CMS Detection

            if "wp-content" in html:
                result["cms"] = "WordPress"

            elif "drupal" in html:
                result["cms"] = "Drupal"

            elif "joomla" in html:
                result["cms"] = "Joomla"

            # WAF Detection

            cloudflare_headers = [
                "cf-ray",
                "cf-cache-status"
            ]

            for header in cloudflare_headers:

                if header in [
                    h.lower()
                    for h in headers.keys()
                ]:

                    result["waf"].append(
                        "Cloudflare"
                    )

                    break

        except Exception as ex:

            print(
                f"Fingerprint error: {ex}"
            )

        return result