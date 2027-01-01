"""
Audio Copilot 

Testes do
ProcessorDetector.
"""

from processors.processor_detector import (
    ProcessorDetector,
)

from processors.processor_repository import (
    ProcessorRepository,
)


def test_detect_empty_snapshot() -> None:
    """
    Deve retornar um
    repositório vazio
    quando o Snapshot
    estiver vazio.
    """

    detector = (
        ProcessorDetector()
    )

    repository = (
        detector.detect(
            {},
        )
    )

    assert isinstance(
        repository,
        ProcessorRepository,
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
        ProcessorDetector()
    )

    repository = (
        detector.detect(
            None,
        )
    )

    assert isinstance(
        repository,
        ProcessorRepository,
    )

    assert (
        repository.count()
        == 0
    )


def test_detect_returns_repository() -> None:
    """
    Deve sempre retornar um
    ProcessorRepository.
    """

    detector = (
        ProcessorDetector()
    )

    repository = (
        detector.detect(
            {
                "processors": [],
            },
        )
    )

    assert isinstance(
        repository,
        ProcessorRepository,
    )


def test_detect_empty_processor_list() -> None:
    """
    Deve aceitar uma lista
    vazia de processadores.
    """

    detector = (
        ProcessorDetector()
    )

    repository = (
        detector.detect(
            {
                "processors": [],
            },
        )
    )

    assert (
        repository.count()
        == 0
    )


def test_detect_repository_starts_empty() -> None:
    """
    Deve iniciar sem
    processadores quando
    não houver dados.
    """

    detector = (
        ProcessorDetector()
    )

    repository = (
        detector.detect(
            {},
        )
    )

    assert (
        repository.is_empty()
    )


def test_detect_without_processors_key() -> None:
    """
    Deve aceitar um
    Snapshot sem a chave
    'processors'.
    """

    detector = (
        ProcessorDetector()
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
        ProcessorDetector()
    )

    snapshot = {
        "processors": [],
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


