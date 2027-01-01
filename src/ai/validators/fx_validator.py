"""
==========================================================
Audio Copilot 

fx_validator.py

Validador de FX.

Responsável por identificar configurações
inadequadas relacionadas aos envios de efeitos
dos canais da mesa de som.

Autor: Robson Sanches Silva
Projeto: Audio Copilot 
==========================================================
"""

from __future__ import annotations

from ai.models.channel_config import ChannelConfig
from ai.models.validation_issue import ValidationIssue
from ai.validators.base_validator import BaseValidator


class FXValidator(BaseValidator):
    """
    Validador dos envios de FX.

    Analisa os envios de efeitos procurando
    configurações inadequadas que possam
    comprometer a inteligibilidade da mix.
    """

    # ======================================================
    # Limites recomendados
    # ======================================================

    FX_HIGH = 5.0

    FX_LOW = -60.0

    FX_CLIP = 0.0

    # ======================================================
    # Interface pública
    # ======================================================

    def validate(
        self,
        channel: ChannelConfig,
    ) -> list[ValidationIssue]:
        """
        Executa todas as validações de FX.
        """

        if not channel.enabled:
            return []

        issues: list[ValidationIssue] = []

        for fx in channel.fxs:

            issues.extend(
                self._check_level(channel, fx)
            )

            issues.extend(
                self._check_clipping(channel, fx)
            )

            issues.extend(
                self._check_mute(channel, fx)
            )

            issues.extend(
                self._check_monitor_send(channel, fx)
            )

        return issues

    # ======================================================
    # Nível
    # ======================================================

    def _check_level(
        self,
        channel: ChannelConfig,
        fx,
    ) -> list[ValidationIssue]:

        issues: list[ValidationIssue] = []

        level = fx.send_level

        # FX muito alto

        if level > self.FX_HIGH:

            issues.append(
                self.warning(
                    channel=channel.display_name,
                    parameter=f"{fx.name} Send",
                    value=level,
                    expected="≤ +5 dB",
                    problem="Envio de FX muito elevado.",
                    explanation=(
                        "Um envio excessivo pode reduzir a "
                        "clareza da voz ou instrumento."
                    ),
                    suggestion=(
                        "Reduza o nível de envio do efeito."
                    ),
                )
            )

        # FX praticamente desligado

        elif level < self.FX_LOW:

            issues.append(
                self.info(
                    channel=channel.display_name,
                    parameter=f"{fx.name} Send",
                    value=level,
                    expected=">-60 dB",
                    problem="Envio de FX muito baixo.",
                    explanation=(
                        "O efeito praticamente não será "
                        "percebido na mix."
                    ),
                    suggestion=(
                        "Confirme se este envio realmente "
                        "deve permanecer neste nível."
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
        fx,
    ) -> list[ValidationIssue]:

        if fx.send_level < self.FX_CLIP:
            return []

        return [
            self.error(
                channel=channel.display_name,
                parameter=f"{fx.name} Send",
                value=fx.send_level,
                expected="< 0 dB",
                problem="Envio de FX próximo do clipping.",
                explanation=(
                    "O nível elevado poderá provocar "
                    "saturação no processador de efeitos."
                ),
                suggestion=(
                    "Reduza o nível do envio."
                ),
            )
        ]

    # ======================================================
    # Mute
    # ======================================================

    def _check_mute(
        self,
        channel: ChannelConfig,
        fx,
    ) -> list[ValidationIssue]:

        if not fx.mute:
            return []

        return [
            self.info(
                channel=channel.display_name,
                parameter=fx.name,
                value="Mute",
                expected="Ativo",
                problem="Envio de FX em Mute.",
                explanation=(
                    "O efeito está silenciado para este canal."
                ),
                suggestion=(
                    "Verifique se o envio realmente deve "
                    "permanecer mutado."
                ),
            )
        ]

    # ======================================================
    # FX enviado para monitor
    # ======================================================

    def _check_monitor_send(
        self,
        channel: ChannelConfig,
        fx,
    ) -> list[ValidationIssue]:

        send_to_monitor = getattr(
            fx,
            "send_to_monitor",
            False,
        )

        if not send_to_monitor:
            return []

        return [
            self.warning(
                channel=channel.display_name,
                parameter=fx.name,
                value="Monitor",
                expected="Somente LR",
                problem="FX enviado para monitor.",
                explanation=(
                    "Em muitas aplicações ao vivo, enviar "
                    "reverb ou delay para os monitores pode "
                    "prejudicar a definição, aumentar o risco "
                    "de microfonia e dificultar a execução "
                    "dos músicos."
                ),
                suggestion=(
                    "Avalie remover o envio do efeito para "
                    "os monitores, mantendo-o apenas na mix "
                    "principal (LR)."
                ),
            )
        ]


