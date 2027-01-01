"""
Audio Copilot 

Testes do
ProcessorFactory.
"""

from processors.processor import (
    Processor,
)

from processors.processor_category import (
    ProcessorCategory,
)

from processors.processor_factory import (
    ProcessorFactory,
)

from processors.processor_parameter import (
    ProcessorParameter,
)

from processors.processor_type import (
    ProcessorType,
)


def test_create_processor() -> None:
    """
    Deve criar um
    Processor válido.
    """

    processor = (
        ProcessorFactory.create(
            name="EQ Vocal",
            processor_type=(
                ProcessorType.EQUALIZER
            ),
            category=(
                ProcessorCategory.EQUALIZATION
            ),
        )
    )

    assert isinstance(
        processor,
        Processor,
    )


def test_name() -> None:
    """
    Deve armazenar
    corretamente o nome.
    """

    processor = (
        ProcessorFactory.create(
            name="EQ Vocal",
            processor_type=(
                ProcessorType.EQUALIZER
            ),
            category=(
                ProcessorCategory.EQUALIZATION
            ),
        )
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
        ProcessorFactory.create(
            name="EQ Vocal",
            processor_type=(
                ProcessorType.EQUALIZER
            ),
            category=(
                ProcessorCategory.EQUALIZATION
            ),
        )
    )

    assert (
        processor.processor_type
        == ProcessorType.EQUALIZER
    )


def test_category() -> None:
    """
    Deve armazenar
    corretamente a
    categoria.
    """

    processor = (
        ProcessorFactory.create(
            name="EQ Vocal",
            processor_type=(
                ProcessorType.EQUALIZER
            ),
            category=(
                ProcessorCategory.EQUALIZATION
            ),
        )
    )

    assert (
        processor.category
        == ProcessorCategory.EQUALIZATION
    )


def test_default_enabled() -> None:
    """
    Deve iniciar
    habilitado.
    """

    processor = (
        ProcessorFactory.create(
            name="EQ Vocal",
            processor_type=(
                ProcessorType.EQUALIZER
            ),
            category=(
                ProcessorCategory.EQUALIZATION
            ),
        )
    )

    assert (
        processor.enabled
        is True
    )


def test_default_bypass() -> None:
    """
    Deve iniciar
    sem bypass.
    """

    processor = (
        ProcessorFactory.create(
            name="EQ Vocal",
            processor_type=(
                ProcessorType.EQUALIZER
            ),
            category=(
                ProcessorCategory.EQUALIZATION
            ),
        )
    )

    assert (
        processor.bypass
        is False
    )


def test_default_available() -> None:
    """
    Deve iniciar
    disponível.
    """

    processor = (
        ProcessorFactory.create(
            name="EQ Vocal",
            processor_type=(
                ProcessorType.EQUALIZER
            ),
            category=(
                ProcessorCategory.EQUALIZATION
            ),
        )
    )

    assert (
        processor.available
        is True
    )


def test_default_parameters() -> None:
    """
    Deve iniciar com
    lista vazia de
    parâmetros.
    """

    processor = (
        ProcessorFactory.create(
            name="EQ Vocal",
            processor_type=(
                ProcessorType.EQUALIZER
            ),
            category=(
                ProcessorCategory.EQUALIZATION
            ),
        )
    )

    assert (
        processor.parameters
        == []
    )


def test_custom_parameters() -> None:
    """
    Deve aceitar uma
    lista personalizada
    de parâmetros.
    """

    parameter = (
        ProcessorParameter(
            name="Gain",
            value=2.0,
            unit="dB",
            minimum=-18.0,
            maximum=18.0,
            default=0.0,
        )
    )

    processor = (
        ProcessorFactory.create(
            name="EQ Vocal",
            processor_type=(
                ProcessorType.EQUALIZER
            ),
            category=(
                ProcessorCategory.EQUALIZATION
            ),
            parameters=[
                parameter,
            ],
        )
    )

    assert (
        len(
            processor.parameters
        )
        == 1
    )

    assert (
        processor.parameters[0]
        == parameter
    )


