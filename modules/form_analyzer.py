class FormAnalyzer:

    @staticmethod
    def analyze(forms):

        findings = []

        for form in forms:

            method = (
                form.get("method")
                or ""
            ).lower()

            inputs = (
                form.get("inputs")
                or []
            )

            if method == "get":

                findings.append(
                    {
                        "title":
                            "GET Form Detected",

                        "severity":
                            "Low",

                        "description":
                            "Sensitive data may appear in URL parameters."
                    }
                )

            for field in inputs:

                field_name = str(field).lower()

                if field_name in [
                    "password",
                    "token",
                    "secret",
                    "otp"
                ]:

                    findings.append(
                        {
                            "title":
                                "Sensitive Field Found",

                            "severity":
                                "Info",

                            "description":
                                f"Field detected: {field}"
                        }
                    )

        return findings