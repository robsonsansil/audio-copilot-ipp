"""
Audio Copilot

Official Driver Plugin
Behringer

Behringer X32 Compact.
"""

from dataclasses import dataclass

from src.official_drivers.behringer.common.x32_base import (
    BehringerX32Base,
)
from src.official_drivers.behringer.models.console_info import (
    ConsoleInfo,
)


@dataclass(slots=True)
class BehringerX32Compact(BehringerX32Base):
    """
    Representa uma console Behringer X32 Compact.

    Esta implementação inicial disponibiliza apenas as
    informações básicas do equipamento. Futuramente serão
    adicionadas capacidades específicas deste modelo.
    """

    def __init__(
        self,
        console: ConsoleInfo,
    ) -> None:
        """
        Inicializa a console X32 Compact.
        """

        super().__init__(console=console)

    @property
    def product_name(self) -> str:
        """
        Nome comercial do produto.
        """

        return "Behringer X32 Compact"

    @property
    def model_code(self) -> str:
        """
        Código do modelo.
        """

        return "X32 Compact"

    def is_compatible(self) -> bool:
        """
        Verifica se a console pertence ao modelo
        X32 Compact.
        """

        return self.console.model.upper() == "X32 COMPACT"

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"model='{self.model}', "
            f"ip='{self.ip_address}', "
            f"online={self.online})"
        )
