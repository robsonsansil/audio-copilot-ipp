"""
Testes do
HistoryEngine.
"""

from history_engine.history_actor import (
    HistoryActor,
)
from history_engine.history_engine import (
    HistoryEngine,
)
from history_engine.history_event import (
    HistoryEvent,
)
from history_engine.history_filter import (
    HistoryFilter,
)
from history_engine.history_snapshot import (
    HistorySnapshot,
)


def create_engine() -> HistoryEngine:
    """
    Cria uma engine
    para os testes.
    """

    return (
        HistoryEngine()
    )


def add_record(
    engine: HistoryEngine,
) -> None:
    """
    Adiciona um
    registro.
    """

    engine.record(
        parameter="gain",
        old_value=10,
        new_value=20,
        origin="CH01",
        destination="Mixer",
        actor=HistoryActor.OPERATOR,
        event=HistoryEvent.GAIN_CHANGED,
    )


def test_create_engine() -> None:
    """
    Deve criar a
    engine.
    """

    engine = (
        create_engine()
    )

    assert (
        engine.is_empty
        is True
    )


def test_repository_exists() -> None:
    """
    Deve possuir um
    repositório.
    """

    engine = (
        create_engine()
    )

    assert (
        engine.repository
        is not None
    )


def test_snapshot_exists() -> None:
    """
    Deve possuir um
    snapshot.
    """

    engine = (
        create_engine()
    )

    assert (
        engine.snapshot
        is not None
    )


def test_record() -> None:
    """
    Deve registrar
    uma alteração.
    """

    engine = (
        create_engine()
    )

    add_record(
        engine,
    )

    assert (
        engine.total_records
        == 1
    )


def test_first_record() -> None:
    """
    Deve retornar o
    primeiro registro.
    """

    engine = (
        create_engine()
    )

    add_record(
        engine,
    )

    assert (
        engine.first_record
        is not None
    )


def test_last_record() -> None:
    """
    Deve retornar o
    último registro.
    """

    engine = (
        create_engine()
    )

    add_record(
        engine,
    )

    assert (
        engine.last_record
        is not None
    )


def test_find() -> None:
    """
    Deve localizar um
    registro.
    """

    engine = (
        create_engine()
    )

    add_record(
        engine,
    )

    result = (
        engine.find(
            HistoryFilter(
                parameter="gain",
            )
        )
    )

    assert (
        len(
            result
        )
        == 1
    )


def test_find_empty() -> None:
    """
    Pesquisa deve
    retornar vazio.
    """

    engine = (
        create_engine()
    )

    result = (
        engine.find(
            HistoryFilter(
                parameter="eq",
            )
        )
    )

    assert (
        len(
            result
        )
        == 0
    )


def test_snapshot_sequence() -> None:
    """
    Snapshot deve
    incrementar a
    sequência.
    """

    engine = (
        create_engine()
    )

    add_record(
        engine,
    )

    assert (
        engine.snapshot.sequence
        == 1
    )


def test_create_snapshot() -> None:
    """
    Deve criar um
    snapshot.
    """

    engine = (
        create_engine()
    )

    add_record(
        engine,
    )

    snapshot = (
        engine.create_snapshot()
    )

    assert isinstance(
        snapshot,
        HistorySnapshot,
    )

    assert (
        snapshot.total_records
        == 1
    )


def test_clear() -> None:
    """
    Deve limpar o
    histórico.
    """

    engine = (
        create_engine()
    )

    add_record(
        engine,
    )

    engine.clear()

    assert (
        engine.total_records
        == 0
    )

    assert (
        engine.is_empty
        is True
    )


def test_len() -> None:
    """
    Deve retornar a
    quantidade de
    registros.
    """

    engine = (
        create_engine()
    )

    add_record(
        engine,
    )

    assert (
        len(
            engine
        )
        == 1
    )


def test_iter() -> None:
    """
    Deve permitir
    iteração.
    """

    engine = (
        create_engine()
    )

    add_record(
        engine,
    )

    total = sum(
        1
        for _
        in engine
    )

    assert (
        total
        == 1
    )


def test_is_empty_false() -> None:
    """
    Não deve ficar
    vazio após um
    registro.
    """

    engine = (
        create_engine()
    )

    add_record(
        engine,
    )

    assert (
        engine.is_empty
        is False
    )


def test_record_return() -> None:
    """
    Deve retornar o
    registro criado.
    """

    engine = (
        create_engine()
    )

    record = (
        engine.record(
            parameter="mute",
            old_value=False,
            new_value=True,
            origin="CH02",
            destination="Mixer",
            actor=HistoryActor.AI,
            event=HistoryEvent.MUTE_CHANGED,
        )
    )

    assert (
        record.parameter
        == "mute"
    )

    assert (
        record.actor
        is HistoryActor.AI
    )


