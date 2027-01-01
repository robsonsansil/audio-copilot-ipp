"""
==========================================================
Audio Copilot 

channel_config.py

Modelo de configuração de um canal da mesa de som.

Representa todos os parâmetros relevantes de um canal
utilizados pelos validadores do Audio Copilot .

Autor: Robson Sanches Silva
Projeto: Audio Copilot 
==========================================================
"""

from __future__ import annotations

from dataclasses import dataclass, field

from ai.models.aux_config import AuxConfig
from ai.models.compressor_config import CompressorConfig
from ai.models.fx_config import FXConfig
from ai.models.gate_config import GateConfig


@dataclass(slots=True)
class ChannelConfig:
    """
    Representa a configuração completa de um canal.

    Este modelo concentra todas as informações que podem
    ser utilizadas pelos validadores para analisar uma
    entrada da mesa Soundcraft Ui24R.
    """

    # ======================================================
    # Identificação
    # ======================================================

    number: int

    name: str

    input_type: str = ""

    source: str = ""

    # ======================================================
    # Estado do canal
    # ======================================================

    enabled: bool = True

    mute: bool = False

    solo: bool = False

    phantom: bool = False

    # ======================================================
    # Pré-amplificador
    # ======================================================

    gain: float = 0.0

    peak: float = -120.0

    # ======================================================
    # Filtros
    # ======================================================

    hpf_enabled: bool = False

    hpf_frequency: float = 0.0

    lpf_enabled: bool = False

    lpf_frequency: float = 0.0

    # ======================================================
    # Processadores
    # ======================================================

    gate: GateConfig = field(default_factory=GateConfig)

    compressor: CompressorConfig = field(
        default_factory=CompressorConfig
    )

    # ======================================================
    # Roteamento
    # ======================================================

    lr: bool = True

    groups: list[str] = field(default_factory=list)

    auxes: list[AuxConfig] = field(default_factory=list)

    fxs: list[FXConfig] = field(default_factory=list)

    # ======================================================
    # Utilidades
    # ======================================================

    @property
    def display_name(self) -> str:
        """
        Nome utilizado para exibição.
        """

        return f"CH {self.number:02d} - {self.name}"

    @property
    def has_signal(self) -> bool:
        """
        Indica se existe sinal no canal.
        """

        return self.peak > -120.0

    @property
    def is_clipping(self) -> bool:
        """
        Indica se o canal está clipando.
        """

        return self.peak >= 0.0

    @property
    def headroom(self) -> float:
        """
        Retorna o headroom disponível.

        Quanto falta para atingir 0 dBFS.
        """

        return abs(self.peak)

    def add_aux(
        self,
        aux: AuxConfig,
    ) -> None:
        """
        Adiciona um envio Aux.
        """

        self.auxes.append(aux)

    def add_fx(
        self,
        fx: FXConfig,
    ) -> None:
        """
        Adiciona um envio FX.
        """

        self.fxs.append(fx)

    def to_dict(self) -> dict:
        """
        Converte o objeto para dicionário.
        """

        return {
            "number": self.number,
            "name": self.name,
            "input_type": self.input_type,
            "source": self.source,
            "enabled": self.enabled,
            "mute": self.mute,
            "solo": self.solo,
            "phantom": self.phantom,
            "gain": self.gain,
            "peak": self.peak,
            "hpf_enabled": self.hpf_enabled,
            "hpf_frequency": self.hpf_frequency,
            "lpf_enabled": self.lpf_enabled,
            "lpf_frequency": self.lpf_frequency,
            "gate": self.gate,
            "compressor": self.compressor,
            "lr": self.lr,
            "groups": self.groups,
            "auxes": self.auxes,
            "fxs": self.fxs,
        }


