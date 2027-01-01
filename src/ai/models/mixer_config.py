"""
==========================================================
Audio Copilot 

mixer_config.py

Modelo da configuração completa da mesa de som.

Representa toda a configuração da Soundcraft Ui24R,
incluindo canais, auxiliares, efeitos e parâmetros
globais utilizados pelo sistema de validação.

Autor: Robson Sanches Silva
Projeto: Audio Copilot 
==========================================================
"""

from __future__ import annotations

from dataclasses import dataclass, field

from ai.models.channel_config import ChannelConfig
from ai.models.aux_config import AuxConfig
from ai.models.fx_config import FXConfig


@dataclass(slots=True)
class MixerConfig:
    """
    Representa a configuração completa da mesa.

    Este objeto será utilizado como entrada para o
    ValidatorService, permitindo que todos os
    validadores analisem a cena completa.
    """

    # ======================================================
    # Informações gerais
    # ======================================================

    name: str = "Untitled"

    sample_rate: int = 48000

    scene: str = ""

    # ======================================================
    # Estruturas da mesa
    # ======================================================

    channels: list[ChannelConfig] = field(
        default_factory=list
    )

    auxes: list[AuxConfig] = field(
        default_factory=list
    )

    fxs: list[FXConfig] = field(
        default_factory=list
    )

    # ======================================================
    # Main LR
    # ======================================================

    main_lr_enabled: bool = True

    main_lr_level: float = 0.0

    # ======================================================
    # Manipulação
    # ======================================================

    def add_channel(
        self,
        channel: ChannelConfig,
    ) -> None:
        """
        Adiciona um canal à mesa.
        """

        self.channels.append(channel)

    def add_aux(
        self,
        aux: AuxConfig,
    ) -> None:
        """
        Adiciona um barramento Aux.
        """

        self.auxes.append(aux)

    def add_fx(
        self,
        fx: FXConfig,
    ) -> None:
        """
        Adiciona um efeito.
        """

        self.fxs.append(fx)

    # ======================================================
    # Consultas
    # ======================================================

    @property
    def channel_count(self) -> int:
        """
        Quantidade de canais.
        """

        return len(self.channels)

    @property
    def aux_count(self) -> int:
        """
        Quantidade de auxiliares.
        """

        return len(self.auxes)

    @property
    def fx_count(self) -> int:
        """
        Quantidade de efeitos.
        """

        return len(self.fxs)

    def get_channel(
        self,
        number: int,
    ) -> ChannelConfig | None:
        """
        Retorna um canal pelo número.
        """

        for channel in self.channels:
            if channel.number == number:
                return channel

        return None

    def find_channel(
        self,
        name: str,
    ) -> ChannelConfig | None:
        """
        Procura um canal pelo nome.
        """

        value = name.strip().lower()

        for channel in self.channels:
            if channel.name.lower() == value:
                return channel

        return None

    # ======================================================
    # Utilidades
    # ======================================================

    def clear(self) -> None:
        """
        Remove todos os elementos da configuração.
        """

        self.channels.clear()
        self.auxes.clear()
        self.fxs.clear()

    def to_dict(self) -> dict:
        """
        Converte a configuração para dicionário.
        """

        return {
            "name": self.name,
            "sample_rate": self.sample_rate,
            "scene": self.scene,
            "main_lr_enabled": self.main_lr_enabled,
            "main_lr_level": self.main_lr_level,
            "channels": [
                channel.to_dict()
                for channel in self.channels
            ],
            "auxes": [
                aux.to_dict()
                for aux in self.auxes
            ],
            "fxs": [
                fx.to_dict()
                for fx in self.fxs
            ],
        }

    def __len__(self) -> int:
        """
        Permite utilizar len(mixer).
        """

        return self.channel_count

    def __iter__(self):
        """
        Permite iterar diretamente sobre os canais.
        """

        return iter(self.channels)


