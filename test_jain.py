import requests

try:

    r = requests.get(
        "https://www.jainuniversity.ac.in",
        timeout=10,
        headers={
            "User-Agent":
            "Mozilla/5.0"
        }
    )

    print("STATUS:", r.status_code)

except Exception as e:

    print("ERROR:", e)