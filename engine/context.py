from dataclasses import dataclass, field


@dataclass
class ScanContext:

    target_url: str

    crawl_results: dict = field(
        default_factory=dict
    )

    fingerprint_results: dict = field(
        default_factory=dict
    )

    findings: list = field(
        default_factory=list
    )