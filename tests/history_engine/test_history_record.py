"""
Testes do
HistoryRecord.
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


def create_record() -> HistoryRecord:
    """
    Cria um registro
    padrão para os
    testes.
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


def test_create_record() -> None:
    """
    Deve criar um
    registro válido.
    """

    record = (
        create_record()
    )

    assert (
        record.parameter
        == "gain"
    )

    assert (
        record.old_value
        == 10
    )

    assert (
        record.new_value
        == 20
    )


def test_default_timestamp() -> None:
    """
    Deve gerar um
    timestamp.
    """

    record = (
        create_record()
    )

    assert isinstance(
        record.timestamp,
        datetime,
    )


def test_default_description() -> None:
    """
    Descrição deve
    iniciar vazia.
    """

    record = (
        create_record()
    )

    assert (
        record.description
        == ""
    )


def test_changed_true() -> None:
    """
    Deve detectar
    alteração.
    """

    record = (
        create_record()
    )

    assert (
        record.changed
        is True
    )


def test_changed_false() -> None:
    """
    Não deve detectar
    alteração.
    """

    record = (
        HistoryRecord(
            parameter="gain",
            old_value=10,
            new_value=10,
            origin="CH01",
            destination="Mixer",
            actor=HistoryActor.OPERATOR,
            event=HistoryEvent.GAIN_CHANGED,
        )
    )

    assert (
        record.changed
        is False
    )


def test_is_operator() -> None:
    """
    Deve identificar
    operador.
    """

    record = (
        create_record()
    )

    assert (
        record.is_operator
        is True
    )


def test_is_ai() -> None:
    """
    Deve identificar
    IA.
    """

    record = (
        create_record()
    )

    record.actor = (
        HistoryActor.AI
    )

    assert (
        record.is_ai
        is True
    )


def test_is_snapshot() -> None:
    """
    Deve identificar
    snapshot.
    """

    record = (
        create_record()
    )

    record.actor = (
        HistoryActor.SNAPSHOT
    )

    assert (
        record.is_snapshot
        is True
    )


def test_is_automation() -> None:
    """
    Deve identificar
    automação.
    """

    record = (
        create_record()
    )

    record.actor = (
        HistoryActor.AUTOMATION
    )

    assert (
        record.is_automation
        is True
    )


def test_summary() -> None:
    """
    Deve gerar um
    resumo.
    """

    record = (
        create_record()
    )

    assert (
        record.summary
        == "gain: 10 -> 20"
    )


def test_str() -> None:
    """
    Deve converter
    para string.
    """

    record = (
        create_record()
    )

    assert (
        str(
            record
        )
        == "gain: 10 -> 20"
    )


def test_event() -> None:
    """
    Deve armazenar o
    evento.
    """

    record = (
        create_record()
    )

    assert (
        record.event
        is HistoryEvent.GAIN_CHANGED
    )


def test_actor() -> None:
    """
    Deve armazenar o
    responsável.
    """

    record = (
        create_record()
    )

    assert (
        record.actor
        is HistoryActor.OPERATOR
    )


def test_origin_destination() -> None:
    """
    Deve armazenar
    origem e destino.
    """

    record = (
        create_record()
    )

    assert (
        record.origin
        == "CH01"
    )

    assert (
        record.destination
        == "Mixer"
    )


