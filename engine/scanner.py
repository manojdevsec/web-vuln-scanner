from crawler.crawler import WebCrawler
from engine import context
from fingerprint.fingerprint import FingerprintEngine

from modules.backup_file_scanner import BackupFileScanner
from modules.cve_scanner import CVEScanner
from modules.directory_enum import DirectoryEnumerator
from modules.form_analyzer import FormAnalyzer
from modules.header_analyzer import HeaderAnalyzer
from modules.js_endpoint_scanner import JSEndpointScanner
from modules.open_redirect_scanner import OpenRedirectScanner
from modules.secrets_scanner import SecretsScanner
from modules.sensitive_files import SensitiveFilesScanner
from modules.sqli_scanner import SQLiScanner
from modules.ssl_scanner import SSLScanner
from modules.subdomain_scanner import SubdomainScanner
from modules.wayback_scanner import WaybackScanner
from modules.xss_scanner import XSSScanner
from modules.jwt_scanner import JWTScanner

from modules.ssrf_scanner import (
    SSRFScanner
)



from modules.cors_scanner import (
    CORSScanner
)


from modules.swagger_scanner import (
    SwaggerScanner
)


from modules.idor_scanner import (
    IDORScanner
)


from modules.graphql_scanner import (
    GraphQLScanner
)


from crawler.crawler import WebCrawler
from fingerprint.fingerprint import FingerprintEngine

from modules.backup_file_scanner import BackupFileScanner
from modules.cors_scanner import CORSScanner
from modules.cve_scanner import CVEScanner
from modules.directory_enum import DirectoryEnumerator
from modules.form_analyzer import FormAnalyzer
from modules.graphql_scanner import GraphQLScanner
from modules.header_analyzer import HeaderAnalyzer
from modules.idor_scanner import IDORScanner
from modules.js_endpoint_scanner import JSEndpointScanner
from modules.jwt_scanner import JWTScanner
from modules.open_redirect_scanner import OpenRedirectScanner
from modules.secrets_scanner import SecretsScanner
from modules.sensitive_files import SensitiveFilesScanner
from modules.sqli_scanner import SQLiScanner
from modules.ssl_scanner import SSLScanner
from modules.subdomain_scanner import SubdomainScanner
from modules.swagger_scanner import SwaggerScanner
from modules.tech_vuln_scanner import TechVulnScanner
from modules.auth_page_scanner import AuthPageScanner
from modules.wayback_scanner import WaybackScanner
from modules.xss_scanner import XSSScanner
from modules.api_scanner import APIScanner


class Scanner:
    def __init__(self):
        self.crawler = WebCrawler()
        self.fingerprint = FingerprintEngine()

    def run(self, context):
        print("\n" + "=" * 60)
        print("PURPLESHIELD WEB VULNERABILITY SCANNER")
        print("=" * 60)

        print(f"\nTarget URL : {context.target_url}")

        findings = []

        print("\n[+] Crawling target...")
        try:
            crawl_data = self.crawler.crawl(context.target_url)
            context.crawl_results = crawl_data

            print(f"[OK] URLs Found: {len(crawl_data.get('urls', []))}")
            print(f"[OK] Forms Found: {len(crawl_data.get('forms', []))}")
            print(f"[OK] Scripts Found: {len(crawl_data.get('scripts', []))}")
            print(f"[OK] APIs Found: {len(crawl_data.get('apis', []))}")
        except Exception as ex:
            print(f"[!] Crawl Error: {ex}")
            crawl_data = {"urls": [], "forms": [], "scripts": [], "apis": []}
            context.crawl_results = crawl_data

        print("\n[+] Fingerprinting target...")
        try:
            fingerprint_data = self.fingerprint.detect(context.target_url)
            context.fingerprint_results = fingerprint_data
            print("[OK] Fingerprinting completed")
        except Exception as ex:
            print(f"[!] Fingerprint Error: {ex}")
            fingerprint_data = {
                "headers": {},
                "raw_headers": {},
                "technologies": [],
                "cms": None,
                "framework": None,
                "waf": [],
            }
            context.fingerprint_results = fingerprint_data

        print("\n[+] Analyzing Technologies...")
        try:
            findings.extend(TechVulnScanner.scan(fingerprint_data))
        except Exception as ex:
            print(f"[!] Technology Analysis Error: {ex}")

        print("\n[+] Checking SSL/TLS...")
        try:
            findings.extend(SSLScanner.scan(context.target_url))
        except Exception as ex:
            print(f"[!] SSL Scan Error: {ex}")

        print("\n[+] Checking Technologies...")
        try:
            findings.extend(CVEScanner.scan(fingerprint_data))
        except Exception as ex:
            print(f"[!] CVE Scan Error: {ex}")

        print("\n[+] Checking CORS Configuration...")
        try:
            findings.extend(CORSScanner.scan(context.target_url))
        except Exception as ex:
            print(f"[!] CORS Scan Error: {ex}")

        print("\n[+] Analyzing Security Headers...")
        try:
            findings.extend(HeaderAnalyzer.analyze(fingerprint_data.get("raw_headers", {})))
        except Exception as ex:
            print(f"[!] Header Analysis Error: {ex}")

        print("\n[+] Analyzing Forms...")
        try:
            findings.extend(FormAnalyzer.analyze(crawl_data.get("forms", [])))
        except Exception as ex:
            print(f"[!] Form Analysis Error: {ex}")

        print("\n[+] Testing Forms for XSS...")
        try:
            findings.extend(XSSScanner.scan(context.target_url, crawl_data.get("forms", [])))
        except Exception as ex:
            print(f"[!] XSS Scan Error: {ex}")

        print("\n[+] Testing Forms for SQL Injection...")
        try:
            findings.extend(SQLiScanner.scan(context.target_url, crawl_data.get("forms", [])))
        except Exception as ex:
            print(f"[!] SQLi Scan Error: {ex}")

        print("\n[+] Testing Open Redirect...")
        try:
            urls = [context.target_url, *crawl_data.get("urls", [])]
            findings.extend(OpenRedirectScanner.scan(urls))
        except Exception as ex:
            print(f"[!] Open Redirect Error: {ex}")

        print("\n[+] Searching Sensitive Files...")
        try:
            findings.extend(SensitiveFilesScanner.scan(context.target_url))
        except Exception as ex:
            print(f"[!] Sensitive File Error: {ex}")

        print("\n[+] Searching Backup Files...")
        try:
            findings.extend(BackupFileScanner.scan(context.target_url))
        except Exception as ex:
            print(f"[!] Backup File Error: {ex}")

        print("\n[+] Enumerating Directories...")
        try:
            findings.extend(DirectoryEnumerator.scan(context.target_url))
        except Exception as ex:
            print(f"[!] Directory Enumeration Error: {ex}")

        print("\n[+] Discovering Subdomains...")
        try:
            findings.extend(SubdomainScanner.scan(context.target_url))
        except Exception as ex:
            print(f"[!] Subdomain Discovery Error: {ex}")

        print("\n[+] Discovering JS Endpoints...")
        try:
            js_findings = JSEndpointScanner.scan(crawl_data.get("scripts", []))
            findings.extend(js_findings)
            print(f"[OK] JS Endpoints Found: {len(js_findings)}")
        except Exception as ex:
            print(f"[!] JS Endpoint Error: {ex}")

        print("\n[+] Discovering API Endpoints...")
        try:
            api_findings = APIScanner.scan(crawl_data.get("scripts", []))
            findings.extend(api_findings)
            print(f"[OK] APIs Found: {len(api_findings)}")
        except Exception as ex:
            print(f"[!] API Discovery Error: {ex}")

        print("\n[+] Testing GraphQL Endpoints...")
        try:
            findings.extend(GraphQLScanner.scan(context.target_url))
        except Exception as ex:
            print(f"[!] GraphQL Error: {ex}")

        print("\n[+] Searching Swagger/OpenAPI...")
        try:
            findings.extend(SwaggerScanner.scan(context.target_url))
        except Exception as ex:
            print(f"[!] Swagger Error: {ex}")

        print("\n[+] Searching Secrets in JS...")
        try:
            findings.extend(SecretsScanner.scan(crawl_data.get("scripts", [])))
        except Exception as ex:
            print(f"[!] Secrets Scan Error: {ex}")

        print("\n[+] Searching JWT Tokens...")
        try:
            findings.extend(JWTScanner.scan(crawl_data.get("scripts", [])))
        except Exception as ex:
            print(f"[!] JWT Error: {ex}")

        print("\n[+] Discovering Historical URLs...")
        try:
            findings.extend(WaybackScanner.scan(context.target_url))
        except Exception as ex:
            print(f"[!] Wayback Error: {ex}")

        print("\n[+] Checking IDOR Patterns...")
        try:
            findings.extend(IDORScanner.scan(crawl_data.get("urls", [])))
        except Exception as ex:
            print(f"[!] IDOR Error: {ex}")

        print("\n[+] Discovering Authentication Pages...")
        try:
            findings.extend(AuthPageScanner.scan(crawl_data.get("urls", [])))
        except Exception as ex:
            print(f"[!] Authentication Discovery Error: {ex}")

        unique_findings = []
        seen = set()
        for finding in findings:
            key = (finding.get("title"), finding.get("url"), finding.get("severity"))
            if key not in seen:
                seen.add(key)
                unique_findings.append(finding)

        findings = unique_findings
        context.findings = findings


        critical = len([f for f in findings if f.get("severity") == "Critical"])
        high = len([f for f in findings if f.get("severity") == "High"])
        medium = len([f for f in findings if f.get("severity") == "Medium"])
        low = len([f for f in findings if f.get("severity") == "Low"])
        info = len([f for f in findings if f.get("severity") == "Info"])
                        
                        
    # ==========================================
    # Save Findings To Database
    # ==========================================


        print("\n" + "=" * 60)

        print("SCAN SUMMARY")

        print("=" * 60)

        print(f"URLs Found      : {len(crawl_data.get('urls', []))}")
        print(f"Forms Found     : {len(crawl_data.get('forms', []))}")
        print(f"Scripts Found   : {len(crawl_data.get('scripts', []))}")
        print(f"APIs Found      : {len(crawl_data.get('apis', []))}")
        print(f"Findings Found  : {len(findings)}")

        print("\n" + "=" * 60)
        print("RISK SUMMARY")
        print("=" * 60)
        print(f"Critical : {critical}")
        print(f"High     : {high}")
        print(f"Medium   : {medium}")
        print(f"Low      : {low}")
        print(f"Info     : {info}")

        print("\n" + "=" * 60)
        print("TECHNOLOGY SUMMARY")
        print("=" * 60)
        print(f"Technologies : {', '.join(fingerprint_data.get('technologies', [])) or 'None'}")
        print(f"WAF          : {', '.join(fingerprint_data.get('waf', [])) or 'None'}")
        print(f"CMS          : {fingerprint_data.get('cms') or 'Unknown'}")
        print(f"Framework    : {fingerprint_data.get('framework') or 'Unknown'}")
       
        if findings:
            print("\n" + "=" * 60)
            print("DETAILED FINDINGS")
            print("=" * 60)

            for index, finding in enumerate(findings, start=1):
                print("\n" + "-" * 60)
                print(f"[{index}] {finding.get('title', 'Finding')}")
                print(f"Severity    : {finding.get('severity', 'Unknown')}")
                print(f"Description : {finding.get('description', 'N/A')}")

                if finding.get("url"):
                    print(f"URL         : {finding.get('url')}")
        else:
            print("\n[OK] No Findings Detected")

        print("\n" + "=" * 60)
        print("SCAN COMPLETED")
        print("=" * 60)

        # ==========================================
        # Save Findings To Database
        # ==========================================

        from app.startup import bootstrap
        from storage.finding_repository import FindingRepository

        try:
            container = bootstrap()

            repository = FindingRepository(
                container.database.engine
            )

            for finding in findings:
                repository.save_finding(
                    title=finding.get("title", ""),
                    severity=finding.get("severity", ""),
                    description=finding.get("description", ""),
                    target_url=context.target_url
                )

            print(
                f"[OK] Saved {len(findings)} findings to database"
            )

        except Exception as ex:
            print(
                f"[!] Database Save Error: {ex}"
            )

        return context