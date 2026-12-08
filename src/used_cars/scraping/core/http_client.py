from typing import Any
import requests


class HTTPClient:
    """
    Cliente HTTP retilizable para realizar peticiones.
    """

    DEFAULT_HEADERS = {
        'User-Agent': (
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
            'AppleWebKit/537.36 (KHTML, like Gecko) '
            'Chrome/131.0.0.0 Safari/537.36'
        )
    }

    def __init__(
        self, 
        headers: dict[str, str] | None = None,
        timeout: float = 30
    ) -> None:
        self.timeout = timeout
        self.session = requests.Session()

        self.session.headers.update(
            self.DEFAULT_HEADERS
        )

        if headers:
            self.session.headers.update(headers)

    def get(
        self,
        url: str,
        **kwargs: Any
    ) -> requests.Response:
        """
        Realiza petición GET.
        """
        return self._request('GET', url, **kwargs)

    def post(
        self,
        url: str,
        **kwargs: Any
    ) -> requests.Response:
        """
        Realiza una petición POST.
        """
        return self._request('POST', url, **kwargs)

    def _request(
        self,
        method: str,
        url: str,
        **kwargs: Any
    ) -> requests.Response:
        """
        Ejecuta una petición HTTP y valida su respuesta.
        """
        kwargs.setdefault('timeout', self.timeout)

        response = self.session.request(
            method,
            url,
            **kwargs
        )

        response.raise_for_status()
        return response

    def close(self) -> None:
        """
        Cierra la sesión HTTP.
        """
        self.session.close()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.close()