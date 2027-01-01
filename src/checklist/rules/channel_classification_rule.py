"""
Audio Copilot 
Channel Classification Rule

Responsável por identificar o tipo de cada canal
a partir do seu nome.
"""

from __future__ import annotations

from checklist.channel_classifier import ChannelClassifier
from checklist.rules.base_rule import BaseRule


class ChannelClassificationRule(BaseRule):
    """
    Identifica o tipo dos canais.
    """

    @property
    def name(self) -> str:
        return "Channel Classification"

    def validate(self) -> None:
        """
        Classifica todos os canais da mesa.
        """

        for channel in self.channels:

            if not channel.has_name:
                continue

            channel.type = ChannelClassifier.classify(
                channel.name
            )

            if channel.is_unknown:

                self.add_warning(
                    title="Canal não reconhecido",
                    description=(
                        f"{channel.label} não foi reconhecido."
                    ),
                    recommendation=(
                        "Cadastre esse nome em "
                        "config/aliases.json."
                    ),
                    channel=channel.index,
                )

        if (
            not self.result.has_errors
            and
            not self.result.has_warnings
        ):

            self.add_success(
                title="Classificação dos canais",
                description=(
                    "Todos os canais foram "
                    "classificados corretamente."
                ),
            )


