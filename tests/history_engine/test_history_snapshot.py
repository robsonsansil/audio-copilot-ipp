"""
Testes do
HistorySnapshot.
"""

from datetime import datetime

from history_engine.history_actor import (
    HistoryActor,
)
from history_engine.history_event import (
    HistoryEvent,
)
from history_engine.history_record import (
    HistoryRecord,
)
from history_engine.history_snapshot import (
    HistorySnapshot,
)


def create_record() -> HistoryRecord:
    """
    Cria um registro
    para os testes.
    """

    return (
        HistoryRecord(
            parameter="gain",
            old_value=10,
            new_value=20,
            origin="CH01",
            destination="Mixer",
            actor=HistoryActor.OPERATOR,
            event=HistoryEvent.GAIN_CHANGED,
        )
    )


def test_create_snapshot() -> None:
    """
    Deve criar um
    snapshot vazio.
    """

    snapshot = (
        HistorySnapshot()
    )

    assert (
        snapshot.total_records
        == 0
    )


def test_default_sequence() -> None:
    """
    Sequência deve
    iniciar em zero.
    """

    snapshot = (
        HistorySnapshot()
    )

    assert (
        snapshot.sequence
        == 0
    )


def test_default_timestamp() -> None:
    """
    Deve possuir um
    timestamp.
    """

    snapshot = (
        HistorySnapshot()
    )

    assert isinstance(
        snapshot.timestamp,
        datetime,
    )


def test_is_empty_true() -> None:
    """
    Deve iniciar
    vazio.
    """

    snapshot = (
        HistorySnapshot()
    )

    assert (
        snapshot.is_empty
        is True
    )


def test_add_record() -> None:
    """
    Deve adicionar
    registro.
    """

    snapshot = (
        HistorySnapshot()
    )

    snapshot.add(
        create_record(),
    )

    assert (
        snapshot.total_records
        == 1
    )


def test_is_empty_false() -> None:
    """
    Não deve estar
    vazio após
    inserção.
    """

    snapshot = (
        HistorySnapshot()
    )

    snapshot.add(
        create_record(),
    )

    assert (
        snapshot.is_empty
        is False
    )


def test_first_record() -> None:
    """
    Deve retornar o
    primeiro registro.
    """

    record = (
        create_record()
    )

    snapshot = (
        HistorySnapshot()
    )

    snapshot.add(
        record,
    )

    assert (
        snapshot.first_record
        is record
    )


def test_last_record() -> None:
    """
    Deve retornar o
    último registro.
    """

    snapshot = (
        HistorySnapshot()
    )

    record1 = (
        create_record()
    )

    record2 = (
        HistoryRecord(
            parameter="mute",
            old_value=False,
            new_value=True,
            origin="CH02",
            destination="Mixer",
            actor=HistoryActor.AI,
            event=HistoryEvent.MUTE_CHANGED,
        )
    )

    snapshot.add(
        record1,
    )

    snapshot.add(
        record2,
    )

    assert (
        snapshot.last_record
        is record2
    )


def test_update_sequence() -> None:
    """
    Deve incrementar
    sequência.
    """

    snapshot = (
        HistorySnapshot()
    )

    snapshot.update_sequence()

    assert (
        snapshot.sequence
        == 1
    )


def test_update_timestamp() -> None:
    """
    Deve atualizar
    timestamp.
    """

    snapshot = (
        HistorySnapshot()
    )

    old = (
        snapshot.timestamp
    )

    snapshot.update_timestamp()

    assert (
        snapshot.timestamp
        >= old
    )


def test_clear_snapshot() -> None:
    """
    Deve limpar o
    snapshot.
    """

    snapshot = (
        HistorySnapshot()
    )

    snapshot.add(
        create_record(),
    )

    snapshot.update_sequence()

    snapshot.clear()

    assert (
        snapshot.total_records
        == 0
    )

    assert (
        snapshot.sequence
        == 0
    )


def test_len() -> None:
    """
    Deve retornar o
    tamanho correto.
    """

    snapshot = (
        HistorySnapshot()
    )

    snapshot.add(
        create_record(),
    )

    assert (
        len(
            snapshot
        )
        == 1
    )


def test_iter() -> None:
    """
    Deve permitir
    iteração.
    """

    snapshot = (
        HistorySnapshot()
    )

    snapshot.add(
        create_record(),
    )

    total = (
        sum(
            1
            for _
            in snapshot
        )
    )

    assert (
        total
        == 1
    )


def test_first_record_empty() -> None:
    """
    Deve retornar
    None quando
    vazio.
    """

    snapshot = (
        HistorySnapshot()
    )

    assert (
        snapshot.first_record
        is None
    )


def test_last_record_empty() -> None:
    """
    Deve retornar
    None quando
    vazio.
    """

    snapshot = (
        HistorySnapshot()
    )

    assert (
        snapshot.last_record
        is None
    )


