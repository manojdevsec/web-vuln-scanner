from bs4 import BeautifulSoup


class JSParser:

    @staticmethod
    def extract(html):

        soup = BeautifulSoup(
            html,
            "html.parser"
        )

        scripts = []

        for tag in soup.find_all("script"):

            src = tag.get("src")

            if src:

                scripts.append(src)

        return scripts