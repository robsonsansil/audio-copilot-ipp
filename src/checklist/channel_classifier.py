"""
Audio Copilot 
Channel Classifier

Responsável por identificar o tipo de um canal
a partir do seu nome.
"""

from __future__ import annotations

import re
import unicodedata

from checklist.channel_aliases import ChannelAliases
from checklist.channel_type import ChannelType


class ChannelClassifier:
    """
    Classifica um canal com base no seu nome.
    """

    @classmethod
    def classify(
        cls,
        name: str,
    ) -> ChannelType:
        """
        Classifica um canal pelo nome.
        """

        if not name:
            return ChannelType.UNKNOWN

        text = cls._normalize(name)

        # --------------------------------------------------
        # 1) Correspondência exata
        # --------------------------------------------------

        for channel_type, aliases in ChannelAliases.items():

            for alias in aliases:

                alias = cls._normalize(alias)

                if text == alias:
                    return channel_type

        # --------------------------------------------------
        # 2) Expressões (duas ou mais palavras)
        # --------------------------------------------------

        for channel_type, aliases in ChannelAliases.items():

            for alias in aliases:

                alias = cls._normalize(alias)

                if " " not in alias:
                    continue

                if alias in text:
                    return channel_type

        # --------------------------------------------------
        # 3) Palavra isolada
        # --------------------------------------------------

        words = set(re.findall(r"\w+", text))

        for channel_type, aliases in ChannelAliases.items():

            for alias in aliases:

                alias = cls._normalize(alias)

                if " " in alias:
                    continue

                if alias in words:
                    return channel_type

        return ChannelType.UNKNOWN

    @staticmethod
    def _normalize(text: str) -> str:
        """
        Remove acentos e converte para maiúsculas.
        """

        text = unicodedata.normalize(
            "NFD",
            text.upper(),
        )

        return "".join(
            c
            for c in text
            if unicodedata.category(c) != "Mn"
        )


