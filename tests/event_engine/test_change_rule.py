
"""
Testes do
ChangeRule.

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

from event_engine.change_rule import (
    ChangeRule,
)


def create_rule() -> ChangeRule:
    """
    Cria uma
    regra de
    teste.
    """

    return ChangeRule(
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


def test_create_rule() -> None:
    """
    Deve criar
    uma regra.
    """

    rule = (
        create_rule()
    )

    assert (
        rule.name
        == "Channel Low"
    )

    assert (
        rule.change_category
        == ChangeCategory.CHANNEL
    )

    assert (
        rule.change_severity
        == ChangeSeverity.LOW
    )

    assert (
        rule.event_category
        == EventCategory.CHANNEL
    )

    assert (
        rule.event_type
        == EventType.GAIN_CHANGED
    )

    assert (
        rule.event_severity
        == EventSeverity.INFO
    )


def test_has_description() -> None:
    """
    Deve indicar
    descrição.
    """

    rule = (
        create_rule()
    )

    assert (
        rule.has_description
    )


def test_matches_success() -> None:
    """
    Deve localizar
    correspondência.
    """

    rule = (
        create_rule()
    )

    assert (
        rule.matches(
            ChangeCategory.CHANNEL,
            ChangeSeverity.LOW,
        )
    )


def test_matches_invalid_category() -> None:
    """
    Categoria
    diferente.
    """

    rule = (
        create_rule()
    )

    assert (
        not rule.matches(
            ChangeCategory.BUS,
            ChangeSeverity.LOW,
        )
    )


def test_matches_invalid_severity() -> None:
    """
    Severidade
    diferente.
    """

    rule = (
        create_rule()
    )

    assert (
        not rule.matches(
            ChangeCategory.CHANNEL,
            ChangeSeverity.HIGH,
        )
    )


def test_to_dict() -> None:
    """
    Deve converter
    para dicionário.
    """

    rule = (
        create_rule()
    )

    data = (
        rule.to_dict()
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


def test_without_description() -> None:
    """
    Deve indicar
    ausência de
    descrição.
    """

    rule = ChangeRule(
        name=(
            "Sem descrição"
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
    )

    assert (
        not rule.has_description
    )


