 import requests


class RobotsParser:

    @staticmethod
    def parse(base_url):

        robots_url = (
            base_url.rstrip("/")
            + "/robots.txt"
        )

        discovered = []

        try:

            response = requests.get(
                robots_url,
                timeout=5
            )

            if response.status_code == 200:

                for line in response.text.splitlines():

                    if line.startswith(
                        "Disallow:"
                    ):

                        path = (
                            line.split(":")[1]
                            .strip()
                        )

                        discovered.append(
                            path
                        )

        except Exception:
            pass

        return discovered