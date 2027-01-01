"""
safety_mode.py

Define os modos de operação suportados pelo Safety Engine.

O modo de operação determina o nível de autonomia permitido para a
execução de ações automáticas, garantindo que o sistema respeite o
perfil operacional configurado para cada instalação.

Esta enumeração é independente de fabricantes de consoles e poderá ser
utilizada por outros módulos da plataforma, como Decision Engine,
Action Engine e Monitoring.
"""

from __future__ import annotations

from enum import Enum


class SafetyMode(str, Enum):
    """
    Modos de operação do Safety Engine.
    """

    MONITORING = "monitoring"
    ASSISTED = "assisted"
    SENSITIVE = "sensitive"
    SEMIAUTOMATIC = "semiautomatic"
    AUTOMATIC = "automatic"

    @property
    def allows_automatic_actions(self) -> bool:
        """
        Indica se o modo permite a execução automática de ações.
        """
        return self in {
            SafetyMode.SEMIAUTOMATIC,
            SafetyMode.AUTOMATIC,
        }

    @property
    def requires_operator_confirmation(self) -> bool:
        """
        Indica se o modo exige confirmação do operador antes da execução.
        """
        return self in {
            SafetyMode.ASSISTED,
            SafetyMode.SENSITIVE,
        }

    @property
    def blocks_automatic_execution(self) -> bool:
        """
        Indica se o modo impede completamente a execução automática.
        """
        return self is SafetyMode.MONITORING

