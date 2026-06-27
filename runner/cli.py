from app.startup import bootstrap
from engine.context import ScanContext
from engine.workflow_engine import WorkflowEngine
from output.json_report import JSONReport
from output.csv_report import CSVReport


from reports.html_report import HTMLReport

from reports.pdf_report import (
    PDFReport
)

from reports.html_report import (
    HTMLReport
)



def print_report(result):

    print("\n" + "=" * 70)
    print("SCAN REPORT")
    print("=" * 70)

    print(f"\nTarget URL : {result.target_url}")

    print("\n[CRAWLER RESULTS]")
    print("-" * 70)

    print(
        f"URLs Found    : "
        f"{len(result.crawl_results.get('urls', []))}"
    )

    print(
        f"Forms Found   : "
        f"{len(result.crawl_results.get('forms', []))}"
    )

    print(
        f"Scripts Found : "
        f"{len(result.crawl_results.get('scripts', []))}"
    )

    print(
        f"APIs Found    : "
        f"{len(result.crawl_results.get('apis', []))}"
    )

    print("\n[FINGERPRINT RESULTS]")
    print("-" * 70)

    fp = result.fingerprint_results

    print(
        f"Technologies : "
        f"{', '.join(fp.get('technologies', [])) or 'None'}"
    )

    print(
        f"WAF : "
        f"{', '.join(fp.get('waf', [])) or 'None'}"
    )

    print(
        f"CMS : "
        f"{fp.get('cms') or 'Unknown'}"
    )

    print(
        f"Framework : "
        f"{fp.get('framework') or 'Unknown'}"
    )

    print("\n[VULNERABILITIES]")
    print("-" * 70)

    findings = result.findings

    if not findings:

        print("No findings detected")

    else:

        for i, finding in enumerate(
            findings,
            start=1
        ):

            print(
                f"\n[{i}] "
                f"{finding.get('title', 'Unknown Finding')}"
            )

            print(
                f"Severity    : "
                f"{finding.get('severity', 'Unknown')}"
            )

            print(
                f"Description : "
                f"{finding.get('description', 'N/A')}"
            )

            if finding.get("url"):

                print(
                    f"URL         : "
                    f"{finding.get('url')}"
                )

            if finding.get("remediation"):

                print(
                    f"Fix         : "
                    f"{finding.get('remediation')}"
                )

    print("\n" + "=" * 70)
    print("SCAN COMPLETED")
    print("=" * 70)


def main():

    container = bootstrap()

    container.logger.info(
        "PurpleShield started successfully"
    )

    print(
        f"\n{container.config.app_name} "
        f"v{container.config.app_version}"
    )

    print("\n" + "=" * 60)
    print("PURPLESHIELD WEB VULNERABILITY SCANNER")
    print("=" * 60)

    target_url = input(
        "\nEnter Target URL: "
    ).strip()

    if not target_url:

        print(
            "Target URL cannot be empty"
        )

        return

    context = ScanContext(
        target_url=target_url
    )

    result = WorkflowEngine().execute(
        context
    )
    # ==================================================
    # Generate Reports
    # ==================================================

    try:

        HTMLReport.generate(result)

        PDFReport.generate(result)

        JSONReport.generate(result)

        CSVReport.generate(result)

        print("\n[OK] HTML Report Saved")
        print("[OK] PDF Report Saved")
        print("[OK] JSON Report Saved")
        print("[OK] CSV Report Saved")

    except Exception as ex:

        print(
            f"\n[!] Report Generation Error: {ex}"
        )

    print_report(result)


if __name__ == "__main__":

    main()