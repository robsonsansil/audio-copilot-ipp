
"""
Audio Copilot
-----------------
I-101 - Event Engine

Traduz alterações
(ChangeRecord)
em regras de
mapeamento.
"""

from __future__ import annotations

from dataclasses import (
    dataclass,
    field,
)

from change_detector.change_category import (
    ChangeCategory,
)
from change_detector.change_severity import (
    ChangeSeverity,
)

from state_synchronizer.change_record import (
    ChangeRecord,
)

from event_bus.event_category import (
    EventCategory,
)
from event_bus.event_severity import (
    EventSeverity,
)
from event_bus.event_type import (
    EventType,
)

from event_engine.change_rule import (
    ChangeRule,
)


@dataclass(
    slots=True,
)
class ChangeMapper:
    """
    Responsável por
    localizar a regra
    correspondente a
    uma alteração.
    """

    rules: list[
        ChangeRule
    ] | None = field(
        default=None,
    )

    def __post_init__(
        self,
    ) -> None:
        """
        Inicializa as
        regras padrão.
        """

        if (
            self.rules
            is None
        ):
            self.rules = []

            self._load_defaults()

    @property
    def total_rules(
        self,
    ) -> int:
        """
        Quantidade de
        regras.
        """

        return len(
            self.rules
        )

    def add(
        self,
        rule: ChangeRule,
    ) -> None:
        """
        Adiciona uma
        regra.
        """

        self.rules.append(
            rule
        )

    def add_rule(
        self,
        rule: ChangeRule,
    ) -> None:
        """
        Compatibilidade
        com versões
        anteriores.
        """

        self.add(
            rule
        )

    def clear(
        self,
    ) -> None:
        """
        Remove todas
        as regras.
        """

        self.rules.clear()

    def map(
        self,
        change: ChangeRecord,
    ) -> ChangeRule | None:
        """
        Localiza uma
        regra para a
        alteração.
        """

        category = (
            self._resolve_category(
                change
            )
        )

        severity = (
            self._resolve_severity(
                change
            )
        )

        for rule in (
            self.rules
        ):
            if rule.matches(
                category,
                severity,
            ):
                return rule

        return None

    def _resolve_category(
        self,
        change: ChangeRecord,
    ) -> ChangeCategory:
        """
        Resolve a
        categoria da
        alteração.
        """

        value = (
            change.object_type
            .lower()
        )

        mapping = {
            "channel":
                ChangeCategory.CHANNEL,
            "bus":
                ChangeCategory.BUS,
            "output":
                ChangeCategory.OUTPUT,
            "processing":
                ChangeCategory.PROCESSING,
            "routing":
                ChangeCategory.ROUTING,
        }

        return (
            mapping.get(
                value,
                ChangeCategory.GLOBAL,
            )
        )

    def _resolve_severity(
        self,
        change: ChangeRecord,
    ) -> ChangeSeverity:
        """
        Resolve a
        severidade da
        alteração.

        Nesta primeira
        implementação
        todas as
        alterações são
        LOW.
        """

        return (
            ChangeSeverity.LOW
        )

    def _load_defaults(
        self,
    ) -> None:
        """
        Carrega as
        regras padrão.
        """

        self.rules.extend(
            [
                ChangeRule(
                    name=(
                        "Channel Low"
                    ),
                    change_category=(
                        ChangeCategory.CHANNEL
                    ),
                    change_severity=(
                        ChangeSeverity.LOW
                    ),
                    event_category=(
                        EventCategory.CHANNEL
                    ),
                    event_type=(
                        EventType.GAIN_CHANGED
                    ),
                    event_severity=(
                        EventSeverity.INFO
                    ),
                    description=(
                        "Mudança em canal."
                    ),
                ),
                ChangeRule(
                    name=(
                        "Bus Low"
                    ),
                    change_category=(
                        ChangeCategory.BUS
                    ),
                    change_severity=(
                        ChangeSeverity.LOW
                    ),
                    event_category=(
                        EventCategory.BUS
                    ),
                    event_type=(
                        EventType.AUX_CHANGED
                    ),
                    event_severity=(
                        EventSeverity.INFO
                    ),
                    description=(
                        "Mudança em barramento."
                    ),
                ),
            ]
        )

