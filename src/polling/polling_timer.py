"""
Audio Copilot

Temporizador do
Polling Engine.
"""

from __future__ import annotations

from datetime import (
    datetime,
    timedelta,
)


class PollingTimer:
    """
    Controla o tempo
    entre os ciclos de
    polling.
    """

    def __init__(
        self,
        interval_seconds: float = 0.1,
    ) -> None:
        """
        Inicializa o
        temporizador.
        """

        self._interval = timedelta(
            seconds=interval_seconds,
        )

        self._last_execution: (
            datetime | None
        ) = None

    @property
    def interval(
        self,
    ) -> timedelta:
        """
        Retorna o
        intervalo entre
        execuções.
        """

        return self._interval

    @property
    def last_execution(
        self,
    ) -> datetime | None:
        """
        Retorna a última
        execução.
        """

        return self._last_execution

    def mark_execution(
        self,
    ) -> None:
        """
        Registra uma nova
        execução.
        """

        self._last_execution = (
            datetime.now()
        )

    def is_ready(
        self,
    ) -> bool:
        """
        Indica se já é
        possível executar
        um novo ciclo.
        """

        if (
            self._last_execution
            is None
        ):
            return True

        return (
            datetime.now()
            - self._last_execution
            >= self._interval
        )

    def remaining_time(
        self,
    ) -> float:
        """
        Retorna o tempo
        restante para a
        próxima execução.
        """

        if (
            self._last_execution
            is None
        ):
            return 0.0

        remaining = (
            self._interval
            - (
                datetime.now()
                - self._last_execution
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
        temporizador.
        """

        self._last_execution = (
            None
        )

