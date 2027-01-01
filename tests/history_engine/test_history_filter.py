"""
Testes do
HistoryFilter.
"""

from datetime import datetime
from datetime import timedelta

from history_engine.history_actor import (
    HistoryActor,
)
from history_engine.history_event import (
    HistoryEvent,
)
from history_engine.history_filter import (
    HistoryFilter,
)


def test_create_filter() -> None:
    """
    Deve criar um
    filtro vazio.
    """

    history_filter = (
        HistoryFilter()
    )

    assert (
        history_filter.has_filters
        is False
    )


def test_has_filters_false() -> None:
    """
    Não deve possuir
    filtros ativos.
    """

    history_filter = (
        HistoryFilter()
    )

    assert (
        history_filter.has_filters
        is False
    )


def test_has_filters_actor() -> None:
    """
    Deve detectar
    filtro por
    responsável.
    """

    history_filter = (
        HistoryFilter(
            actor=HistoryActor.OPERATOR,
        )
    )

    assert (
        history_filter.has_filters
        is True
    )


def test_has_filters_event() -> None:
    """
    Deve detectar
    filtro por
    evento.
    """

    history_filter = (
        HistoryFilter(
            event=HistoryEvent.GAIN_CHANGED,
        )
    )

    assert (
        history_filter.has_filters
        is True
    )


def test_clear() -> None:
    """
    Deve limpar
    todos os
    filtros.
    """

    history_filter = (
        HistoryFilter(
            actor=HistoryActor.AI,
            event=HistoryEvent.MUTE_CHANGED,
            parameter="gain",
            origin="CH01",
            destination="Mixer",
            changed_only=True,
        )
    )

    history_filter.clear()

    assert (
        history_filter.has_filters
        is False
    )


def test_matches_actor_true() -> None:
    """
    Deve aceitar o
    mesmo ator.
    """

    history_filter = (
        HistoryFilter(
            actor=HistoryActor.AI,
        )
    )

    assert (
        history_filter.matches_actor(
            HistoryActor.AI,
        )
        is True
    )


def test_matches_actor_false() -> None:
    """
    Deve rejeitar
    ator diferente.
    """

    history_filter = (
        HistoryFilter(
            actor=HistoryActor.AI,
        )
    )

    assert (
        history_filter.matches_actor(
            HistoryActor.OPERATOR,
        )
        is False
    )


def test_matches_event_true() -> None:
    """
    Deve aceitar o
    mesmo evento.
    """

    history_filter = (
        HistoryFilter(
            event=HistoryEvent.EQ_CHANGED,
        )
    )

    assert (
        history_filter.matches_event(
            HistoryEvent.EQ_CHANGED,
        )
        is True
    )


def test_matches_event_false() -> None:
    """
    Deve rejeitar
    evento diferente.
    """

    history_filter = (
        HistoryFilter(
            event=HistoryEvent.EQ_CHANGED,
        )
    )

    assert (
        history_filter.matches_event(
            HistoryEvent.MUTE_CHANGED,
        )
        is False
    )


def test_matches_parameter_true() -> None:
    """
    Deve aceitar o
    parâmetro.
    """

    history_filter = (
        HistoryFilter(
            parameter="gain",
        )
    )

    assert (
        history_filter.matches_parameter(
            "gain",
        )
        is True
    )


def test_matches_parameter_false() -> None:
    """
    Deve rejeitar
    parâmetro
    diferente.
    """

    history_filter = (
        HistoryFilter(
            parameter="gain",
        )
    )

    assert (
        history_filter.matches_parameter(
            "eq",
        )
        is False
    )


def test_matches_origin() -> None:
    """
    Deve validar
    origem.
    """

    history_filter = (
        HistoryFilter(
            origin="CH01",
        )
    )

    assert (
        history_filter.matches_origin(
            "CH01",
        )
        is True
    )

    assert (
        history_filter.matches_origin(
            "CH02",
        )
        is False
    )


def test_matches_destination() -> None:
    """
    Deve validar
    destino.
    """

    history_filter = (
        HistoryFilter(
            destination="Mixer",
        )
    )

    assert (
        history_filter.matches_destination(
            "Mixer",
        )
        is True
    )

    assert (
        history_filter.matches_destination(
            "Monitor",
        )
        is False
    )


def test_matches_timestamp_inside() -> None:
    """
    Deve aceitar
    data dentro do
    intervalo.
    """

    now = (
        datetime.now()
    )

    history_filter = (
        HistoryFilter(
            start_time=now - timedelta(minutes=1),
            end_time=now + timedelta(minutes=1),
        )
    )

    assert (
        history_filter.matches_timestamp(
            now,
        )
        is True
    )


def test_matches_timestamp_before() -> None:
    """
    Deve rejeitar
    data anterior.
    """

    now = (
        datetime.now()
    )

    history_filter = (
        HistoryFilter(
            start_time=now,
        )
    )

    assert (
        history_filter.matches_timestamp(
            now - timedelta(seconds=1),
        )
        is False
    )


def test_matches_timestamp_after() -> None:
    """
    Deve rejeitar
    data posterior.
    """

    now = (
        datetime.now()
    )

    history_filter = (
        HistoryFilter(
            end_time=now,
        )
    )

    assert (
        history_filter.matches_timestamp(
            now + timedelta(seconds=1),
        )
        is False
    )


