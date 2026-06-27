from pathlib import Path


class HTMLReport:

    @staticmethod
    def generate(context):

        findings = context.findings

        html = f"""
<html>
<head>
<title>PurpleShield Report</title>

<style>

body {{
    font-family: Arial;
    margin: 40px;
}}

h1 {{
    color: purple;
}}

table {{
    border-collapse: collapse;
    width: 100%;
}}

th, td {{
    border: 1px solid #ddd;
    padding: 10px;
}}

th {{
    background: #6f42c1;
    color: white;
}}

</style>

</head>

<body>

<h1>PurpleShield Scan Report</h1>

<h3>Target:</h3>
<p>{context.target_url}</p>

<h3>Total Findings:</h3>
<p>{len(findings)}</p>

<table>

<tr>
<th>Title</th>
<th>Severity</th>
<th>Description</th>
<th>URL</th>
</tr>
"""

        for finding in findings:

            html += f"""
<tr>
<td>{finding.get('title','')}</td>
<td>{finding.get('severity','')}</td>
<td>{finding.get('description','')}</td>
<td>{finding.get('url','')}</td>
</tr>
"""

        html += """
</table>

</body>
</html>
"""

        Path(
            "output/reports"
        ).mkdir(
            parents=True,
            exist_ok=True
        )

        report_file = (
            "output/reports/"
            "report.html"
        )

        with open(
            report_file,
            "w",
            encoding="utf-8"
        ) as f:

            f.write(html)

        print(
            f"\n[OK] HTML Report Saved: "
            f"{report_file}"
        )