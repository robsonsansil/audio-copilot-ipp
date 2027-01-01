"""
Audio Copilot

I-110.2 — PluginContract

Define o contrato base que deverá ser implementado por todos os
Console Driver Plugins suportados pelo Audio Copilot.

Nesta etapa (I-110.2), o contrato estabelece apenas a interface
pública que todos os plugins deverão seguir. Nenhuma comunicação
com consoles digitais é realizada.

O objetivo é garantir que todos os fabricantes e modelos possam ser
utilizados pela plataforma através de uma API única e padronizada.

Autor: Audio Copilot
"""

from __future__ import annotations

from abc import ABC, abstractmethod


class PluginContract(ABC):
    """
    Contrato base para todos os Console Driver Plugins.

    Todo plugin oficial ou desenvolvido pela comunidade deverá
    implementar esta interface.

    O Framework utilizará exclusivamente este contrato para
    interagir com qualquer console digital, independentemente do
    fabricante, modelo ou protocolo de comunicação.
    """

    @abstractmethod
    def connect(self) -> None:
        """
        Estabelece conexão com a console digital.

        Nesta etapa (I-110.2), apenas define o contrato da operação.
        """

    @abstractmethod
    def disconnect(self) -> None:
        """
        Encerra a conexão com a console digital.

        Nesta etapa (I-110.2), apenas define o contrato da operação.
        """

    @abstractmethod
    def execute(self, command: str) -> None:
        """
        Executa um comando na console digital.

        Args:
            command:
                Comando genérico fornecido pelo Console Driver
                Framework.

        Nesta etapa (I-110.2), apenas define o contrato da operação.
        """

    @abstractmethod
    def capabilities(self) -> dict[str, bool]:
        """
        Retorna as capacidades suportadas pelo plugin.

        Returns:
            Dicionário contendo os recursos suportados pelo driver.

        Nesta etapa (I-110.2), apenas define o contrato da operação.
        """

    @abstractmethod
    def information(self) -> dict[str, str]:
        """
        Retorna informações do plugin.

        Exemplos de informações futuras:

        - fabricante;
        - série;
        - modelo;
        - versão;
        - protocolo.

        Returns:
            Dicionário contendo informações do plugin.
        """

    @abstractmethod
    def health(self) -> bool:
        """
        Informa se o plugin encontra-se operacional.

        Returns:
            True caso o plugin esteja saudável.

        Nesta etapa (I-110.2), apenas define o contrato da operação.
        """

