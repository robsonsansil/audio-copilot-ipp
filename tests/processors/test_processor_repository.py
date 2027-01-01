"""
Audio Copilot 

Testes do
ProcessorRepository.
"""

from processors.processor import (
    Processor,
)

from processors.processor_category import (
    ProcessorCategory,
)

from processors.processor_repository import (
    ProcessorRepository,
)

from processors.processor_type import (
    ProcessorType,
)


def create_processor(
    name: str,
) -> Processor:
    """
    Cria um processador
    para os testes.
    """

    return Processor(
        name=name,
        processor_type=(
            ProcessorType.EQUALIZER
        ),
        category=(
            ProcessorCategory.EQUALIZATION
        ),
    )


def create_repository(
) -> ProcessorRepository:
    """
    Cria um repositório
    preenchido.
    """

    repository = (
        ProcessorRepository()
    )

    repository.add(
        create_processor(
            "EQ Vocal",
        ),
    )

    repository.add(
        create_processor(
            "Compressor Vocal",
        ),
    )

    repository.add(
        create_processor(
            "Gate Vocal",
        ),
    )

    return repository


def test_add() -> None:
    """
    Deve adicionar um
    processador.
    """

    repository = (
        ProcessorRepository()
    )

    repository.add(
        create_processor(
            "EQ Vocal",
        ),
    )

    assert (
        repository.count()
        == 1
    )


def test_count() -> None:
    """
    Deve retornar a
    quantidade correta.
    """

    repository = (
        create_repository()
    )

    assert (
        repository.count()
        == 3
    )


def test_get_all() -> None:
    """
    Deve retornar todos
    os processadores.
    """

    repository = (
        create_repository()
    )

    processors = (
        repository.get_all()
    )

    assert (
        len(
            processors
        )
        == 3
    )


def test_get_by_name() -> None:
    """
    Deve localizar um
    processador pelo nome.
    """

    repository = (
        create_repository()
    )

    processor = (
        repository.get_by_name(
            "Compressor Vocal",
        )
    )

    assert (
        processor
        is not None
    )

    assert (
        processor.name
        == "Compressor Vocal"
    )


def test_get_by_name_not_found(
) -> None:
    """
    Deve retornar None
    quando não encontrar.
    """

    repository = (
        create_repository()
    )

    processor = (
        repository.get_by_name(
            "Inexistente",
        )
    )

    assert (
        processor
        is None
    )


def test_get_by_type() -> None:
    """
    Deve retornar os
    processadores do tipo.
    """

    repository = (
        create_repository()
    )

    processors = (
        repository.get_by_type(
            ProcessorType.EQUALIZER,
        )
    )

    assert (
        len(
            processors
        )
        == 3
    )


def test_clear() -> None:
    """
    Deve remover todos
    os processadores.
    """

    repository = (
        create_repository()
    )

    repository.clear()

    assert (
        repository.count()
        == 0
    )


def test_is_empty() -> None:
    """
    Deve informar quando
    estiver vazio.
    """

    repository = (
        ProcessorRepository()
    )

    assert (
        repository.is_empty()
        is True
    )


def test_is_not_empty() -> None:
    """
    Deve informar quando
    possuir processadores.
    """

    repository = (
        create_repository()
    )

    assert (
        repository.is_empty()
        is False
    )


