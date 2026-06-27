import requests


class SwaggerScanner:

    PATHS = [

        "/swagger",

        "/swagger/",

        "/swagger-ui",

        "/swagger-ui.html",

        "/api-docs",

        "/v1/api-docs",

        "/swagger.json",

        "/openapi.json"
    ]

    @classmethod
    def scan(cls, target_url):

        findings = []

        target_url = target_url.rstrip("/")

        for path in cls.PATHS:

            try:

                url = target_url + path

                response = requests.get(
                    url,
                    timeout=8,
                    allow_redirects=True
                )

                if response.status_code == 200:

                    findings.append(
                        {
                            "title":
                                "Swagger/OpenAPI Found",

                            "severity":
                                "Medium",

                            "description":
                                f"Exposed API documentation: {url}",

                            "url":
                                url
                        }
                    )

            except Exception:
                pass

        return findings