"""
Tests

Official Driver Plugin
Yamaha

Console information model.
"""

from src.official_drivers.yamaha.models.console_info import (
    ConsoleInfo,
)


def test_should_create_console_info() -> None:
    """
    Deve criar um modelo de informaÃ§Ãµes da console.
    """

    info = ConsoleInfo()

    assert isinstance(info, ConsoleInfo)


def test_should_create_with_default_values() -> None:
    """
    Deve criar o modelo com os valores padrÃ£o.
    """

    info = ConsoleInfo()

    assert info.manufacturer == "Yamaha"
    assert info.family == ""
    assert info.model == ""
    assert info.firmware_version == ""
    assert info.serial_number == ""
    assert info.hostname == ""
    assert info.ip_address == ""


def test_should_create_with_custom_values() -> None:
    """
    Deve criar o modelo com valores informados.
    """

    info = ConsoleInfo(
        family="DM Series",
        model="DM7",
        firmware_version="1.2.0",
        serial_number="123456789",
        hostname="DM7-FOH",
        ip_address="192.168.0.10",
    )

    assert info.manufacturer == "Yamaha"
    assert info.family == "DM Series"
    assert info.model == "DM7"
    assert info.firmware_version == "1.2.0"
    assert info.serial_number == "123456789"
    assert info.hostname == "DM7-FOH"
    assert info.ip_address == "192.168.0.10"


def test_should_not_be_identified_when_model_is_empty() -> None:
    """
    não deve estar identificada quando o modelo estiver vazio.
    """

    info = ConsoleInfo()

    assert info.identified is False


def test_should_be_identified_when_model_exists() -> None:
    """
    Deve estar identificada quando existir um modelo.
    """

    info = ConsoleInfo(model="DM7")

    assert info.identified is True


def test_should_have_string_representation() -> None:
    """
    Deve possuir representaÃ§Ã£o textual.
    """

    info = ConsoleInfo(
        family="DM Series",
        model="DM7",
    )

    representation = repr(info)

    assert "ConsoleInfo" in representation
    assert "manufacturer='Yamaha'" in representation
    assert "family='DM Series'" in representation
    assert "model='DM7'" in representation

