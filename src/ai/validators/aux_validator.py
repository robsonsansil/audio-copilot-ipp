"""
==========================================================
Audio Copilot 

aux_validator.py

Validador de Auxiliares.

Responsável por identificar configurações
inadequadas relacionadas aos envios Aux
dos canais da mesa de som.

Autor: Robson Sanches Silva
Projeto: Audio Copilot 
==========================================================
"""

from __future__ import annotations

from ai.models.channel_config import ChannelConfig
from ai.models.validation_issue import ValidationIssue
from ai.validators.base_validator import BaseValidator


class AuxValidator(BaseValidator):
    """
    Validador dos envios Aux.

    Analisa todos os envios auxiliares do canal,
    procurando níveis inadequados ou configurações
    inconsistentes.
    """

    # ======================================================
    # Limites recomendados
    # ======================================================

    LEVEL_HIGH = 5.0

    LEVEL_LOW = -60.0

    CLIP_LEVEL = 0.0

    # ======================================================
    # Interface pública
    # ======================================================

    def validate(
        self,
        channel: ChannelConfig,
    ) -> list[ValidationIssue]:
        """
        Executa todas as validações dos Auxiliares.
        """

        if not channel.enabled:
            return []

        issues: list[ValidationIssue] = []

        for aux in channel.auxes:

            issues.extend(
                self._check_level(channel, aux)
            )

            issues.extend(
                self._check_clipping(channel, aux)
            )

            issues.extend(
                self._check_mute(channel, aux)
            )

        return issues

    # ======================================================
    # Nível
    # ======================================================

    def _check_level(
        self,
        channel: ChannelConfig,
        aux,
    ) -> list[ValidationIssue]:

        issues: list[ValidationIssue] = []

        level = aux.level

        # Muito alto

        if level > self.LEVEL_HIGH:

            issues.append(
                self.warning(
                    channel=channel.display_name,
                    parameter=f"{aux.name} Level",
                    value=level,
                    expected="≤ +5 dB",
                    problem="Envio Aux muito elevado.",
                    explanation=(
                        "Um envio muito alto pode causar "
                        "desbalanceamento ou aumentar o risco "
                        "de microfonia no monitor."
                    ),
                    suggestion=(
                        "Reduza o nível do envio Aux."
                    ),
                )
            )

        # Muito baixo

        elif level < self.LEVEL_LOW:

            issues.append(
                self.info(
                    channel=channel.display_name,
                    parameter=f"{aux.name} Level",
                    value=level,
                    expected=">-60 dB",
                    problem="Envio Aux muito baixo.",
                    explanation=(
                        "O envio está praticamente inaudível."
                    ),
                    suggestion=(
                        "Verifique se este Aux realmente "
                        "deve permanecer com este nível."
                    ),
                )
            )

        return issues

    # ======================================================
    # Clipping
    # ======================================================

    def _check_clipping(
        self,
        channel: ChannelConfig,
        aux,
    ) -> list[ValidationIssue]:

        if aux.level < self.CLIP_LEVEL:
            return []

        return [
            self.error(
                channel=channel.display_name,
                parameter=f"{aux.name} Level",
                value=aux.level,
                expected="< 0 dB",
                problem="Auxiliar próximo do clipping.",
                explanation=(
                    "O envio pode provocar saturação "
                    "na mix auxiliar."
                ),
                suggestion=(
                    "Reduza o nível do envio Aux."
                ),
            )
        ]

    # ======================================================
    # Mute
    # ======================================================

    def _check_mute(
        self,
        channel: ChannelConfig,
        aux,
    ) -> list[ValidationIssue]:

        if not aux.mute:
            return []

        return [
            self.info(
                channel=channel.display_name,
                parameter=aux.name,
                value="Mute",
                expected="Ativo",
                problem="Auxiliar em Mute.",
                explanation=(
                    "O envio está silenciado."
                ),
                suggestion=(
                    "Confirme se o monitor realmente "
                    "deve permanecer mutado."
                ),
            )
        ]


