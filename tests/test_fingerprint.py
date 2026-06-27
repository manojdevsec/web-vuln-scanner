import requests

from fingerprint.header_analyzer import (
    HeaderAnalyzer
)

from fingerprint.tech_detector import (
    TechDetector
)

from fingerprint.cms_detector import (
    CMSDetector
)

from fingerprint.framework_detector import (
    FrameworkDetector
)

from fingerprint.waf_detector import (
    WAFDetector
)


url = "https://example.com"

response = requests.get(url)

headers = response.headers

html = response.text

print("\n=== HEADERS ===")
print(
    HeaderAnalyzer.analyze(
        headers
    )
)

print("\n=== TECHNOLOGIES ===")
print(
    TechDetector.detect(
        html
    )
)

print("\n=== CMS ===")
print(
    CMSDetector.detect(
        html
    )
)

print("\n=== FRAMEWORK ===")
print(
    FrameworkDetector.detect(
        html
    )
)

print("\n=== WAF ===")
print(
    WAFDetector.detect(
        headers
    )
)