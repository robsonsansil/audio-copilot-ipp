"""
Audio Copilot 

Testes do
Processor.
"""

from processors.processor import (
    Processor,
)

from processors.processor_category import (
    ProcessorCategory,
)

from processors.processor_parameter import (
    ProcessorParameter,
)

from processors.processor_type import (
    ProcessorType,
)


def create_processor() -> Processor:
    """
    Cria um processador
    padrão para os testes.
    """

    return Processor(
        name="EQ Vocal",
        processor_type=(
            ProcessorType.EQUALIZER
        ),
        category=(
            ProcessorCategory.EQUALIZATION
        ),
        enabled=True,
        bypass=False,
        available=True,
        parameters=[
            ProcessorParameter(
                name="Gain",
                value=2.5,
                unit="dB",
                minimum=-18.0,
                maximum=18.0,
                default=0.0,
            ),
        ],
    )


def test_name() -> None:
    """
    Deve armazenar
    corretamente o nome.
    """

    processor = (
        create_processor()
    )

    assert (
        processor.name
        == "EQ Vocal"
    )


def test_processor_type() -> None:
    """
    Deve armazenar
    corretamente o tipo.
    """

    processor = (
        create_processor()
    )

    assert (
        processor.processor_type
        == ProcessorType.EQUALIZER
    )


def test_category() -> None:
    """
    Deve armazenar
    corretamente a categoria.
    """

    processor = (
        create_processor()
    )

    assert (
        processor.category
        == ProcessorCategory.EQUALIZATION
    )


def test_enabled() -> None:
    """
    Deve armazenar
    corretamente o estado
    habilitado.
    """

    processor = (
        create_processor()
    )

    assert (
        processor.enabled
        is True
    )


def test_bypass() -> None:
    """
    Deve armazenar
    corretamente o estado
    de bypass.
    """

    processor = (
        create_processor()
    )

    assert (
        processor.bypass
        is False
    )


def test_available() -> None:
    """
    Deve armazenar
    corretamente a
    disponibilidade.
    """

    processor = (
        create_processor()
    )

    assert (
        processor.available
        is True
    )


def test_parameters() -> None:
    """
    Deve armazenar
    corretamente os
    parâmetros.
    """

    processor = (
        create_processor()
    )

    assert (
        len(
            processor.parameters
        )
        == 1
    )

    assert (
        processor.parameters[0].name
        == "Gain"
    )


def test_is_enabled() -> None:
    """
    Deve informar quando
    o processador está
    habilitado.
    """

    processor = (
        create_processor()
    )

    assert (
        processor.is_enabled()
        is True
    )


def test_is_bypassed() -> None:
    """
    Deve informar quando
    o processador está
    em bypass.
    """

    processor = (
        create_processor()
    )

    assert (
        processor.is_bypassed()
        is False
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    processor = (
        create_processor()
    )

    assert isinstance(
        processor,
        Processor,
    )


