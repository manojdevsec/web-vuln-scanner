from app.startup import bootstrap

from engine.context import ScanContext
from engine.workflow_engine import WorkflowEngine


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
            "\n[-] Target URL cannot be empty."
        )
        return

    context = ScanContext(
        target_url=target_url
    )

    print("\nStarting scan...\n")

    result = WorkflowEngine().execute(
        context
    )

    print("\n" + "=" * 60)
    print("SCAN SUMMARY")
    print("=" * 60)

    print(
        f"\nTarget URL : {result.target_url}"
    )

    print(
        f"URLs Found : "
        f"{len(result.crawl_results.get('urls', []))}"
    )

    print(
        f"Forms Found: "
        f"{len(result.crawl_results.get('forms', []))}"
    )

    print(
        f"Scripts    : "
        f"{len(result.crawl_results.get('scripts', []))}"
    )

    print(
        f"APIs Found : "
        f"{len(result.crawl_results.get('apis', []))}"
    )

    print("\nTECHNOLOGIES")

    technologies = (
        result.fingerprint_results.get(
            "technologies",
            []
        )
    )

    if technologies:

        for tech in technologies:
            print(f"  [+] {tech}")

    else:
        print("  None")

    print("\nWAF")

    wafs = (
        result.fingerprint_results.get(
            "waf",
            []
        )
    )

    if wafs:

        for waf in wafs:
            print(f"  [+] {waf}")

    else:
        print("  None")

    print("\nFINDINGS")

    if not result.findings:

        print(
            "  No findings detected."
        )

    else:

        for index, finding in enumerate(
            result.findings,
            start=1
        ):

            print(
                f"\n[{index}] "
                f"{finding['title']}"
            )

            print(
                f"Severity    : "
                f"{finding['severity']}"
            )

            print(
                f"Description : "
                f"{finding['description']}"
            )


if __name__ == "__main__":
    main()