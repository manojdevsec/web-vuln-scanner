import sys
from pathlib import Path

sys.path.append(
    str(Path(__file__).resolve().parent.parent)
)

from flask import Flask, render_template

from app.startup import bootstrap
from storage.finding_repository import FindingRepository




app = Flask(__name__)

container = bootstrap()

repo = FindingRepository(
    container.database.engine
)


@app.route("/")
def dashboard():

    findings = repo.get_all_findings()

    return render_template(
        "dashboard.html",
        findings=findings
    )


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )