"""
Audio Copilot

Testes do
ChangeRecord.
"""

from datetime import (
    datetime,
)

from state_synchronizer.change_record import (
    ChangeRecord,
)
from state_synchronizer.change_type import (
    ChangeType,
)


def test_default_values() -> None:
    """
    Deve criar um
    registro com os
    valores padrão.
    """

    record = (
        ChangeRecord()
    )

    assert (
        record.object_type
        == ""
    )

    assert (
        record.object_name
        == ""
    )

    assert (
        record.property_name
        == ""
    )

    assert (
        record.change_type
        == ChangeType.UPDATED
    )

    assert (
        record.old_value
        is None
    )

    assert (
        record.new_value
        is None
    )

    assert isinstance(
        record.timestamp,
        datetime,
    )


def test_created() -> None:
    """
    Deve identificar
    um objeto criado.
    """

    record = (
        ChangeRecord(
            change_type=(
                ChangeType.CREATED
            ),
        )
    )

    assert (
        record.is_created()
        is True
    )


def test_updated() -> None:
    """
    Deve identificar
    um objeto
    atualizado.
    """

    record = (
        ChangeRecord(
            change_type=(
                ChangeType.UPDATED
            ),
        )
    )

    assert (
        record.is_updated()
        is True
    )


def test_removed() -> None:
    """
    Deve identificar
    um objeto
    removido.
    """

    record = (
        ChangeRecord(
            change_type=(
                ChangeType.REMOVED
            ),
        )
    )

    assert (
        record.is_removed()
        is True
    )


def test_moved() -> None:
    """
    Deve identificar
    um objeto
    movido.
    """

    record = (
        ChangeRecord(
            change_type=(
                ChangeType.MOVED
            ),
        )
    )

    assert (
        record.is_moved()
        is True
    )


def test_unchanged() -> None:
    """
    Deve identificar
    um objeto sem
    alteração.
    """

    record = (
        ChangeRecord(
            change_type=(
                ChangeType.UNCHANGED
            ),
        )
    )

    assert (
        record.is_unchanged()
        is True
    )


def test_change_flags() -> None:
    """
    Deve manter
    apenas um tipo
    verdadeiro.
    """

    record = (
        ChangeRecord(
            change_type=(
                ChangeType.CREATED
            ),
        )
    )

    assert (
        record.is_created()
        is True
    )

    assert (
        record.is_updated()
        is False
    )

    assert (
        record.is_removed()
        is False
    )

    assert (
        record.is_moved()
        is False
    )

    assert (
        record.is_unchanged()
        is False
    )


def test_custom_values() -> None:
    """
    Deve armazenar os
    valores
    informados.
    """

    record = (
        ChangeRecord(
            object_type="channel",
            object_name="CH01",
            property_name="gain",
            change_type=(
                ChangeType.UPDATED
            ),
            old_value=-10.0,
            new_value=-8.0,
        )
    )

    assert (
        record.object_type
        == "channel"
    )

    assert (
        record.object_name
        == "CH01"
    )

    assert (
        record.property_name
        == "gain"
    )

    assert (
        record.old_value
        == -10.0
    )

    assert (
        record.new_value
        == -8.0
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância
    válida.
    """

    record = (
        ChangeRecord()
    )

    assert isinstance(
        record,
        ChangeRecord,
    )


