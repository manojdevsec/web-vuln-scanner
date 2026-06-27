class TechDetector:

    TECHNOLOGIES = {

        "wordpress": "WordPress",

        "wp-content": "WordPress",

        "drupal": "Drupal",

        "joomla": "Joomla",

        "react": "React",

        "angular": "Angular",

        "vue": "Vue.js"
    }

    @classmethod
    def detect(cls, html):

        html = html.lower()

        detected = []

        for pattern, name in (
            cls.TECHNOLOGIES.items()
        ):

            if pattern in html:

                detected.append(name)

        return list(set(detected))