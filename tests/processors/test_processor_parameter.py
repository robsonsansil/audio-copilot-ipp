"""
Audio Copilot 

Testes do
ProcessorParameter.
"""

from processors.processor_parameter import (
    ProcessorParameter,
)


def create_parameter() -> (
    ProcessorParameter
):
    """
    Cria um parâmetro
    padrão para os testes.
    """

    return (
        ProcessorParameter(
            name="Threshold",
            value=-18.0,
            unit="dB",
            minimum=-60.0,
            maximum=10.0,
            default=-20.0,
        )
    )


def test_name() -> None:
    """
    Deve armazenar
    corretamente o nome.
    """

    parameter = (
        create_parameter()
    )

    assert (
        parameter.name
        == "Threshold"
    )


def test_value() -> None:
    """
    Deve armazenar
    corretamente o valor.
    """

    parameter = (
        create_parameter()
    )

    assert (
        parameter.value
        == -18.0
    )


def test_unit() -> None:
    """
    Deve armazenar
    corretamente a unidade.
    """

    parameter = (
        create_parameter()
    )

    assert (
        parameter.unit
        == "dB"
    )


def test_minimum() -> None:
    """
    Deve armazenar
    corretamente o valor
    mínimo.
    """

    parameter = (
        create_parameter()
    )

    assert (
        parameter.minimum
        == -60.0
    )


def test_maximum() -> None:
    """
    Deve armazenar
    corretamente o valor
    máximo.
    """

    parameter = (
        create_parameter()
    )

    assert (
        parameter.maximum
        == 10.0
    )


def test_default() -> None:
    """
    Deve armazenar
    corretamente o valor
    padrão.
    """

    parameter = (
        create_parameter()
    )

    assert (
        parameter.default
        == -20.0
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    parameter = (
        create_parameter()
    )

    assert isinstance(
        parameter,
        ProcessorParameter,
    )


