# test_conn.py

import requests

url = "https://www.jainuniversity.ac.in"

try:

    r = requests.get(
        url,
        timeout=10,
        headers={
            "User-Agent":
            "Mozilla/5.0"
        }
    )

    print("Status:", r.status_code)

except Exception as e:

    print("ERROR:", e)