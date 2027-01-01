"""
Audio Copilot 
Rule Registry

Registro central das regras do Checklist Inteligente.
"""

from __future__ import annotations

from checklist.rule import ChecklistRule

from checklist.rules.channel_name_rule import ChannelNameRule
from checklist.rules.hpf_rule import HpfRule
from checklist.rules.lpf_rule import LpfRule
from checklist.rules.eq_rules import EqRule
from checklist.rules.phantom_rule import PhantomRule
from checklist.rules.compressor_rule import CompressorRule
from checklist.rules.gate_rule import GateRule
from checklist.rules.aux_send_rule import AuxSendRule


class RuleRegistry:
    """
    Registro das regras disponíveis para o Checklist Inteligente.
    """

    @staticmethod
    def default_rules() -> list[ChecklistRule]:
        """
        Retorna a lista padrão de regras.
        """

        return [
            ChannelNameRule(),
            HpfRule(),
            LpfRule(),
            EqRule(),
            PhantomRule(),
            CompressorRule(),
            GateRule(),
            AuxSendRule(),
        ]

    @staticmethod
    def channel_rules() -> list[ChecklistRule]:
        """
        Retorna apenas as regras relacionadas aos canais.
        """

        return [
            ChannelNameRule(),
            HpfRule(),
            LpfRule(),
            EqRule(),
            PhantomRule(),
            CompressorRule(),
            GateRule(),
        ]

    @staticmethod
    def routing_rules() -> list[ChecklistRule]:
        """
        Retorna apenas as regras de roteamento.
        """

        return [
            AuxSendRule(),
        ]


