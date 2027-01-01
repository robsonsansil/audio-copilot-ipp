"""
Audio Copilot 
Channel Name Rule

Verifica se todos os canais possuem um nome.
"""

from __future__ import annotations

from checklist.rules.base_rule import BaseRule


class ChannelNameRule(BaseRule):
    """
    Valida se todos os canais possuem nome.
    """

    @property
    def name(self) -> str:
        return "Channel Name"

    def validate(self) -> None:
        """
        Verifica se todos os canais possuem nome.
        """

        channels = getattr(self.context, "channels", [])

        for channel in channels:

            if channel.has_name:
                continue

            self.add_error(
                title="Canal sem nome",
                description=(
                    f"O canal {channel.index:02d} não possui nome."
                ),
                recommendation=(
                    "Defina um nome para o canal."
                ),
                channel=channel.index,
            )

        if (
            not self.result.has_errors
            and
            not self.result.has_warnings
        ):
            self.add_success(
                title="Nomes dos canais",
                description=(
                    "Todos os canais possuem nome."
                ),
            )


