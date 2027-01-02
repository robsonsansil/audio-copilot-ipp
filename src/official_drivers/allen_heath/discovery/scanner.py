"""
Audio Copilot

Official Driver Plugin
Allen & Heath

Scanner.
"""

from __future__ import annotations

from .discovery_service import (
    AllenHeathDiscoveryService,
)


class Scanner:
    """
    Scanner responsável por iniciar o processo
    de descoberta de equipamentos Allen & Heath.
    """

    def __init__(self) -> None:
        """
        Inicializa o scanner.
        """
        self._service = AllenHeathDiscoveryService()

    @property
    def discovery_service(
        self,
    ) -> AllenHeathDiscoveryService:
        """
        Retorna o serviço de descoberta.
        """
        return self._service

    def scan(self):
        """
        Executa uma varredura na rede.

        Returns
        -------
        object
            Resultado retornado pelo serviço de
            descoberta.
        """
        return self._service.discover()


__all__ = [
    "Scanner",
]
