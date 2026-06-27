class FrameworkDetector:

    @staticmethod
    def detect(html):

        html = html.lower()

        if "__next" in html:
            return "NextJS"

        if "ng-version" in html:
            return "Angular"

        if "react" in html:
            return "React"

        return None