class HeaderAnalyzer:

    @staticmethod
    def analyze(headers):

        findings = []

        required_headers = [
            "Content-Security-Policy",
            "Strict-Transport-Security",
            "X-Frame-Options",
            "X-Content-Type-Options"
        ]

        for header in required_headers:

            if header not in headers:

                findings.append(
                    {
                        "title": f"Missing {header}",
                        "severity": "Medium",
                        "description": f"{header} header not found."
                    }
                )

        cors = headers.get(
            "Access-Control-Allow-Origin"
        )

        if cors == "*":

            findings.append(
                {
                    "title": "Wildcard CORS Policy",
                    "severity": "High",
                    "description": "Access-Control-Allow-Origin=*"
                }
            )

        return findings