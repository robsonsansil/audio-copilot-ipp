
"""
Audio Copilot
-----------------
I-101 - Event Engine

Define uma regra
que converte uma
alteração em um
evento.
"""

from __future__ import annotations

from dataclasses import (
    dataclass,
)

from change_detector.change_category import (
    ChangeCategory,
)
from change_detector.change_severity import (
    ChangeSeverity,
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


@dataclass(
    slots=True,
    frozen=True,
)
class ChangeRule:
    """
    Regra de
    conversão entre
    uma alteração e
    um evento.
    """

    name: str

    change_category: (
        ChangeCategory
    )

    change_severity: (
        ChangeSeverity
    )

    event_category: (
        EventCategory
    )

    event_type: (
        EventType
    )

    event_severity: (
        EventSeverity
    )

    description: str = ""

    @property
    def has_description(
        self,
    ) -> bool:
        """
        Indica se existe
        descrição.
        """

        return (
            self.description
            != ""
        )

    def matches(
        self,
        category: (
            ChangeCategory
        ),
        severity: (
            ChangeSeverity
        ),
    ) -> bool:
        """
        Verifica se a
        regra atende à
        alteração.
        """

        return (
            self.change_category
            == category
            and
            self.change_severity
            == severity
        )

    def to_dict(
        self,
    ) -> dict[
        str,
        object,
    ]:
        """
        Converte para
        dicionário.
        """

        return {
            "name": (
                self.name
            ),
            "change_category": (
                self.change_category
            ),
            "change_severity": (
                self.change_severity
            ),
            "event_category": (
                self.event_category
            ),
            "event_type": (
                self.event_type
            ),
            "event_severity": (
                self.event_severity
            ),
            "description": (
                self.description
            ),
        }

