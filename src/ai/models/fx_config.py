"""
==========================================================
Audio Copilot 

fx_config.py

Modelo de configuração de um processador de efeitos.

Representa os parâmetros de um FX utilizados pela
Soundcraft Ui24R.

Autor: Robson Sanches Silva
Projeto: Audio Copilot 
==========================================================
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class FXConfig:
    """
    Representa a configuração de um processador
    de efeitos da mesa.

    Este modelo será utilizado pelos validadores
    para analisar o uso de Reverb, Delay e demais
    efeitos disponíveis.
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

    send_level: float = 0.0

    return_level: float = 0.0

    # ======================================================
    # Roteamento
    # ======================================================

    send_to_monitor: bool = False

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

        return f"FX {self.number} - {self.name}"

    @property
    def has_signal(self) -> bool:
        """
        Indica se existe sinal no retorno do FX.
        """

        return self.peak > -120.0

    @property
    def is_clipping(self) -> bool:
        """
        Indica se o retorno do FX está clipando.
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
        self.send_level = 0.0
        self.return_level = 0.0
        self.send_to_monitor = False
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
            "send_level": self.send_level,
            "return_level": self.return_level,
            "send_to_monitor": self.send_to_monitor,
            "peak": self.peak,
        }

    @classmethod
    def from_dict(
        cls,
        data: dict,
    ) -> "FXConfig":
        """
        Cria um FXConfig a partir de um dicionário.
        """

        return cls(
            number=data["number"],
            name=data["name"],
            enabled=data.get("enabled", True),
            mute=data.get("mute", False),
            send_level=data.get("send_level", 0.0),
            return_level=data.get("return_level", 0.0),
            send_to_monitor=data.get(
                "send_to_monitor",
                False,
            ),
            peak=data.get("peak", -120.0),
        )


