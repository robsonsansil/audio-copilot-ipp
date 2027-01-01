"""
Audio Copilot

Gerenciamento de
reconexão do
Polling Engine.
"""

from __future__ import annotations

from datetime import (
    datetime,
    timedelta,
)


class PollingReconnect:
    """
    Responsável por
    controlar as
    tentativas de
    reconexão com o
    Console Adapter.
    """

    def __init__(
        self,
        max_attempts: int = 5,
        retry_interval: float = 2.0,
    ) -> None:
        """
        Inicializa o
        controlador de
        reconexão.
        """

        self._max_attempts = (
            max_attempts
        )

        self._retry_interval = (
            timedelta(
                seconds=retry_interval,
            )
        )

        self._attempts = 0

        self._last_attempt: (
            datetime | None
        ) = None

    @property
    def max_attempts(
        self,
    ) -> int:
        """
        Retorna o número
        máximo de
        tentativas.
        """

        return (
            self._max_attempts
        )

    @property
    def retry_interval(
        self,
    ) -> timedelta:
        """
        Retorna o
        intervalo entre
        tentativas.
        """

        return (
            self._retry_interval
        )

    @property
    def attempts(
        self,
    ) -> int:
        """
        Retorna a
        quantidade de
        tentativas
        realizadas.
        """

        return (
            self._attempts
        )

    @property
    def last_attempt(
        self,
    ) -> datetime | None:
        """
        Retorna a última
        tentativa de
        reconexão.
        """

        return (
            self._last_attempt
        )

    def register_attempt(
        self,
    ) -> None:
        """
        Registra uma
        tentativa de
        reconexão.
        """

        self._attempts += (
            1
        )

        self._last_attempt = (
            datetime.now()
        )

    def can_retry(
        self,
    ) -> bool:
        """
        Indica se uma
        nova tentativa
        pode ser
        realizada.
        """

        if (
            self._attempts
            >= self._max_attempts
        ):
            return False

        if (
            self._last_attempt
            is None
        ):
            return True

        return (
            datetime.now()
            - self._last_attempt
            >= self._retry_interval
        )

    def remaining_time(
        self,
    ) -> float:
        """
        Retorna o tempo
        restante para a
        próxima tentativa.
        """

        if (
            self._last_attempt
            is None
        ):
            return 0.0

        remaining = (
            self._retry_interval
            - (
                datetime.now()
                - self._last_attempt
            )
        )

        return max(
            0.0,
            remaining.total_seconds(),
        )

    def reset(
        self,
    ) -> None:
        """
        Reinicia o
        controlador de
        reconexão.
        """

        self._attempts = (
            0
        )

        self._last_attempt = (
            None
        )

