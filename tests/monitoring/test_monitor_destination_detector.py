"""
Testes do
MonitorDestinationDetector.
"""

from monitoring.monitor_destination_detector import (
    MonitorDestinationDetector,
)
from monitoring.monitor_destination_repository import (
    MonitorDestinationRepository,
)


def test_detect_empty_snapshot() -> None:
    """
    Deve retornar um
    repositório vazio
    quando o Snapshot
    estiver vazio.
    """

    detector = (
        MonitorDestinationDetector()
    )

    repository = (
        detector.detect(
            {},
        )
    )

    assert isinstance(
        repository,
        MonitorDestinationRepository,
    )

    assert (
        repository.count()
        == 0
    )


def test_detect_none_snapshot() -> None:
    """
    Deve retornar um
    repositório vazio
    quando receber None.
    """

    detector = (
        MonitorDestinationDetector()
    )

    repository = (
        detector.detect(
            None,
        )
    )

    assert isinstance(
        repository,
        MonitorDestinationRepository,
    )

    assert (
        repository.count()
        == 0
    )


def test_detect_returns_repository() -> None:
    """
    Deve sempre retornar um
    MonitorDestinationRepository.
    """

    detector = (
        MonitorDestinationDetector()
    )

    repository = (
        detector.detect(
            {
                "destinations": [],
            },
        )
    )

    assert isinstance(
        repository,
        MonitorDestinationRepository,
    )


def test_detect_empty_destination_list() -> None:
    """
    Deve aceitar uma lista
    vazia de destinos.
    """

    detector = (
        MonitorDestinationDetector()
    )

    repository = (
        detector.detect(
            {
                "destinations": [],
            },
        )
    )

    assert (
        repository.count()
        == 0
    )


def test_detector_instance() -> None:
    """
    Deve permitir criar
    uma instância do
    detector.
    """

    detector = (
        MonitorDestinationDetector()
    )

    assert (
        detector
        is not None
    )


def test_detect_without_destinations_key() -> None:
    """
    Deve aceitar um
    Snapshot sem a chave
    'destinations'.
    """

    detector = (
        MonitorDestinationDetector()
    )

    repository = (
        detector.detect(
            {
                "console": "Ui24R",
            },
        )
    )

    assert (
        repository.count()
        == 0
    )


def test_detect_is_idempotent() -> None:
    """
    Deve produzir o mesmo
    resultado para a mesma
    entrada.
    """

    detector = (
        MonitorDestinationDetector()
    )

    snapshot = {
        "destinations": [],
    }

    first = (
        detector.detect(
            snapshot,
        )
    )

    second = (
        detector.detect(
            snapshot,
        )
    )

    assert (
        first.count()
        == second.count()
    )


