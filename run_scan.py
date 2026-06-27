from engine.context import ScanContext
from engine.workflow_engine import WorkflowEngine

from reporting.report_generator import (
    ReportGenerator
)


def main():

    print("\n" + "=" * 60)
    print("PURPLESHIELD WEB VULNERABILITY SCANNER")
    print("=" * 60)

    target = input(
        "\nEnter Target URL : "
    ).strip()

    if not target.startswith(
        ("http://", "https://")
    ):
        target = (
            "https://" + target
        )

    context = ScanContext(
        target_url=target
    )

    result = (
        WorkflowEngine()
        .execute(context)
    )

    print("\n")
    print("=" * 60)
    print("SCAN RESULTS")
    print("=" * 60)

    print(
        f"\nTarget : "
        f"{result.target_url}"
    )

    print(
        f"URLs Found : "
        f"{len(result.crawl_results.get('urls', []))}"
    )

    print(
        f"Forms Found : "
        f"{len(result.crawl_results.get('forms', []))}"
    )

    print(
        f"Scripts Found : "
        f"{len(result.crawl_results.get('scripts', []))}"
    )

    print(
        f"Findings : "
        f"{len(result.findings)}"
    )

    print("\nSECURITY FINDINGS")
    print("-" * 60)

    for finding in result.findings:

        print(
            f"[{finding['severity']}] "
            f"{finding['title']}"
        )

    txt_report, json_report = (
        ReportGenerator.save(
            result
        )
    )

    print("\n")
    print("=" * 60)

    print(
        f"TXT Report Saved  : "
        f"{txt_report}"
    )

    print(
        f"JSON Report Saved : "
        f"{json_report}"
    )

    print("=" * 60)


if __name__ == "__main__":
    main()