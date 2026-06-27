class CMSDetector:

    @staticmethod
    def detect(html):

        html = html.lower()

        if "wp-content" in html:
            return "WordPress"

        if "drupal-settings-json" in html:
            return "Drupal"

        if "joomla" in html:
            return "Joomla"

        return None