"""
==========================================================
Audio Copilot 

aux_config.py

Modelo de configuração de um barramento Auxiliar.

Representa os parâmetros de um Aux utilizados pela
Soundcraft Ui24R.

Autor: Robson Sanches Silva
Projeto: Audio Copilot 
==========================================================
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class AuxConfig:
    """
    Representa a configuração de um barramento Aux.

    Este modelo é utilizado tanto para representar
    envios de monitor quanto outros barramentos
    auxiliares da mesa.
    """

    # ======================================================
    # Identificação
    # ======================================================

    number: int

    name: str

    # ======================================================
    # Estado
    # ======================================================

    enabled: bool = True

    mute: bool = False

    # ======================================================
    # Configuração
    # ======================================================

    level: float = 0.0

    pre_fader: bool = True

    stereo: bool = False

    # ======================================================
    # Monitoramento
    # ======================================================

    peak: float = -120.0

    # ======================================================
    # Utilidades
    # ======================================================

    @property
    def display_name(self) -> str:
        """
        Nome utilizado para exibição.
        """

        return f"AUX {self.number} - {self.name}"

    @property
    def has_signal(self) -> bool:
        """
        Indica se existe sinal no Aux.
        """

        return self.peak > -120.0

    @property
    def is_clipping(self) -> bool:
        """
        Indica se o Aux está clipando.
        """

        return self.peak >= 0.0

    @property
    def headroom(self) -> float:
        """
        Retorna o headroom disponível.
        """

        return abs(self.peak)

    def reset(self) -> None:
        """
        Restaura os valores padrão.
        """

        self.enabled = True
        self.mute = False
        self.level = 0.0
        self.pre_fader = True
        self.stereo = False
        self.peak = -120.0

    def to_dict(self) -> dict:
        """
        Converte o objeto para dicionário.
        """

        return {
            "number": self.number,
            "name": self.name,
            "enabled": self.enabled,
            "mute": self.mute,
            "level": self.level,
            "pre_fader": self.pre_fader,
            "stereo": self.stereo,
            "peak": self.peak,
        }

    @classmethod
    def from_dict(
        cls,
        data: dict,
    ) -> "AuxConfig":
        """
        Cria um AuxConfig a partir de um dicionário.
        """

        return cls(
            number=data["number"],
            name=data["name"],
            enabled=data.get("enabled", True),
            mute=data.get("mute", False),
            level=data.get("level", 0.0),
            pre_fader=data.get("pre_fader", True),
            stereo=data.get("stereo", False),
            peak=data.get("peak", -120.0),
        )


