"""
Audio Copilot

I-110.4 — LoaderExecutor

Responsável por executar operações relacionadas ao Plugin Loader
utilizando o LoaderManager.

Nesta etapa (I-110.4), o LoaderExecutor apenas delega a operação
ao LoaderManager.

Nenhum plugin é carregado dinamicamente, nenhuma console é
descoberta e nenhuma conexão externa é estabelecida.

Autor: Audio Copilot
"""

from __future__ import annotations

from src.console_driver_framework.loader import Loader
from src.console_driver_framework.loader_manager import (
    LoaderManager,
)
from src.console_driver_framework.loader_result import (
    LoaderResult,
)


class LoaderExecutor:
    """
    Executor responsável pelas operações do Plugin Loader.

    Responsabilidades
    -----------------
    - Receber uma instância de Loader.
    - Delegar a operação ao LoaderManager.
    - Não carregar plugins dinamicamente.
    - Não acessar consoles digitais.
    - Não executar regras de negócio.
    """

    def __init__(
        self,
        loader_manager: LoaderManager,
    ) -> None:
        """
        Inicializa o LoaderExecutor.

        Args
        ----
        loader_manager:
            Gerenciador responsável pelas operações do
            Plugin Loader.
        """
        self._loader_manager = loader_manager

    def execute(
        self,
        loader: Loader,
    ) -> LoaderResult:
        """
        Executa a operação do Plugin Loader.

        Nesta etapa (I-110.4), a execução consiste apenas em delegar
        a operação ao LoaderManager.

        Args
        ----
        loader:
            Instância de Loader.

        Returns
        -------
        LoaderResult
            Resultado da operação.
        """
        return self._loader_manager.initialize(loader)

    def __repr__(self) -> str:
        """
        Representação textual do LoaderExecutor.
        """
        return (
            f"{self.__class__.__name__}"
            f"(manager="
            f"{self._loader_manager.__class__.__name__})"
        )

