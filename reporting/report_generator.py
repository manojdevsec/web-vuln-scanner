import json
import os
from datetime import datetime


class ReportGenerator:

    @staticmethod
    def save(context):

        os.makedirs(
            "reports",
            exist_ok=True
        )

        timestamp = datetime.now().strftime(
            "%Y%m%d_%H%M%S"
        )

        txt_file = (
            f"reports/scan_{timestamp}.txt"
        )

        json_file = (
            f"reports/scan_{timestamp}.json"
        )

        # -------------------------
        # TXT Report
        # -------------------------

        with open(
            txt_file,
            "w",
            encoding="utf-8"
        ) as f:

            f.write(
                "WEB VULNERABILITY SCAN REPORT\n"
            )

            f.write("=" * 60 + "\n\n")

            f.write(
                f"Target: {context.target_url}\n\n"
            )

            f.write(
                "FINDINGS\n"
            )

            f.write("-" * 60 + "\n")

            for finding in context.findings:

                f.write(
                    f"[{finding['severity']}] "
                    f"{finding['title']}\n"
                )

                f.write(
                    f"{finding['description']}\n\n"
                )

        # -------------------------
        # JSON Report
        # -------------------------

        data = {
            "target_url":
            context.target_url,

            "crawl_results":
            context.crawl_results,

            "fingerprint_results":
            context.fingerprint_results,

            "findings":
            context.findings
        }

        with open(
            json_file,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                data,
                f,
                indent=4
            )

        return txt_file, json_file