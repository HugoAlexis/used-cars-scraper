from typing import Any
import requests
import time
import random
from datetime import datetime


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
        timeout: float = 30,
        min_wait_time: float = 0,
        max_wait_time: float = 0
    ) -> None:
        if min_wait_time < 0 or max_wait_time < 0:
            raise ValueError('Wait times cannot be negative')

        if min_wait_time > max_wait_time:
            raise ValueError(
                'min_wait_time cannot be greater than max_wait_time'
            )

        self.timeout = timeout
        self.min_wait_time = min_wait_time
        self.max_wait_time = max_wait_time

        self.session = requests.Session()
        self.session.headers.update(self.DEFAULT_HEADERS)

        if headers:
            self.session.headers.update(headers)

        self.last_request = None

    def _wait(self) -> None:
        if self.max_wait_time <= 0 or self.last_request is None:
            return

        wait_time = random.uniform(
            self.min_wait_time,
            self.max_wait_time
        )

        elapsed = time.monotonic() - self.last_request
        remaining = wait_time - elapsed

        if remaining > 0:
            time.sleep(remaining)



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
        """Ejecuta una petición HTTP y valida su respuesta."""

        self._wait()
        kwargs.setdefault('timeout', self.timeout)

        try:
            response = self.session.request(
                method,
                url,
                **kwargs
            )
        finally:
            self.last_request = time.monotonic()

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