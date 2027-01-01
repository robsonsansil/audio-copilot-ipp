
"""
Testes do
ChangeMapper.

I-101
"""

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

from event_engine.change_mapper import (
    ChangeMapper,
)
from event_engine.change_rule import (
    ChangeRule,
)


def create_rule() -> ChangeRule:
    """
    Cria uma
    regra.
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


def create_change() -> ChangeRecord:
    """
    Cria uma
    alteração.
    """

    return ChangeRecord(
        object_type=(
            "channel"
        ),
        object_name=(
            "CH01"
        ),
        property_name=(
            "gain"
        ),
        old_value=(
            10
        ),
        new_value=(
            15
        ),
    )


def test_create_mapper() -> None:
    """
    Deve criar o
    mapper.
    """

    mapper = (
        ChangeMapper()
    )

    assert (
        mapper.total_rules
        >= 2
    )


def test_add_rule() -> None:
    """
    Deve adicionar
    uma regra.
    """

    mapper = (
        ChangeMapper(
            rules=[]
        )
    )

    mapper.add(
        create_rule()
    )

    assert (
        mapper.total_rules
        == 1
    )


def test_add_rule_alias() -> None:
    """
    Deve adicionar
    usando add_rule.
    """

    mapper = (
        ChangeMapper(
            rules=[]
        )
    )

    mapper.add_rule(
        create_rule()
    )

    assert (
        mapper.total_rules
        == 1
    )


def test_clear() -> None:
    """
    Deve limpar as
    regras.
    """

    mapper = (
        ChangeMapper(
            rules=[]
        )
    )

    mapper.add(
        create_rule()
    )

    mapper.clear()

    assert (
        mapper.total_rules
        == 0
    )


def test_map_found() -> None:
    """
    Deve localizar
    uma regra.
    """

    mapper = (
        ChangeMapper(
            rules=[]
        )
    )

    mapper.add(
        create_rule()
    )

    rule = (
        mapper.map(
            create_change()
        )
    )

    assert (
        rule
        is not None
    )

    assert (
        rule.name
        == "Channel Low"
    )


def test_map_not_found() -> None:
    """
    Não deve
    localizar regra.
    """

    mapper = (
        ChangeMapper(
            rules=[]
        )
    )

    rule = (
        mapper.map(
            create_change()
        )
    )

    assert (
        rule
        is None
    )


def test_resolve_category() -> None:
    """
    Deve resolver a
    categoria.
    """

    mapper = (
        ChangeMapper(
            rules=[]
        )
    )

    category = (
        mapper._resolve_category(
            create_change()
        )
    )

    assert (
        category
        == ChangeCategory.CHANNEL
    )


def test_resolve_severity() -> None:
    """
    Deve resolver a
    severidade.
    """

    mapper = (
        ChangeMapper(
            rules=[]
        )
    )

    severity = (
        mapper._resolve_severity(
            create_change()
        )
    )

    assert (
        severity
        == ChangeSeverity.LOW
    )


