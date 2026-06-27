class TechVulnScanner:

    @classmethod
    def scan(cls, fingerprint_data):

        findings = []

        technologies = [
            t.lower()
            for t in fingerprint_data.get(
                "technologies",
                []
            )
        ]

        # WordPress

        if "wordpress" in technologies:

            findings.append(
                {
                    "title":
                        "WordPress Detected",

                    "severity":
                        "Info",

                    "description":
                        "Check WP plugins/themes for CVEs."
                }
            )

        # Drupal

        if "drupal" in technologies:

            findings.append(
                {
                    "title":
                        "Drupal Detected",

                    "severity":
                        "Info",

                    "description":
                        "Review Drupal security advisories."
                }
            )

        # Laravel

        if "laravel" in technologies:

            findings.append(
                {
                    "title":
                        "Laravel Detected",

                    "severity":
                        "Info",

                    "description":
                        "Check Laravel version exposure."
                }
            )

        # Angular

        if "angular" in technologies:

            findings.append(
                {
                    "title":
                        "Angular Application",

                    "severity":
                        "Info",

                    "description":
                        "Client-side framework detected."
                }
            )

        return findings