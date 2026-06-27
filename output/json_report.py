import json
from pathlib import Path


class JSONReport:

    @staticmethod
    def generate(context):

        Path("output/reports").mkdir(
            parents=True,
            exist_ok=True
        )

        report = {
            "target": context.target_url,
            "findings": context.findings,
            "crawl_results": context.crawl_results,
            "fingerprint": context.fingerprint_results
        }

        with open(
            "output/reports/report.json",
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                report,
                f,
                indent=4
            )

        print(
            "[OK] JSON Report Saved"
        )