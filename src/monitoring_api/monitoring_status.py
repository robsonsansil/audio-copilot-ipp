"""
Estado da
Monitoring API.

I-100.10
"""

from dataclasses import (
    dataclass,
    field,
)
from datetime import (
    datetime,
)


@dataclass(slots=True)
class MonitoringStatus:
    """
    Representa o
    estado atual do
    Continuous
    Monitoring.
    """

    running: bool = False

    connected: bool = False

    synchronized: bool = False

    monitoring: bool = False

    message: str = ""

    updated_at: datetime = field(
        default_factory=datetime.now,
    )

    @property
    def is_running(
        self,
    ) -> bool:
        """
        Monitoramento
        em execução.
        """

        return (
            self.running
        )

    @property
    def is_connected(
        self,
    ) -> bool:
        """
        Console
        conectado.
        """

        return (
            self.connected
        )

    @property
    def is_synchronized(
        self,
    ) -> bool:
        """
        Console
        sincronizado.
        """

        return (
            self.synchronized
        )

    @property
    def is_monitoring(
        self,
    ) -> bool:
        """
        Monitoramento
        ativo.
        """

        return (
            self.monitoring
        )

    @property
    def is_ready(
        self,
    ) -> bool:
        """
        Sistema
        operacional.
        """

        return (
            self.running
            and self.connected
            and self.synchronized
            and self.monitoring
        )

    @property
    def is_offline(
        self,
    ) -> bool:
        """
        Sistema
        offline.
        """

        return (
            not self.connected
        )

    def start(
        self,
    ) -> None:
        """
        Inicia o
        monitoramento.
        """

        self.running = True

        self.monitoring = True

        self.updated_at = (
            datetime.now()
        )

    def stop(
        self,
    ) -> None:
        """
        Finaliza o
        monitoramento.
        """

        self.running = False

        self.monitoring = False

        self.updated_at = (
            datetime.now()
        )

    def connect(
        self,
    ) -> None:
        """
        Conecta ao
        Console.
        """

        self.connected = True

        self.updated_at = (
            datetime.now()
        )

    def disconnect(
        self,
    ) -> None:
        """
        Desconecta do
        Console.
        """

        self.connected = False

        self.synchronized = False

        self.updated_at = (
            datetime.now()
        )

    def synchronize(
        self,
    ) -> None:
        """
        Marca como
        sincronizado.
        """

        self.synchronized = True

        self.updated_at = (
            datetime.now()
        )

    def desynchronize(
        self,
    ) -> None:
        """
        Remove a
        sincronização.
        """

        self.synchronized = False

        self.updated_at = (
            datetime.now()
        )

    def clear(
        self,
    ) -> None:
        """
        Reinicia o
        estado.
        """

        self.running = False

        self.connected = False

        self.synchronized = False

        self.monitoring = False

        self.message = ""

        self.updated_at = (
            datetime.now()
        )

    def clone(
        self,
    ) -> "MonitoringStatus":
        """
        Retorna uma
        cópia do
        estado.
        """

        return MonitoringStatus(
            running=(
                self.running
            ),
            connected=(
                self.connected
            ),
            synchronized=(
                self.synchronized
            ),
            monitoring=(
                self.monitoring
            ),
            message=(
                self.message
            ),
            updated_at=(
                self.updated_at
            ),
        )

