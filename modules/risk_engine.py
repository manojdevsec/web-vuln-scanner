class RiskEngine:

    @staticmethod
    def calculate(findings):

        high = 0
        medium = 0
        low = 0

        for finding in findings:

            severity = (
                finding.get(
                    "severity",
                    ""
                ).lower()
            )

            if severity == "high":
                high += 1

            elif severity == "medium":
                medium += 1

            elif severity == "low":
                low += 1

        if high > 0:
            overall = "HIGH"

        elif medium > 2:
            overall = "MEDIUM"

        else:
            overall = "LOW"

        return {
            "high": high,
            "medium": medium,
            "low": low,
            "overall": overall
        }