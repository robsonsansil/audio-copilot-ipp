"""
Testes do
ChangeMapping.

I-101
"""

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

from event_engine.change_mapping import (
    ChangeMapping,
)
from event_engine.change_rule import (
    ChangeRule,
)


def create_mapping() -> ChangeMapping:
    """
    Cria um
    mapeamento.
    """

    return ChangeMapping(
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
            "Mudança de ganho."
        ),
    )


def test_mapping_is_rule() -> None:
    """
    Deve utilizar
    ChangeRule.
    """

    mapping = (
        create_mapping()
    )

    assert isinstance(
        mapping,
        ChangeRule,
    )


def test_create_mapping() -> None:
    """
    Deve criar um
    mapeamento.
    """

    mapping = (
        create_mapping()
    )

    assert (
        mapping.name
        == "Channel Low"
    )

    assert (
        mapping.change_category
        == ChangeCategory.CHANNEL
    )

    assert (
        mapping.change_severity
        == ChangeSeverity.LOW
    )

    assert (
        mapping.event_category
        == EventCategory.CHANNEL
    )

    assert (
        mapping.event_type
        == EventType.GAIN_CHANGED
    )

    assert (
        mapping.event_severity
        == EventSeverity.INFO
    )

    assert (
        mapping.description
        == "Mudança de ganho."
    )


def test_has_description() -> None:
    """
    Deve indicar
    descrição.
    """

    mapping = (
        create_mapping()
    )

    assert (
        mapping.has_description
    )


def test_matches() -> None:
    """
    Deve localizar
    correspondência.
    """

    mapping = (
        create_mapping()
    )

    assert (
        mapping.matches(
            ChangeCategory.CHANNEL,
            ChangeSeverity.LOW,
        )
    )


def test_to_dict() -> None:
    """
    Deve converter
    para
    dicionário.
    """

    mapping = (
        create_mapping()
    )

    data = (
        mapping.to_dict()
    )

    assert (
        data["name"]
        == "Channel Low"
    )

    assert (
        data["change_category"]
        == ChangeCategory.CHANNEL
    )

    assert (
        data["change_severity"]
        == ChangeSeverity.LOW
    )

    assert (
        data["event_category"]
        == EventCategory.CHANNEL
    )

    assert (
        data["event_type"]
        == EventType.GAIN_CHANGED
    )

    assert (
        data["event_severity"]
        == EventSeverity.INFO
    )

    assert (
        data["description"]
        == "Mudança de ganho."
    )


