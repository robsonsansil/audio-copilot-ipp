"""
Testes da
MonitoringSnapshot.
"""

from monitoring_api.monitoring_snapshot import (
    MonitoringSnapshot,
)


def test_create_snapshot() -> None:
    """
    Deve criar um
    snapshot vazio.
    """

    snapshot = (
        MonitoringSnapshot()
    )

    assert (
        snapshot.id
        == ""
    )

    assert (
        snapshot.is_empty
        is True
    )


def test_has_console_state() -> None:
    """
    Deve detectar
    Console Model.
    """

    snapshot = (
        MonitoringSnapshot()
    )

    snapshot.console_state = (
        object()
    )

    assert (
        snapshot.has_console_state
        is True
    )

    assert (
        snapshot.is_empty
        is False
    )


def test_has_signal_graph() -> None:
    """
    Deve detectar
    Signal Graph.
    """

    snapshot = (
        MonitoringSnapshot()
    )

    snapshot.signal_graph = (
        object()
    )

    assert (
        snapshot.has_signal_graph
        is True
    )

    assert (
        snapshot.is_empty
        is False
    )


def test_has_metadata() -> None:
    """
    Deve detectar
    metadados.
    """

    snapshot = (
        MonitoringSnapshot()
    )

    snapshot.metadata[
        "version"
    ] = "1.0"

    assert (
        snapshot.has_metadata
        is True
    )

    assert (
        snapshot.is_empty
        is False
    )


def test_empty_snapshot() -> None:
    """
    Deve indicar
    snapshot vazio.
    """

    snapshot = (
        MonitoringSnapshot()
    )

    assert (
        snapshot.is_empty
        is True
    )


def test_not_empty_with_console() -> None:
    """
    Console torna o
    snapshot válido.
    """

    snapshot = (
        MonitoringSnapshot()
    )

    snapshot.console_state = (
        {}
    )

    assert (
        snapshot.is_empty
        is False
    )


def test_not_empty_with_graph() -> None:
    """
    Graph torna o
    snapshot válido.
    """

    snapshot = (
        MonitoringSnapshot()
    )

    snapshot.signal_graph = (
        {}
    )

    assert (
        snapshot.is_empty
        is False
    )


def test_not_empty_with_metadata() -> None:
    """
    Metadados tornam
    o snapshot
    válido.
    """

    snapshot = (
        MonitoringSnapshot()
    )

    snapshot.metadata[
        "a"
    ] = 1

    assert (
        snapshot.is_empty
        is False
    )


def test_clear() -> None:
    """
    Deve limpar o
    snapshot.
    """

    snapshot = (
        MonitoringSnapshot()
    )

    snapshot.id = (
        "ABC"
    )

    snapshot.console_state = (
        object()
    )

    snapshot.signal_graph = (
        object()
    )

    snapshot.metadata[
        "x"
    ] = 10

    snapshot.clear()

    assert (
        snapshot.id
        == ""
    )

    assert (
        snapshot.console_state
        is None
    )

    assert (
        snapshot.signal_graph
        is None
    )

    assert (
        snapshot.metadata
        == {}
    )

    assert (
        snapshot.is_empty
        is True
    )


def test_clone() -> None:
    """
    Deve clonar o
    snapshot.
    """

    snapshot = (
        MonitoringSnapshot()
    )

    snapshot.id = (
        "SNAP-1"
    )

    snapshot.console_state = (
        {"a": 1}
    )

    snapshot.signal_graph = (
        {"b": 2}
    )

    snapshot.metadata[
        "v"
    ] = "1.0"

    clone = (
        snapshot.clone()
    )

    assert (
        clone
        is not snapshot
    )

    assert (
        clone.id
        == snapshot.id
    )

    assert (
        clone.console_state
        == snapshot.console_state
    )

    assert (
        clone.signal_graph
        == snapshot.signal_graph
    )

    assert (
        clone.metadata
        == snapshot.metadata
    )


def test_clone_independent_metadata() -> None:
    """
    Clone deve
    possuir cópia dos
    metadados.
    """

    snapshot = (
        MonitoringSnapshot()
    )

    snapshot.metadata[
        "name"
    ] = "A"

    clone = (
        snapshot.clone()
    )

    clone.metadata[
        "name"
    ] = "B"

    assert (
        snapshot.metadata[
            "name"
        ]
        == "A"
    )

    assert (
        clone.metadata[
            "name"
        ]
        == "B"
    )


def test_timestamp_exists() -> None:
    """
    Deve possuir
    timestamp.
    """

    snapshot = (
        MonitoringSnapshot()
    )

    assert (
        snapshot.timestamp
        is not None
    )


def test_metadata_initially_empty() -> None:
    """
    Deve iniciar
    sem metadados.
    """

    snapshot = (
        MonitoringSnapshot()
    )

    assert (
        snapshot.metadata
        == {}
    )


def test_default_identifier() -> None:
    """
    Deve iniciar
    sem id.
    """

    snapshot = (
        MonitoringSnapshot()
    )

    assert (
        snapshot.id
        == ""
    )


def test_clear_updates_timestamp() -> None:
    """
    Limpar deve
    atualizar o
    timestamp.
    """

    snapshot = (
        MonitoringSnapshot()
    )

    old = (
        snapshot.timestamp
    )

    snapshot.clear()

    assert (
        snapshot.timestamp
        >= old
    )


