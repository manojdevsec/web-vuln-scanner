from checks.base_check import BaseCheck


class CORSCheck(BaseCheck):

    def run(self, context):

        headers = (
            context.fingerprint_results
            .get("raw_headers", {})
        )

        origin = headers.get(
            "Access-Control-Allow-Origin"
        )

        if origin == "*":

            context.findings.append(
                {
                    "title":
                    "Wildcard CORS Policy",

                    "severity":
                    "High",

                    "description":
                    "Access-Control-Allow-Origin=*"
                }
            )

        return context