from urllib.parse import urlparse, urljoin


class URLManager:

    @staticmethod
    def normalize(base_url: str, link: str) -> str:
        return urljoin(base_url, link)

    @staticmethod
    def same_domain(base_url: str, target_url: str) -> bool:

        return (
            urlparse(base_url).netloc ==
            urlparse(target_url).netloc
        )