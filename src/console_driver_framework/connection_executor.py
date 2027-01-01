"""
Audio Copilot

I-110.5 — ConnectionExecutor

Responsável por executar operações relacionadas ao Connection Manager
utilizando o ConnectionManager.

Nesta etapa (I-110.5), o ConnectionExecutor apenas delega a operação
ao ConnectionManager.

Nenhuma conexão real é estabelecida, nenhum protocolo é utilizado
e nenhuma comunicação com equipamentos externos é realizada.

Autor: Audio Copilot
"""

from __future__ import annotations

from src.console_driver_framework.connection import Connection
from src.console_driver_framework.connection_manager import (
    ConnectionManager,
)
from src.console_driver_framework.connection_result import (
    ConnectionResult,
)


class ConnectionExecutor:
    """
    Executor responsável pelas operações do Connection Manager.

    Responsabilidades
    -----------------
    - Receber uma instância de Connection.
    - Delegar a operação ao ConnectionManager.
    - Não abrir conexões reais.
    - Não acessar consoles digitais.
    - Não executar regras de negócio.
    """

    def __init__(
        self,
        connection_manager: ConnectionManager,
    ) -> None:
        """
        Inicializa o ConnectionExecutor.

        Args
        ----
        connection_manager:
            Gerenciador responsável pelas operações das conexões.
        """
        self._connection_manager = connection_manager

    def execute(
        self,
        connection: Connection,
    ) -> ConnectionResult:
        """
        Executa a operação da Connection.

        Nesta etapa (I-110.5), a execução consiste apenas em delegar
        a operação ao ConnectionManager.

        Args
        ----
        connection:
            Instância de Connection.

        Returns
        -------
        ConnectionResult
            Resultado da operação.
        """
        return self._connection_manager.initialize(connection)

    def __repr__(self) -> str:
        """
        Representação textual do ConnectionExecutor.
        """
        return (
            f"{self.__class__.__name__}"
            f"(manager="
            f"{self._connection_manager.__class__.__name__})"
        )

