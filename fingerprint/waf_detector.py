class WAFDetector:

    SIGNATURES = {

        "cloudflare":
        "Cloudflare",

        "akamai":
        "Akamai",

        "imperva":
        "Imperva",

        "sucuri":
        "Sucuri"
    }

    @classmethod
    def detect(cls, headers):

        detected = []

        data = str(headers).lower()

        for pattern, name in (
            cls.SIGNATURES.items()
        ):

            if pattern in data:

                detected.append(name)

        return detected