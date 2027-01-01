"""
Audio Copilot

Controle de timeout
do Polling Engine.
"""

from __future__ import annotations

from datetime import (
    datetime,
    timedelta,
)


class PollingTimeout:
    """
    Controla o tempo
    máximo permitido
    para execução de
    um ciclo de
    polling.
    """

    def __init__(
        self,
        timeout_seconds: float = 2.0,
    ) -> None:
        """
        Inicializa o
        controlador de
        timeout.
        """

        self._timeout = timedelta(
            seconds=timeout_seconds,
        )

        self._started_at: (
            datetime | None
        ) = None

    @property
    def timeout(
        self,
    ) -> timedelta:
        """
        Retorna o tempo
        máximo permitido.
        """

        return self._timeout

    @property
    def started_at(
        self,
    ) -> datetime | None:
        """
        Retorna o instante
        de início do
        monitoramento do
        timeout.
        """

        return self._started_at

    def start(
        self,
    ) -> None:
        """
        Inicia a contagem
        do timeout.
        """

        self._started_at = (
            datetime.now()
        )

    def stop(
        self,
    ) -> None:
        """
        Finaliza a
        contagem do
        timeout.
        """

        self._started_at = (
            None
        )

    def reset(
        self,
    ) -> None:
        """
        Reinicia a
        contagem do
        timeout.
        """

        self.start()

    def is_running(
        self,
    ) -> bool:
        """
        Indica se o
        timeout está
        ativo.
        """

        return (
            self._started_at
            is not None
        )

    def elapsed_time(
        self,
    ) -> float:
        """
        Retorna o tempo
        decorrido em
        segundos.
        """

        if (
            self._started_at
            is None
        ):
            return 0.0

        return (
            datetime.now()
            - self._started_at
        ).total_seconds()

    def remaining_time(
        self,
    ) -> float:
        """
        Retorna o tempo
        restante para
        expirar.
        """

        remaining = (
            self._timeout.total_seconds()
            - self.elapsed_time()
        )

        return max(
            0.0,
            remaining,
        )

    def has_timed_out(
        self,
    ) -> bool:
        """
        Indica se o tempo
        máximo foi
        ultrapassado.
        """

        if (
            self._started_at
            is None
        ):
            return False

        return (
            datetime.now()
            - self._started_at
            >= self._timeout
        )

