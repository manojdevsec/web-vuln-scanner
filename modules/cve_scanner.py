import requests


class CVEScanner:

    @classmethod
    def scan(cls, fingerprint_data):

        findings = []

        technologies = fingerprint_data.get(
            "technologies",
            []
        )

        for tech in technologies:

            try:

                # Example CVE lookup placeholder
                # Later you can integrate NVD API

                if tech.lower() == "angular":

                    findings.append(
                        {
                            "title":
                                "Technology Detected",

                            "severity":
                                "Info",

                            "description":
                                "Angular detected. Check for known CVEs and outdated versions.",

                            "url":
                                None
                        }
                    )

                elif tech.lower() == "wordpress":

                    findings.append(
                        {
                            "title":
                                "CMS Detected",

                            "severity":
                                "Medium",

                            "description":
                                "WordPress detected. Version enumeration recommended.",

                            "url":
                                None
                        }
                    )

            except Exception:
                pass

        return findings