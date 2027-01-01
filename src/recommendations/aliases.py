"""
Audio Copilot 
Recommendation Alias Registry

Responsável por carregar e consultar os aliases utilizados
na classificação automática dos canais.
"""

from __future__ import annotations

import json
import unicodedata
from pathlib import Path

from checklist.channel_type import ChannelType


class RecommendationAliasRegistry:
    """
    Registro de aliases dos tipos de canais.
    """

    _aliases: dict[ChannelType, list[str]] | None = None

    _default_file = (
        Path(__file__)
        .resolve()
        .parents[2]
        / "config"
        / "aliases.json"
    )

    @classmethod
    def load(
        cls,
        file: Path | None = None,
    ) -> None:
        """
        Carrega os aliases do arquivo JSON.
        """

        path = file or cls._default_file

        if not path.exists():
            cls._aliases = {}
            return

        with open(
            path,
            encoding="utf-8",
        ) as fp:

            data = json.load(fp)

        aliases: dict[ChannelType, list[str]] = {}

        for key, values in data.items():

            try:
                channel_type = ChannelType[key]
            except KeyError:
                continue

            aliases[channel_type] = [
                cls._normalize(value)
                for value in values
            ]

        cls._aliases = aliases

    @classmethod
    def reload(cls) -> None:
        """
        Recarrega os aliases.
        """

        cls.load()

    @classmethod
    def all(
        cls,
    ) -> dict[ChannelType, list[str]]:
        """
        Retorna todos os aliases.
        """

        if cls._aliases is None:
            cls.load()

        return cls._aliases.copy()

    @classmethod
    def aliases(
        cls,
        channel_type: ChannelType,
    ) -> list[str]:
        """
        Retorna os aliases de um tipo.
        """

        if cls._aliases is None:
            cls.load()

        return cls._aliases.get(
            channel_type,
            [],
        )

    @classmethod
    def classify(
        cls,
        name: str,
    ) -> ChannelType:
        """
        Identifica o tipo do canal pelo nome.
        """

        if not name:
            return ChannelType.UNKNOWN

        if cls._aliases is None:
            cls.load()

        text = cls._normalize(name)

        for channel_type, aliases in cls._aliases.items():

            for alias in aliases:

                if alias in text:
                    return channel_type

        return ChannelType.UNKNOWN

    @staticmethod
    def _normalize(
        text: str,
    ) -> str:
        """
        Remove acentos e converte para maiúsculas.
        """

        normalized = unicodedata.normalize(
            "NFD",
            text.upper(),
        )

        return "".join(
            char
            for char in normalized
            if unicodedata.category(char) != "Mn"
        )


