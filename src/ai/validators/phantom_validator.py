"""
==========================================================
Audio Copilot 

phantom_validator.py

Validador de Phantom Power.

Responsável por identificar configurações
inadequadas relacionadas ao Phantom Power
dos canais da mesa de som.

Autor: Robson Sanches Silva
Projeto: Audio Copilot 
==========================================================
"""

from __future__ import annotations

from ai.models.channel_config import ChannelConfig
from ai.models.validation_issue import ValidationIssue
from ai.validators.base_validator import BaseValidator


class PhantomValidator(BaseValidator):
    """
    Validador de Phantom Power.

    Analisa a utilização do Phantom Power
    de acordo com o equipamento conectado
    ao canal.
    """

    # ======================================================
    # Equipamentos conhecidos
    # ======================================================

    DYNAMIC_MICS = {
        "SM58",
        "BETA58",
        "E835",
        "DINAMICO",
        "MIC DINAMICO",
    }

    CONDENSER_MICS = {
        "CONDENSADOR",
        "MIC CONDENSADOR",
    }

    ACTIVE_DI = {
        "DI ATIVO",
    }

    PASSIVE_DI = {
        "DI PASSIVO",
    }

    # ======================================================
    # Interface pública
    # ======================================================

    def validate(
        self,
        channel: ChannelConfig,
    ) -> list[ValidationIssue]:
        """
        Executa todas as validações de Phantom.

        Parameters
        ----------
        channel:
            Canal a ser analisado.

        Returns
        -------
        list[ValidationIssue]
        """

        if not channel.enabled:
            return []

        issues: list[ValidationIssue] = []

        issues.extend(
            self._check_dynamic_microphone(channel)
        )

        issues.extend(
            self._check_condenser_microphone(channel)
        )

        issues.extend(
            self._check_active_di(channel)
        )

        issues.extend(
            self._check_passive_di(channel)
        )

        return issues

    # ======================================================
    # Microfones dinâmicos
    # ======================================================

    def _check_dynamic_microphone(
        self,
        channel: ChannelConfig,
    ) -> list[ValidationIssue]:

        equipment = channel.input_type.upper()

        if equipment not in self.DYNAMIC_MICS:
            return []

        if not channel.phantom:
            return []

        return [
            self.warning(
                channel=channel.display_name,
                parameter="Phantom Power",
                value="Ligado",
                expected="Desligado",
                problem="Phantom ligado em microfone dinâmico.",
                explanation=(
                    "Microfones dinâmicos normalmente "
                    "não necessitam de Phantom Power."
                ),
                suggestion=(
                    "Desative o Phantom Power "
                    "para este canal."
                ),
            )
        ]

    # ======================================================
    # Microfones condensadores
    # ======================================================

    def _check_condenser_microphone(
        self,
        channel: ChannelConfig,
    ) -> list[ValidationIssue]:

        equipment = channel.input_type.upper()

        if equipment not in self.CONDENSER_MICS:
            return []

        if channel.phantom:
            return []

        return [
            self.error(
                channel=channel.display_name,
                parameter="Phantom Power",
                value="Desligado",
                expected="Ligado",
                problem="Phantom desligado em microfone condensador.",
                explanation=(
                    "Microfones condensadores "
                    "necessitam de alimentação Phantom."
                ),
                suggestion=(
                    "Ative o Phantom Power "
                    "para este canal."
                ),
            )
        ]

    # ======================================================
    # DI Ativo
    # ======================================================

    def _check_active_di(
        self,
        channel: ChannelConfig,
    ) -> list[ValidationIssue]:

        equipment = channel.input_type.upper()

        if equipment not in self.ACTIVE_DI:
            return []

        if channel.phantom:
            return []

        return [
            self.error(
                channel=channel.display_name,
                parameter="Phantom Power",
                value="Desligado",
                expected="Ligado",
                problem="DI ativo sem Phantom Power.",
                explanation=(
                    "Grande parte dos Direct Boxes ativos "
                    "utiliza Phantom Power para alimentação."
                ),
                suggestion=(
                    "Ative o Phantom Power "
                    "caso o equipamento utilize "
                    "alimentação pela mesa."
                ),
            )
        ]

    # ======================================================
    # DI Passivo
    # ======================================================

    def _check_passive_di(
        self,
        channel: ChannelConfig,
    ) -> list[ValidationIssue]:

        equipment = channel.input_type.upper()

        if equipment not in self.PASSIVE_DI:
            return []

        if not channel.phantom:
            return []

        return [
            self.info(
                channel=channel.display_name,
                parameter="Phantom Power",
                value="Ligado",
                expected="Desligado",
                problem="Phantom ligado em DI passivo.",
                explanation=(
                    "Um Direct Box passivo normalmente "
                    "não necessita de Phantom Power."
                ),
                suggestion=(
                    "Desative o Phantom caso ele "
                    "não esteja sendo utilizado por "
                    "outro equipamento."
                ),
            )
        ]


