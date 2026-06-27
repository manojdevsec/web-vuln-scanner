from checks.base_check import BaseCheck


class SecurityHeadersCheck(BaseCheck):

    REQUIRED_HEADERS = [

        "Content-Security-Policy",

        "Strict-Transport-Security",

        "X-Frame-Options",

        "X-Content-Type-Options"
    ]

    def run(self, context):

        headers = (
            context.fingerprint_results
            .get("raw_headers", {})
        )

        for header in self.REQUIRED_HEADERS:

            if header not in headers:

                context.findings.append(
                    {
                        "title":
                        f"Missing {header}",

                        "severity":
                        "Medium",

                        "description":
                        f"{header} header not found."
                    }
                )

        return context