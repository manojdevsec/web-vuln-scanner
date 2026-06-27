import requests

from network.session_manager import SessionManager
from network.header_builder import HeaderBuilder


class HttpClient:

    def __init__(self):

        self.session = (
            SessionManager()
            .get_session()
        )

    def get(self, url):

        return self.session.get(
            url,
            headers=
            HeaderBuilder.default_headers(),
            timeout=10
        )