"""
Audio Copilot IPP
Channel Aliases

Carrega os aliases utilizados para identificar
os tipos de canais.
"""

from __future__ import annotations

import json
from pathlib import Path

from checklist.channel_type import ChannelType


class ChannelAliases:
    """
    Registro de aliases dos tipos de canais.
    """

    _aliases: dict[ChannelType, list[str]] | None = None

    @classmethod
    def load(cls) -> None:
        """
        Carrega o arquivo de aliases.
        """

        if cls._aliases is not None:
            return

        file = (
            Path(__file__)
            .resolve()
            .parent.parent.parent
            / "config"
            / "aliases.json"
        )

        with file.open(
            "r",
            encoding="utf-8",
        ) as f:
            data = json.load(f)

        cls._aliases = {
            ChannelType[key]: value
            for key, value in data.items()
        }

    @classmethod
    def get(
        cls,
        channel_type: ChannelType,
    ) -> list[str]:
        """
        Retorna os aliases de um tipo de canal.
        """

        cls.load()

        return cls._aliases.get(
            channel_type,
            [],
        )

    @classmethod
    def items(
        cls,
    ) -> list[tuple[ChannelType, list[str]]]:
        """
        Retorna todos os aliases cadastrados.
        """

        cls.load()

        return list(cls._aliases.items())
