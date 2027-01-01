"""
Audio Copilot 

Leitor do estado
do console.
"""

from console.console import (
    Console,
)
from routing.audio_bus_repository import (
    AudioBusRepository,
)


class ConsoleStateReader:
    """
    Responsável por obter
    o estado atual do
    console de áudio.

    Nesta Sprint o leitor
    ainda não realiza
    comunicação com o
    equipamento.

    Sua função é definir
    a interface pública que
    será utilizada pelas
    próximas Sprints.
    """

    def read(
        self,
        console: Console,
    ) -> AudioBusRepository:
        """
        Lê o estado atual
        dos barramentos
        do console.

        Nesta Sprint retorna
        um repositório vazio.
        """

        _ = console

        return (
            AudioBusRepository()
        )

    def refresh(
        self,
        console: Console,
    ) -> AudioBusRepository:
        """
        Atualiza a leitura
        do estado atual do
        console.

        Atualmente equivale
        à leitura inicial.
        """

        return self.read(
            console,
        )

    def supports_live_read(
        self,
        console: Console,
    ) -> bool:
        """
        Informa se o console
        suporta leitura em
        tempo real.

        Nesta Sprint o recurso
        ainda não está
        disponível.
        """

        _ = console

        return False

    def supports_snapshot(
        self,
        console: Console,
    ) -> bool:
        """
        Verifica se o console
        suporta leitura por
        Snapshot.

        O resultado é baseado
        nas capacidades do
        console.
        """

        return (
            console.capabilities
            .supports_snapshot
        )

    def supports_websocket(
        self,
        console: Console,
    ) -> bool:
        """
        Verifica se o console
        suporta comunicação
        via WebSocket.
        """

        return (
            console.capabilities
            .supports_websocket
        )

    def supports_remote_control(
        self,
        console: Console,
    ) -> bool:
        """
        Verifica se o console
        permite controle
        remoto.
        """

        return (
            console.capabilities
            .supports_remote_control
        )

