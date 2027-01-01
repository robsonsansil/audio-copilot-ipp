"""
Audio Copilot 

Testes do
ProcessorMapper.
"""

from processors.processor import (
    Processor,
)

from processors.processor_mapper import (
    ProcessorMapper,
)

from processors.processor_repository import (
    ProcessorRepository,
)


def test_map_empty_snapshot() -> None:
    """
    Deve aceitar um
    Snapshot vazio.
    """

    mapper = (
        ProcessorMapper()
    )

    repository = (
        mapper.map(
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


def test_map_empty_processor_list() -> None:
    """
    Deve aceitar uma lista
    vazia de processadores.
    """

    mapper = (
        ProcessorMapper()
    )

    repository = (
        mapper.map(
            {
                "processors": [],
            },
        )
    )

    assert (
        repository.count()
        == 0
    )


def test_map_without_processors_key() -> None:
    """
    Deve aceitar um
    Snapshot sem a chave
    'processors'.
    """

    mapper = (
        ProcessorMapper()
    )

    repository = (
        mapper.map(
            {
                "console": "Ui24R",
            },
        )
    )

    assert (
        repository.count()
        == 0
    )


def test_map_returns_repository() -> None:
    """
    Deve retornar um
    ProcessorRepository.
    """

    mapper = (
        ProcessorMapper()
    )

    repository = (
        mapper.map(
            {},
        )
    )

    assert isinstance(
        repository,
        ProcessorRepository,
    )


def test_create_processor() -> None:
    """
    Deve criar um
    Processor.
    """

    mapper = (
        ProcessorMapper()
    )

    processor = (
        mapper.create(
            name="EQ Vocal",
        )
    )

    assert isinstance(
        processor,
        Processor,
    )

    assert (
        processor.name
        == "EQ Vocal"
    )


def test_map_is_idempotent() -> None:
    """
    Deve produzir o mesmo
    resultado para a mesma
    entrada.
    """

    mapper = (
        ProcessorMapper()
    )

    snapshot = {
        "processors": [],
    }

    first = (
        mapper.map(
            snapshot,
        )
    )

    second = (
        mapper.map(
            snapshot,
        )
    )

    assert (
        first.count()
        == second.count()
    )


def test_repository_starts_empty() -> None:
    """
    Deve iniciar sem
    processadores quando
    não houver dados.
    """

    mapper = (
        ProcessorMapper()
    )

    repository = (
        mapper.map(
            {},
        )
    )

    assert (
        repository.is_empty()
    )


def test_create_returns_processor() -> None:
    """
    Deve retornar uma
    instância válida de
    Processor.
    """

    mapper = (
        ProcessorMapper()
    )

    processor = (
        mapper.create(
            name="Compressor Vocal",
        )
    )

    assert isinstance(
        processor,
        Processor,
    )


