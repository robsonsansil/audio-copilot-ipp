"""
Testes da
MonitoringHistory.
"""

from monitoring_api.monitoring_history import (
    MonitoringHistory,
)


def test_create_history() -> None:
    """
    Deve criar um
    histórico vazio.
    """

    history = (
        MonitoringHistory()
    )

    assert (
        history.is_empty
        is True
    )

    assert (
        history.size
        == 0
    )


def test_add_record() -> None:
    """
    Deve adicionar
    registro.
    """

    history = (
        MonitoringHistory()
    )

    history.add(
        "Registro 1"
    )

    assert (
        history.size
        == 1
    )

    assert (
        history.latest
        == "Registro 1"
    )


def test_latest_record() -> None:
    """
    Deve retornar o
    último registro.
    """

    history = (
        MonitoringHistory()
    )

    history.add(
        "A"
    )

    history.add(
        "B"
    )

    assert (
        history.latest
        == "B"
    )


def test_oldest_record() -> None:
    """
    Deve retornar o
    primeiro registro.
    """

    history = (
        MonitoringHistory()
    )

    history.add(
        "A"
    )

    history.add(
        "B"
    )

    assert (
        history.oldest
        == "A"
    )


def test_latest_empty() -> None:
    """
    Último registro
    deve ser None.
    """

    history = (
        MonitoringHistory()
    )

    assert (
        history.latest
        is None
    )


def test_oldest_empty() -> None:
    """
    Primeiro registro
    deve ser None.
    """

    history = (
        MonitoringHistory()
    )

    assert (
        history.oldest
        is None
    )


def test_remove_record() -> None:
    """
    Deve remover um
    registro.
    """

    history = (
        MonitoringHistory()
    )

    history.add(
        "Teste"
    )

    assert (
        history.remove(
            "Teste"
        )
        is True
    )

    assert (
        history.is_empty
        is True
    )


def test_remove_unknown_record() -> None:
    """
    Não deve remover
    registro inexistente.
    """

    history = (
        MonitoringHistory()
    )

    assert (
        history.remove(
            "X"
        )
        is False
    )


def test_clear() -> None:
    """
    Deve limpar o
    histórico.
    """

    history = (
        MonitoringHistory()
    )

    history.add(
        "A"
    )

    history.add(
        "B"
    )

    history.clear()

    assert (
        history.is_empty
        is True
    )


def test_max_size() -> None:
    """
    Deve respeitar
    o tamanho
    máximo.
    """

    history = (
        MonitoringHistory(
            max_size=3,
        )
    )

    history.add(
        "A"
    )

    history.add(
        "B"
    )

    history.add(
        "C"
    )

    history.add(
        "D"
    )

    assert (
        history.size
        == 3
    )

    assert (
        history.oldest
        == "B"
    )

    assert (
        history.latest
        == "D"
    )


def test_is_full() -> None:
    """
    Deve identificar
    histórico cheio.
    """

    history = (
        MonitoringHistory(
            max_size=2,
        )
    )

    history.add(
        "A"
    )

    history.add(
        "B"
    )

    assert (
        history.is_full
        is True
    )


def test_clone() -> None:
    """
    Deve clonar o
    histórico.
    """

    history = (
        MonitoringHistory(
            max_size=10,
        )
    )

    history.add(
        "A"
    )

    history.add(
        "B"
    )

    clone = (
        history.clone()
    )

    assert (
        clone
        is not history
    )

    assert (
        clone.records
        == history.records
    )

    assert (
        clone.max_size
        == history.max_size
    )

    assert (
        clone.created_at
        == history.created_at
    )


def test_clone_independent() -> None:
    """
    Clone deve ser
    independente.
    """

    history = (
        MonitoringHistory()
    )

    history.add(
        "A"
    )

    clone = (
        history.clone()
    )

    clone.add(
        "B"
    )

    assert (
        history.size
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

    history = (
        MonitoringHistory()
    )

    assert (
        history.created_at
        is not None
    )


def test_default_max_size() -> None:
    """
    Deve utilizar
    tamanho padrão.
    """

    history = (
        MonitoringHistory()
    )

    assert (
        history.max_size
        == 100
    )


