"""
Testes do AudioBusDetector.
"""

from routing.audio_bus_detector import (
    AudioBusDetector,
)
from routing.audio_bus_repository import (
    AudioBusRepository,
)


def test_detect_empty_snapshot() -> None:
    """
    Deve retornar um
    repositório vazio
    quando o Snapshot
    estiver vazio.
    """

    detector = (
        AudioBusDetector()
    )

    repository = (
        detector.detect(
            {},
        )
    )

    assert isinstance(
        repository,
        AudioBusRepository,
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
        AudioBusDetector()
    )

    repository = (
        detector.detect(
            None,
        )
    )

    assert isinstance(
        repository,
        AudioBusRepository,
    )

    assert (
        repository.count()
        == 0
    )


def test_detect_returns_repository() -> None:
    """
    Deve sempre retornar um
    AudioBusRepository.
    """

    detector = (
        AudioBusDetector()
    )

    repository = (
        detector.detect(
            {
                "buses": [],
            },
        )
    )

    assert isinstance(
        repository,
        AudioBusRepository,
    )


def test_detect_empty_bus_list() -> None:
    """
    Deve aceitar uma lista
    vazia de barramentos.
    """

    detector = (
        AudioBusDetector()
    )

    repository = (
        detector.detect(
            {
                "buses": [],
            },
        )
    )

    assert (
        repository.is_empty()
        is True
    )


def test_detector_instance() -> None:
    """
    Deve permitir criar uma
    instância do detector.
    """

    detector = (
        AudioBusDetector()
    )

    assert (
        detector
        is not None
    )


def test_detect_without_buses_key() -> None:
    """
    Deve aceitar um Snapshot
    sem a chave 'buses'.
    """

    detector = (
        AudioBusDetector()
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
        AudioBusDetector()
    )

    snapshot = {
        "buses": [],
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


