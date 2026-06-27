class HeaderAnalyzer:

    @staticmethod
    def analyze(headers):

        findings = {}

        if "Server" in headers:
            findings["server"] = headers["Server"]

        if "X-Powered-By" in headers:
            findings["powered_by"] = (
                headers["X-Powered-By"]
            )

        return findings