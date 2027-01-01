"""
Testes da
MonitoringQuery.
"""

from monitoring_api.monitoring_query import (
    MonitoringQuery,
)


def test_create_query() -> None:
    """
    Deve criar uma
    consulta padrão.
    """

    query = (
        MonitoringQuery()
    )

    assert (
        query.include_status
        is True
    )

    assert (
        query.limit
        == 100
    )


def test_is_empty_default() -> None:
    """
    Consulta padrão
    não é vazia.
    """

    query = (
        MonitoringQuery()
    )

    assert (
        query.is_empty
        is False
    )


def test_is_empty() -> None:
    """
    Deve identificar
    consulta vazia.
    """

    query = (
        MonitoringQuery(
            include_status=False,
            include_snapshot=False,
            include_history=False,
            include_metrics=False,
            include_events=False,
            include_statistics=False,
            include_console_model=False,
            include_signal_graph=False,
        )
    )

    assert (
        query.is_empty
        is True
    )


def test_has_filters() -> None:
    """
    Deve possuir
    filtros.
    """

    query = (
        MonitoringQuery()
    )

    query.add_filter(
        "channel",
        1,
    )

    assert (
        query.has_filters
        is True
    )


def test_add_filter() -> None:
    """
    Deve adicionar
    filtro.
    """

    query = (
        MonitoringQuery()
    )

    query.add_filter(
        "gain",
        True,
    )

    assert (
        query.contains_filter(
            "gain"
        )
        is True
    )


def test_remove_filter() -> None:
    """
    Deve remover
    filtro.
    """

    query = (
        MonitoringQuery()
    )

    query.add_filter(
        "gain",
        True,
    )

    query.remove_filter(
        "gain",
    )

    assert (
        query.contains_filter(
            "gain"
        )
        is False
    )


def test_clear_filters() -> None:
    """
    Deve limpar
    filtros.
    """

    query = (
        MonitoringQuery()
    )

    query.add_filter(
        "a",
        1,
    )

    query.add_filter(
        "b",
        2,
    )

    query.clear_filters()

    assert (
        query.has_filters
        is False
    )


def test_contains_filter() -> None:
    """
    Deve localizar
    filtro.
    """

    query = (
        MonitoringQuery()
    )

    query.add_filter(
        "mute",
        True,
    )

    assert (
        query.contains_filter(
            "mute"
        )
        is True
    )


def test_get_filter() -> None:
    """
    Deve obter
    filtro.
    """

    query = (
        MonitoringQuery()
    )

    query.add_filter(
        "aux",
        3,
    )

    assert (
        query.get_filter(
            "aux"
        )
        == 3
    )


def test_get_unknown_filter() -> None:
    """
    Deve retornar
    valor padrão.
    """

    query = (
        MonitoringQuery()
    )

    assert (
        query.get_filter(
            "xyz",
            99,
        )
        == 99
    )


def test_clone() -> None:
    """
    Deve clonar a
    consulta.
    """

    query = (
        MonitoringQuery(
            include_snapshot=True,
            include_history=True,
            limit=50,
        )
    )

    query.add_filter(
        "channel",
        12,
    )

    clone = (
        query.clone()
    )

    assert (
        clone
        is not query
    )

    assert (
        clone.include_snapshot
        is True
    )

    assert (
        clone.include_history
        is True
    )

    assert (
        clone.limit
        == 50
    )

    assert (
        clone.get_filter(
            "channel"
        )
        == 12
    )


def test_clone_is_independent() -> None:
    """
    Clone deve ser
    independente.
    """

    query = (
        MonitoringQuery()
    )

    clone = (
        query.clone()
    )

    clone.add_filter(
        "gain",
        10,
    )

    assert (
        query.has_filters
        is False
    )

    assert (
        clone.has_filters
        is True
    )


def test_limit() -> None:
    """
    Deve armazenar
    limite.
    """

    query = (
        MonitoringQuery(
            limit=250,
        )
    )

    assert (
        query.limit
        == 250
    )


def test_enable_modules() -> None:
    """
    Deve permitir
    habilitar todas
    as consultas.
    """

    query = (
        MonitoringQuery(
            include_snapshot=True,
            include_history=True,
            include_metrics=True,
            include_events=True,
            include_statistics=True,
            include_console_model=True,
            include_signal_graph=True,
        )
    )

    assert (
        query.include_snapshot
    )

    assert (
        query.include_history
    )

    assert (
        query.include_metrics
    )

    assert (
        query.include_events
    )

    assert (
        query.include_statistics
    )

    assert (
        query.include_console_model
    )

    assert (
        query.include_signal_graph
    )


def test_filters_dictionary() -> None:
    """
    Deve manter os
    filtros.
    """

    query = (
        MonitoringQuery()
    )

    query.add_filter(
        "channel",
        1,
    )

    query.add_filter(
        "bus",
        "Aux1",
    )

    assert (
        len(
            query.filters
        )
        == 2
    )


