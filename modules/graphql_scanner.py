import requests


class GraphQLScanner:

    COMMON_ENDPOINTS = [

        "/graphql",

        "/api/graphql",

        "/graphiql",

        "/v1/graphql"
    ]

    @classmethod
    def scan(cls, target_url):

        findings = []

        target_url = target_url.rstrip("/")

        for endpoint in cls.COMMON_ENDPOINTS:

            try:

                url = target_url + endpoint

                response = requests.post(
                    url,
                    json={
                        "query":
                        "{__typename}"
                    },
                    timeout=8
                )

                if response.status_code in [
                    200,
                    400
                ]:

                    findings.append(
                        {
                            "title":
                                "GraphQL Endpoint Detected",

                            "severity":
                                "Medium",

                            "description":
                                f"GraphQL endpoint found: {url}",

                            "url":
                                url
                        }
                    )

            except Exception:
                pass

        return findings