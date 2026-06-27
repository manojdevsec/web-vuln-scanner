from reportlab.platypus import (
SimpleDocTemplate,
Paragraph,
Spacer
)

from reportlab.lib.styles import (
getSampleStyleSheet
)

import os

class PDFReport:

@staticmethod
def generate(context):

    os.makedirs(
        "output/reports",
        exist_ok=True
    )

    pdf_path = (
        "output/reports/scan_report.pdf"
    )

    document = SimpleDocTemplate(
        pdf_path
    )

    styles = (
        getSampleStyleSheet()
    )

    content = []

    content.append(
        Paragraph(
            "PurpleShield Scan Report",
            styles["Title"]
        )
    )

    content.append(
        Spacer(1, 12)
    )

    content.append(
        Paragraph(
            f"Target: {context.target_url}",
            styles["Normal"]
        )
    )

    content.append(
        Spacer(1, 12)
    )

    findings = (
        context.findings
        or []
    )

    if not findings:

        content.append(
            Paragraph(
                "No findings detected.",
                styles["Normal"]
            )
        )

    else:

        for finding in findings:

            content.append(
                Paragraph(
                    f"<b>{finding.get('title')}</b>",
                    styles["Heading3"]
                )
            )

            content.append(
                Paragraph(
                    f"Severity: {finding.get('severity')}",
                    styles["Normal"]
                )
            )

            content.append(
                Paragraph(
                    finding.get(
                        "description",
                        ""
                    ),
                    styles["Normal"]
                )
            )

            if finding.get("url"):

                content.append(
                    Paragraph(
                        finding.get("url"),
                        styles["Normal"]
                    )
                )

            content.append(
                Spacer(1, 10)
            )

    document.build(
        content
    )

    print(
        f"[OK] PDF Report Saved: {pdf_path}"
    )