"""
Testes da
MonitoringEvents.
"""

from monitoring_api.monitoring_events import (
    MonitoringEvents,
)


def test_create_events() -> None:
    """
    Deve criar uma
    coleção vazia.
    """

    events = (
        MonitoringEvents()
    )

    assert (
        events.is_empty
        is True
    )

    assert (
        events.size
        == 0
    )


def test_add_event() -> None:
    """
    Deve adicionar
    um evento.
    """

    events = (
        MonitoringEvents()
    )

    events.add(
        "Evento 1"
    )

    assert (
        events.size
        == 1
    )

    assert (
        events.latest
        == "Evento 1"
    )


def test_latest_event() -> None:
    """
    Deve retornar o
    último evento.
    """

    events = (
        MonitoringEvents()
    )

    events.add(
        "A"
    )

    events.add(
        "B"
    )

    assert (
        events.latest
        == "B"
    )


def test_oldest_event() -> None:
    """
    Deve retornar o
    primeiro evento.
    """

    events = (
        MonitoringEvents()
    )

    events.add(
        "A"
    )

    events.add(
        "B"
    )

    assert (
        events.oldest
        == "A"
    )


def test_latest_empty() -> None:
    """
    Deve retornar
    None quando
    vazio.
    """

    events = (
        MonitoringEvents()
    )

    assert (
        events.latest
        is None
    )


def test_oldest_empty() -> None:
    """
    Deve retornar
    None quando
    vazio.
    """

    events = (
        MonitoringEvents()
    )

    assert (
        events.oldest
        is None
    )


def test_remove_event() -> None:
    """
    Deve remover um
    evento.
    """

    events = (
        MonitoringEvents()
    )

    events.add(
        "Teste"
    )

    assert (
        events.remove(
            "Teste"
        )
        is True
    )

    assert (
        events.is_empty
        is True
    )


def test_remove_unknown_event() -> None:
    """
    Não deve remover
    evento
    inexistente.
    """

    events = (
        MonitoringEvents()
    )

    assert (
        events.remove(
            "X"
        )
        is False
    )


def test_clear() -> None:
    """
    Deve limpar a
    coleção.
    """

    events = (
        MonitoringEvents()
    )

    events.add(
        "A"
    )

    events.add(
        "B"
    )

    events.clear()

    assert (
        events.is_empty
        is True
    )


def test_max_size() -> None:
    """
    Deve respeitar
    o tamanho
    máximo.
    """

    events = (
        MonitoringEvents(
            max_size=3,
        )
    )

    events.add(
        "A"
    )

    events.add(
        "B"
    )

    events.add(
        "C"
    )

    events.add(
        "D"
    )

    assert (
        events.size
        == 3
    )

    assert (
        events.oldest
        == "B"
    )

    assert (
        events.latest
        == "D"
    )


def test_is_full() -> None:
    """
    Deve identificar
    coleção cheia.
    """

    events = (
        MonitoringEvents(
            max_size=2,
        )
    )

    events.add(
        "A"
    )

    events.add(
        "B"
    )

    assert (
        events.is_full
        is True
    )


def test_clone() -> None:
    """
    Deve clonar a
    coleção.
    """

    events = (
        MonitoringEvents(
            max_size=10,
        )
    )

    events.add(
        "A"
    )

    events.add(
        "B"
    )

    clone = (
        events.clone()
    )

    assert (
        clone
        is not events
    )

    assert (
        clone.events
        == events.events
    )

    assert (
        clone.max_size
        == events.max_size
    )

    assert (
        clone.created_at
        == events.created_at
    )


def test_clone_independent() -> None:
    """
    Clone deve ser
    independente.
    """

    events = (
        MonitoringEvents()
    )

    events.add(
        "A"
    )

    clone = (
        events.clone()
    )

    clone.add(
        "B"
    )

    assert (
        events.size
        == 1
    )

    assert (
        clone.size
        == 2
    )


def test_created_at_exists() -> None:
    """
    Deve possuir
    timestamp de
    criação.
    """

    events = (
        MonitoringEvents()
    )

    assert (
        events.created_at
        is not None
    )


def test_default_max_size() -> None:
    """
    Deve utilizar o
    tamanho padrão.
    """

    events = (
        MonitoringEvents()
    )

    assert (
        events.max_size
        == 200
    )


