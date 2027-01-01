"""
Audio Copilot

Testes do
ProcessorSnapshot.
"""

from console_snapshot.processor_snapshot import (
    ProcessorSnapshot,
)


def test_default_processor_id() -> None:
    """
    Deve iniciar com
    identificador
    igual a zero.
    """

    processor = (
        ProcessorSnapshot()
    )

    assert (
        processor.processor_id
        == 0
    )


def test_default_name() -> None:
    """
    Deve iniciar sem
    nome.
    """

    processor = (
        ProcessorSnapshot()
    )

    assert (
        processor.name
        == ""
    )


def test_default_processor_type() -> None:
    """
    Deve iniciar sem
    tipo.
    """

    processor = (
        ProcessorSnapshot()
    )

    assert (
        processor.processor_type
        == ""
    )


def test_default_enabled() -> None:
    """
    Deve iniciar
    habilitado.
    """

    processor = (
        ProcessorSnapshot()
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
        ProcessorSnapshot()
    )

    assert (
        processor.bypass
        is False
    )


def test_default_input_level() -> None:
    """
    Deve iniciar com
    nível de entrada
    zerado.
    """

    processor = (
        ProcessorSnapshot()
    )

    assert (
        processor.input_level
        == 0.0
    )


def test_default_output_level() -> None:
    """
    Deve iniciar com
    nível de saída
    zerado.
    """

    processor = (
        ProcessorSnapshot()
    )

    assert (
        processor.output_level
        == 0.0
    )


def test_default_parameters() -> None:
    """
    Deve iniciar sem
    parâmetros.
    """

    processor = (
        ProcessorSnapshot()
    )

    assert (
        processor.parameters
        == {}
    )


def test_default_inputs() -> None:
    """
    Deve iniciar sem
    entradas.
    """

    processor = (
        ProcessorSnapshot()
    )

    assert (
        processor.inputs
        == {}
    )


def test_default_outputs() -> None:
    """
    Deve iniciar sem
    saídas.
    """

    processor = (
        ProcessorSnapshot()
    )

    assert (
        processor.outputs
        == {}
    )


def test_default_metadata() -> None:
    """
    Deve iniciar sem
    metadados.
    """

    processor = (
        ProcessorSnapshot()
    )

    assert (
        processor.metadata
        == {}
    )


def test_custom_values() -> None:
    """
    Deve aceitar
    valores
    personalizados.
    """

    processor = (
        ProcessorSnapshot(
            processor_id=3,
            name="Master EQ",
            processor_type="Equalizer",
            enabled=False,
            bypass=True,
            input_level=-6.0,
            output_level=-2.5,
            parameters={
                "gain": 3,
            },
            inputs={
                "L": True,
            },
            outputs={
                "R": True,
            },
            metadata={
                "system": "PA",
            },
        )
    )

    assert (
        processor.processor_id
        == 3
    )

    assert (
        processor.name
        == "Master EQ"
    )

    assert (
        processor.processor_type
        == "Equalizer"
    )

    assert (
        processor.enabled
        is False
    )

    assert (
        processor.bypass
        is True
    )

    assert (
        processor.input_level
        == -6.0
    )

    assert (
        processor.output_level
        == -2.5
    )

    assert (
        processor.parameters
        == {
            "gain": 3,
        }
    )

    assert (
        processor.inputs
        == {
            "L": True,
        }
    )

    assert (
        processor.outputs
        == {
            "R": True,
        }
    )

    assert (
        processor.metadata
        == {
            "system": "PA",
        }
    )


def test_reset() -> None:
    """
    Deve restaurar os
    valores padrão.
    """

    processor = (
        ProcessorSnapshot(
            processor_id=5,
            name="Limiter",
            processor_type="Limiter",
            enabled=False,
            bypass=True,
            input_level=-8.0,
            output_level=-4.0,
        )
    )

    processor.parameters[
        "threshold"
    ] = -2

    processor.inputs[
        "In1"
    ] = True

    processor.outputs[
        "Out1"
    ] = True

    processor.metadata[
        "test"
    ] = True

    processor.reset()

    assert (
        processor.processor_id
        == 5
    )

    assert (
        processor.name
        == ""
    )

    assert (
        processor.processor_type
        == ""
    )

    assert (
        processor.enabled
        is True
    )

    assert (
        processor.bypass
        is False
    )

    assert (
        processor.input_level
        == 0.0
    )

    assert (
        processor.output_level
        == 0.0
    )

    assert (
        processor.parameters
        == {}
    )

    assert (
        processor.inputs
        == {}
    )

    assert (
        processor.outputs
        == {}
    )

    assert (
        processor.metadata
        == {}
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    processor = (
        ProcessorSnapshot()
    )

    assert isinstance(
        processor,
        ProcessorSnapshot,
    )


