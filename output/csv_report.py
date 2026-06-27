import csv
from pathlib import Path


class CSVReport:

    @staticmethod
    def generate(context):

        Path("output/reports").mkdir(
            parents=True,
            exist_ok=True
        )

        with open(
            "output/reports/report.csv",
            "w",
            newline="",
            encoding="utf-8"
        ) as f:

            writer = csv.writer(f)

            writer.writerow([
                "Title",
                "Severity",
                "Description",
                "URL"
            ])

            for finding in context.findings:

                writer.writerow([
                    finding.get("title"),
                    finding.get("severity"),
                    finding.get("description"),
                    finding.get("url", "")
                ])

        print(
            "[OK] CSV Report Saved"
        )