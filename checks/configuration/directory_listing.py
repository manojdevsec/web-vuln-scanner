from checks.base_check import BaseCheck


class DirectoryListingCheck(
    BaseCheck
):

    def run(self, context):

        pages = (
            context.crawl_results
            .get("urls", [])
        )

        for page in pages:

            if "Index of /" in page:

                context.findings.append(
                    {
                        "title":
                        "Directory Listing",

                        "severity":
                        "Medium",

                        "description":
                        page
                    }
                )

        return context