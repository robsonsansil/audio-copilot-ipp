"""
Audio Copilot

Official Driver Plugin
Midas

M32R console.
"""

from dataclasses import dataclass

from src.official_drivers.midas.common.m32_base import (
    M32Base,
)


@dataclass(slots=True)
class M32R(M32Base):
    """
    Representa uma console Midas M32R.

    Nesta implementação inicial a classe apenas especializa
    a classe base da família M32. Futuramente será integrada
    ao Console Driver Framework para oferecer suporte
    completo às funcionalidades específicas da M32R,
    incluindo gerenciamento de canais, barramentos,
    roteamento, efeitos, monitoramento e execução de
    comandos OSC.
    """

    def product_name(self) -> str:
        """
        Retorna o nome comercial da console.
        """

        return "M32R"

    def supports_dca(self) -> bool:
        """
        Indica se a console suporta grupos DCA.
        """

        return True

    def supports_matrix(self) -> bool:
        """
        Indica se a console suporta matrizes.
        """

        return True

    def supports_effects(self) -> bool:
        """
        Indica se a console suporta racks de efeitos.
        """

        return True

    def supports_automix(self) -> bool:
        """
        Indica se a console suporta Automix.
        """

        return True

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"model='{self.console.model}', "
            f"ip='{self.console.ip_address}', "
            f"online={self.console.online})"
        )
