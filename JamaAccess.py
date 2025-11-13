
from py_jama_rest_client.client import JamaClient
import sys, os

#  Ver 1.0 2025.6.29  Takahiro Takahahi @ASE

ver_str = "Ver 1.0"


class JamaAccess:
    def __init__(
        self,
        JAMA_URL: str,
        CREDENTIALS: tuple,
        USER_PASS: tuple,
        OAUTH_LOGIN: bool,

    ) -> None:

        if OAUTH_LOGIN:
            self.jama_client = JamaClient(JAMA_URL, credentials=CREDENTIALS, oauth=True,
                                    allowed_results_per_page=50)
        else:
            self.jama_client = JamaClient(JAMA_URL, credentials=USER_PASS,  oauth=False,
                                          allowed_results_per_page=50)

