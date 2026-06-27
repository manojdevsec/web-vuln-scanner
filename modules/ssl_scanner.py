import ssl
import socket
from urllib.parse import urlparse
from datetime import datetime


class SSLScanner:

    @classmethod
    def scan(cls, target_url):

        findings = []

        try:

            hostname = urlparse(
                target_url
            ).hostname

            context = ssl.create_default_context()

            with socket.create_connection(
                (hostname, 443),
                timeout=10
            ) as sock:

                with context.wrap_socket(
                    sock,
                    server_hostname=hostname
                ) as ssock:

                    cert = (
                        ssock.getpeercert()
                    )

                    protocol = (
                        ssock.version()
                    )

            # =================================
            # Certificate Expiry
            # =================================

            expiry = datetime.strptime(
                cert["notAfter"],
                "%b %d %H:%M:%S %Y %Z"
            )

            days_left = (
                expiry - datetime.utcnow()
            ).days

            if days_left < 30:

                findings.append(
                    {
                        "title":
                            "SSL Certificate Expiring Soon",

                        "severity":
                            "Medium",

                        "description":
                            f"Certificate expires in "
                            f"{days_left} days."
                    }
                )

            # =================================
            # Weak TLS Versions
            # =================================

            if protocol in [
                "TLSv1",
                "TLSv1.1"
            ]:

                findings.append(
                    {
                        "title":
                            "Weak TLS Version",

                        "severity":
                            "High",

                        "description":
                            f"Server supports "
                            f"{protocol}"
                    }
                )

            # =================================
            # Certificate Information
            # =================================

            findings.append(
                {
                    "title":
                        "SSL Certificate",

                    "severity":
                        "Info",

                    "description":
                        f"TLS Version: "
                        f"{protocol}"
                }
            )

        except Exception as ex:

            findings.append(
                {
                    "title":
                        "SSL Scan Error",

                    "severity":
                        "Info",

                    "description":
                        str(ex)
                }
            )

        return findings