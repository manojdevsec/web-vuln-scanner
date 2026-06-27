from app.startup import bootstrap
from storage.finding_repository import FindingRepository


container = bootstrap()

repo = FindingRepository(
    container.database.engine
)

findings = repo.get_all_findings()

print("=" * 60)
print("PURPLESHIELD DASHBOARD")
print("=" * 60)

print(
    f"Total Findings : {len(findings)}"
)

critical = len([
    f for f in findings
    if f["severity"] == "Critical"
])

high = len([
    f for f in findings
    if f["severity"] == "High"
])

medium = len([
    f for f in findings
    if f["severity"] == "Medium"
])

info = len([
    f for f in findings
    if f["severity"] == "Info"
])

print(
    f"Critical : {critical}"
)

print(
    f"High     : {high}"
)

print(
    f"Medium   : {medium}"
)

print(
    f"Info     : {info}"
)