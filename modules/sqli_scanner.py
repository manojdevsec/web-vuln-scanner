import requests


class SQLiScanner:

    SQL_ERROR_PATTERNS = [

        "sql syntax",
        "mysql",
        "mysqli",
        "postgresql",
        "postgres",
        "sqlite",
        "oracle",
        "odbc",
        "database error",
        "sql error",
        "unclosed quotation mark",
        "syntax error"
    ]

    TEST_VALUES = [
        "test",
        "scanner-test",
        "12345"
    ]

    @classmethod
    def scan(cls, target_url, forms):

        findings = []

        if not forms:
            return findings

        for form in forms:

            method = (
                form.get("method", "GET")
                .upper()
            )

            inputs = form.get(
                "inputs",
                []
            )

            if not inputs:
                continue

            try:

                data = {}

                for field in inputs:

                    if field:
                        data[field] = (
                            cls.TEST_VALUES[0]
                        )

                if method == "POST":

                    response = requests.post(
                        target_url,
                        data=data,
                        timeout=10
                    )

                else:

                    response = requests.get(
                        target_url,
                        params=data,
                        timeout=10
                    )

                body = (
                    response.text.lower()
                )

                for pattern in (
                    cls.SQL_ERROR_PATTERNS
                ):

                    if pattern in body:

                        findings.append({

                            "title":
                                "Possible Database Error Exposure",

                            "severity":
                                "Medium",

                            "description":
                                (
                                    f"Response contains "
                                    f"database-related "
                                    f"error text: "
                                    f"{pattern}"
                                )
                        })

                        break

            except Exception:
                continue

        return findings