"""
==========================================================
Audio Copilot 

compressor_config.py

Modelo de configuração do Compressor.

Representa todos os parâmetros do compressor
utilizados pela Soundcraft Ui24R.

Autor: Robson Sanches Silva
Projeto: Audio Copilot 
==========================================================
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class CompressorConfig:
    """
    Representa a configuração do Compressor
    de um canal.
    """

    # ======================================================
    # Estado
    # ======================================================

    enabled: bool = False

    # ======================================================
    # Parâmetros
    # ======================================================

    threshold: float = -20.0

    ratio: float = 2.0

    attack: float = 10.0

    release: float = 100.0

    makeup_gain: float = 0.0

    # ======================================================
    # Utilidades
    # ======================================================

    @property
    def is_enabled(self) -> bool:
        """
        Indica se o compressor está habilitado.
        """

        return self.enabled

    @property
    def is_disabled(self) -> bool:
        """
        Indica se o compressor está desabilitado.
        """

        return not self.enabled

    def reset(self) -> None:
        """
        Restaura os valores padrão.
        """

        self.enabled = False
        self.threshold = -20.0
        self.ratio = 2.0
        self.attack = 10.0
        self.release = 100.0
        self.makeup_gain = 0.0

    def to_dict(self) -> dict:
        """
        Converte o objeto para um dicionário.
        """

        return {
            "enabled": self.enabled,
            "threshold": self.threshold,
            "ratio": self.ratio,
            "attack": self.attack,
            "release": self.release,
            "makeup_gain": self.makeup_gain,
        }

    @classmethod
    def from_dict(
        cls,
        data: dict,
    ) -> "CompressorConfig":
        """
        Cria um CompressorConfig a partir
        de um dicionário.
        """

        return cls(
            enabled=data.get("enabled", False),
            threshold=data.get("threshold", -20.0),
            ratio=data.get("ratio", 2.0),
            attack=data.get("attack", 10.0),
            release=data.get("release", 100.0),
            makeup_gain=data.get("makeup_gain", 0.0),
        )


