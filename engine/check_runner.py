from checks.configuration.headers import (
    SecurityHeadersCheck
)

from checks.configuration.cors import (
    CORSCheck
)


class CheckRunner:

    def run(self, context):

        checks = [

            SecurityHeadersCheck(),

            CORSCheck()
        ]

        for check in checks:

            context = check.run(
                context
            )

        return context