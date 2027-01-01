"""
Audio Copilot 

Testes do
ConsoleInfo.
"""

from discovery.console_info import (
    ConsoleInfo,
)


def create_console_info() -> (
    ConsoleInfo
):
    """
    Cria uma instância
    padrão para os
    testes.
    """

    return ConsoleInfo(
        manufacturer=(
            "Soundcraft"
        ),
        model="Ui24R",
        firmware="3.4.5",
    )


def test_manufacturer() -> None:
    """
    Deve armazenar
    corretamente o
    fabricante.
    """

    info = (
        create_console_info()
    )

    assert (
        info.manufacturer
        == "Soundcraft"
    )


def test_model() -> None:
    """
    Deve armazenar
    corretamente o
    modelo.
    """

    info = (
        create_console_info()
    )

    assert (
        info.model
        == "Ui24R"
    )


def test_firmware() -> None:
    """
    Deve armazenar
    corretamente o
    firmware.
    """

    info = (
        create_console_info()
    )

    assert (
        info.firmware
        == "3.4.5"
    )


def test_default_values() -> None:
    """
    Deve possuir
    valores padrão
    quando omitidos.
    """

    info = (
        ConsoleInfo()
    )

    assert (
        info.manufacturer
        == ""
    )

    assert (
        info.model
        == ""
    )

    assert (
        info.firmware
        == ""
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    info = (
        create_console_info()
    )

    assert isinstance(
        info,
        ConsoleInfo,
    )


