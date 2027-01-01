"""
==========================================================
Audio Copilot 

routing_validator.py

Validador de Routing.

Responsável por identificar problemas de roteamento
dos canais da mesa de som.

Autor: Robson Sanches Silva
Projeto: Audio Copilot 
==========================================================
"""

from __future__ import annotations

from ai.models.channel_config import ChannelConfig
from ai.models.validation_issue import ValidationIssue
from ai.validators.base_validator import BaseValidator


class RoutingValidator(BaseValidator):
    """
    Validador de Routing.

    Analisa o roteamento dos canais para LR,
    Grupos, Auxiliares e Retornos de FX.
    """

    # ======================================================
    # Interface pública
    # ======================================================

    def validate(
        self,
        channel: ChannelConfig,
    ) -> list[ValidationIssue]:
        """
        Executa todas as validações de Routing.
        """

        if not channel.enabled:
            return []

        issues: list[ValidationIssue] = []

        issues.extend(
            self._check_main_lr(channel)
        )

        issues.extend(
            self._check_without_destination(channel)
        )

        issues.extend(
            self._check_fx_return(channel)
        )

        issues.extend(
            self._check_aux_without_lr(channel)
        )

        issues.extend(
            self._check_invalid_groups(channel)
        )

        return issues

    # ======================================================
    # LR
    # ======================================================

    def _check_main_lr(
        self,
        channel: ChannelConfig,
    ) -> list[ValidationIssue]:

        if channel.lr:
            return []

        return [
            self.warning(
                channel=channel.display_name,
                parameter="LR",
                value=False,
                expected=True,
                problem="Canal sem envio para LR.",
                explanation=(
                    "O canal está habilitado, porém não será "
                    "enviado ao mix principal."
                ),
                suggestion=(
                    "Verifique se o canal realmente deve ficar "
                    "fora do LR."
                ),
            )
        ]

    # ======================================================
    # Sem destino
    # ======================================================

    def _check_without_destination(
        self,
        channel: ChannelConfig,
    ) -> list[ValidationIssue]:

        has_aux = len(channel.auxes) > 0
        has_group = len(channel.groups) > 0
        has_lr = channel.lr

        if has_lr or has_aux or has_group:
            return []

        return [
            self.error(
                channel=channel.display_name,
                problem="Canal sem qualquer roteamento.",
                explanation=(
                    "O canal não está sendo enviado para "
                    "nenhuma saída."
                ),
                suggestion=(
                    "Configure ao menos um destino para o canal."
                ),
            )
        ]

    # ======================================================
    # Retorno FX
    # ======================================================

    def _check_fx_return(
        self,
        channel: ChannelConfig,
    ) -> list[ValidationIssue]:

        if not channel.name.upper().startswith("FX"):
            return []

        if channel.lr:
            return []

        return [
            self.error(
                channel=channel.display_name,
                parameter="LR",
                value=False,
                expected=True,
                problem="Retorno de FX sem LR.",
                explanation=(
                    "O retorno do efeito não chegará ao PA."
                ),
                suggestion=(
                    "Habilite o envio do retorno de FX para LR."
                ),
            )
        ]

    # ======================================================
    # Aux sem LR
    # ======================================================

    def _check_aux_without_lr(
        self,
        channel: ChannelConfig,
    ) -> list[ValidationIssue]:

        if channel.lr:
            return []

        if not channel.auxes:
            return []

        return [
            self.info(
                channel=channel.display_name,
                problem="Canal enviado apenas para Aux.",
                explanation=(
                    "O canal não participa da mix principal."
                ),
                suggestion=(
                    "Confirme se o canal é destinado apenas "
                    "ao monitor ou gravação."
                ),
            )
        ]

    # ======================================================
    # Grupos
    # ======================================================

    def _check_invalid_groups(
        self,
        channel: ChannelConfig,
    ) -> list[ValidationIssue]:

        issues: list[ValidationIssue] = []

        valid_groups = {
            "GROUP1",
            "GROUP2",
            "GROUP3",
            "GROUP4",
            "GROUP5",
            "GROUP6",
            "GROUP7",
            "GROUP8",
        }

        for group in channel.groups:

            if group.upper() in valid_groups:
                continue

            issues.append(
                self.warning(
                    channel=channel.display_name,
                    parameter="Group",
                    value=group,
                    expected="GROUP1 ... GROUP8",
                    problem="Grupo desconhecido.",
                    explanation=(
                        "Foi encontrado um grupo não reconhecido."
                    ),
                    suggestion=(
                        "Verifique a configuração de roteamento."
                    ),
                )
            )

        return issues


