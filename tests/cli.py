from engine.context import ScanContext
from engine.workflow_engine import WorkflowEngine


context = ScanContext(
    target_url="https://www.jainuniversity.ac.in"
)

result = WorkflowEngine().execute(context)


print("\n" + "=" * 70)
print("WEB VULNERABILITY SCAN REPORT")
print("=" * 70)

# ==================================================
# TARGET
# ==================================================

print("\n[ TARGET ]")
print("-" * 70)
print(result.target_url)

# ==================================================
# CRAWL SUMMARY
# ==================================================

crawl = result.crawl_results

print("\n[ CRAWL SUMMARY ]")
print("-" * 70)

print(f"URLs Found      : {len(crawl.get('urls', []))}")
print(f"Forms Found     : {len(crawl.get('forms', []))}")
print(f"Scripts Found   : {len(crawl.get('scripts', []))}")
print(f"APIs Found      : {len(crawl.get('apis', []))}")

# ==================================================
# SAMPLE URLS
# ==================================================

print("\n[ DISCOVERED URLS ]")
print("-" * 70)

for i, url in enumerate(crawl.get("urls", [])[:10], start=1):
    print(f"{i:02d}. {url}")

if len(crawl.get("urls", [])) > 10:
    print(
        f"... and {len(crawl['urls']) - 10} more URLs"
    )

# ==================================================
# FORMS
# ==================================================

print("\n[ FORMS ]")
print("-" * 70)

forms = crawl.get("forms", [])

if not forms:
    print("No forms discovered")
else:

    for idx, form in enumerate(forms, start=1):

        print(f"\nForm #{idx}")
        print(f"Method : {form.get('method')}")
        print(f"Action : {form.get('action')}")
        print(
            f"Inputs : {', '.join(form.get('inputs', []))}"
        )

# ==================================================
# JAVASCRIPT FILES
# ==================================================

print("\n[ JAVASCRIPT FILES ]")
print("-" * 70)

for script in crawl.get("scripts", [])[:10]:
    print(script)

if len(crawl.get("scripts", [])) > 10:
    print(
        f"... and {len(crawl['scripts']) - 10} more scripts"
    )

# ==================================================
# TECHNOLOGY FINGERPRINT
# ==================================================

fp = result.fingerprint_results

print("\n[ TECHNOLOGY FINGERPRINT ]")
print("-" * 70)

print(
    "Technologies :",
    ", ".join(fp.get("technologies", []))
    or "None"
)

print(
    "WAF          :",
    ", ".join(fp.get("waf", []))
    or "None"
)

print(
    "CMS          :",
    fp.get("cms") or "Unknown"
)

print(
    "Framework    :",
    fp.get("framework") or "Unknown"
)

# ==================================================
# SECURITY HEADERS
# ==================================================

print("\n[ SECURITY HEADERS ]")
print("-" * 70)

headers = fp.get(
    "raw_headers",
    {}
)

important_headers = [
    "Content-Security-Policy",
    "Strict-Transport-Security",
    "X-Frame-Options",
    "X-Content-Type-Options",
    "Access-Control-Allow-Origin"
]

for header in important_headers:

    value = headers.get(
        header,
        "NOT PRESENT"
    )

    print(f"{header:<35} {value}")

# ==================================================
# FINDINGS
# ==================================================

print("\n[ SECURITY FINDINGS ]")
print("-" * 70)

findings = result.findings

if not findings:
    print("No findings detected")

else:

    for idx, finding in enumerate(findings, start=1):

        print(f"\n[{idx}] {finding['title']}")
        print(
            f"Severity    : {finding['severity']}"
        )
        print(
            f"Description : {finding['description']}"
        )

# ==================================================
# FINAL SCORE
# ==================================================

critical = sum(
    1 for f in findings
    if f["severity"].lower() == "critical"
)

high = sum(
    1 for f in findings
    if f["severity"].lower() == "high"
)

medium = sum(
    1 for f in findings
    if f["severity"].lower() == "medium"
)

low = sum(
    1 for f in findings
    if f["severity"].lower() == "low"
)

print("\n[ RISK SUMMARY ]")
print("-" * 70)

print(f"Critical : {critical}")
print(f"High     : {high}")
print(f"Medium   : {medium}")
print(f"Low      : {low}")

print("\n" + "=" * 70)
print("SCAN COMPLETE")
print("=" * 70)