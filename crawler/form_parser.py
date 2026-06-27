from bs4 import BeautifulSoup


class FormParser:

    @staticmethod
    def extract(html: str):

        forms_data = []

        soup = BeautifulSoup(
            html,
            "html.parser"
        )

        forms = soup.find_all("form")

        for form in forms:

            inputs = []

            for field in form.find_all("input"):

                inputs.append(
                    field.get("name")
                )

            forms_data.append(
                {
                    "action":
                    form.get("action"),

                    "method":
                    form.get("method", "GET"),

                    "inputs":
                    inputs
                }
            )

        return forms_data