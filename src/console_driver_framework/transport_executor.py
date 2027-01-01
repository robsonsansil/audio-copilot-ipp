"""
Audio Copilot

I-110.7 — TransportExecutor

Responsável por executar operações relacionadas ao Transport
utilizando o TransportManager.

Nesta etapa (I-110.7), o TransportExecutor apenas delega a operação
ao TransportManager.

Nenhuma conexão real é estabelecida, nenhum protocolo é utilizado
e nenhuma comunicação com equipamentos externos é realizada.

Autor: Audio Copilot
"""

from __future__ import annotations

from src.console_driver_framework.transport import Transport
from src.console_driver_framework.transport_manager import (
    TransportManager,
)
from src.console_driver_framework.transport_result import (
    TransportResult,
)


class TransportExecutor:
    """
    Executor responsável pelas operações do Transport.

    Responsabilidades
    -----------------
    - Receber uma instância de Transport.
    - Delegar a operação ao TransportManager.
    - Não abrir conexões reais.
    - Não acessar consoles digitais.
    - Não executar regras de negócio.
    """

    def __init__(
        self,
        transport_manager: TransportManager,
    ) -> None:
        """
        Inicializa o TransportExecutor.

        Args
        ----
        transport_manager:
            Gerenciador responsável pelas operações do Transport.
        """
        self._transport_manager = transport_manager

    def execute(
        self,
        transport: Transport,
    ) -> TransportResult:
        """
        Executa a operação do Transport.

        Nesta etapa (I-110.7), a execução consiste apenas em delegar
        a operação ao TransportManager.

        Args
        ----
        transport:
            Instância de Transport.

        Returns
        -------
        TransportResult
            Resultado da operação.
        """
        return self._transport_manager.initialize(transport)

    def __repr__(self) -> str:
        """
        Representação textual do TransportExecutor.
        """
        return (
            f"{self.__class__.__name__}"
            f"(manager="
            f"{self._transport_manager.__class__.__name__})"
        )
