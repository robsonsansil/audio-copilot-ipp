"""
==========================================================
Audio Copilot 

gate_config.py

Modelo de configuração do Gate.

Representa todos os parâmetros do Noise Gate
utilizados pela Soundcraft Ui24R.

Autor: Robson Sanches Silva
Projeto: Audio Copilot 
==========================================================
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class GateConfig:
    """
    Representa a configuração do Gate de um canal.
    """

    # ======================================================
    # Estado
    # ======================================================

    enabled: bool = False

    # ======================================================
    # Parâmetros
    # ======================================================

    threshold: float = -60.0

    attack: float = 5.0

    hold: float = 100.0

    release: float = 300.0

    depth: float = 80.0

    # ======================================================
    # Utilidades
    # ======================================================

    @property
    def is_open(self) -> bool:
        """
        Indica se o Gate está habilitado.
        """

        return self.enabled

    @property
    def is_closed(self) -> bool:
        """
        Indica se o Gate está desabilitado.
        """

        return not self.enabled

    def reset(self) -> None:
        """
        Restaura os valores padrão.
        """

        self.enabled = False
        self.threshold = -60.0
        self.attack = 5.0
        self.hold = 100.0
        self.release = 300.0
        self.depth = 80.0

    def to_dict(self) -> dict:
        """
        Converte o objeto para dicionário.
        """

        return {
            "enabled": self.enabled,
            "threshold": self.threshold,
            "attack": self.attack,
            "hold": self.hold,
            "release": self.release,
            "depth": self.depth,
        }

    @classmethod
    def from_dict(
        cls,
        data: dict,
    ) -> "GateConfig":
        """
        Cria um GateConfig a partir de um dicionário.
        """

        return cls(
            enabled=data.get("enabled", False),
            threshold=data.get("threshold", -60.0),
            attack=data.get("attack", 5.0),
            hold=data.get("hold", 100.0),
            release=data.get("release", 300.0),
            depth=data.get("depth", 80.0),
        )


