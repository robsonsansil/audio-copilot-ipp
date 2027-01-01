"""
Audio Copilot 
Checklist Engine

Executa todas as regras do Checklist Inteligente.
"""

from __future__ import annotations

from audio.mixer import Mixer

from checklist.result import ChecklistResult

from checklist.rules.channel_name_rule import ChannelNameRule
from checklist.rules.channel_classification_rule import (
    ChannelClassificationRule,
)
from checklist.rules.hpf_rule import HpfRule
from checklist.rules.lpf_rule import LpfRule
from checklist.rules.eq_rule import EqRule
from checklist.rules.phantom_rule import PhantomRule
from checklist.rules.compressor_rule import CompressorRule
from checklist.rules.gate_rule import GateRule
from checklist.rules.aux_send_rule import AuxSendRule


class ChecklistEngine:
    """
    Motor responsável por executar todas as regras
    do Checklist Inteligente.
    """

    def __init__(self) -> None:
        """
        Inicializa o motor com as regras padrão.
        """

        self._rules = [
            ChannelNameRule(),
            ChannelClassificationRule(),
            HpfRule(),
            LpfRule(),
            EqRule(),
            PhantomRule(),
            CompressorRule(),
            GateRule(),
            AuxSendRule(),
        ]

    @property
    def rules(self):
        """
        Retorna a lista de regras registradas.
        """
        return self._rules

    def add_rule(
        self,
        rule,
    ) -> None:
        """
        Adiciona uma nova regra ao motor.
        """
        self._rules.append(rule)

    def remove_rule(
        self,
        rule_type,
    ) -> None:
        """
        Remove uma regra pelo seu tipo.
        """

        self._rules = [
            rule
            for rule in self._rules
            if not isinstance(rule, rule_type)
        ]

    def clear_rules(self) -> None:
        """
        Remove todas as regras registradas.
        """
        self._rules.clear()

    def execute(
        self,
        mixer: Mixer,
    ) -> ChecklistResult:
        """
        Executa todas as regras do checklist.
        """

        result = ChecklistResult()

        for rule in self._rules:
            rule.execute(
                mixer=mixer,
                result=result,
            )

        return result


