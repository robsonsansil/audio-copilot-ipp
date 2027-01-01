"""
Audio Copilot

Official Driver Plugin
Yamaha

Tests for device identifier.
"""

from src.official_drivers.yamaha.constants import (
    MANUFACTURER,
)
from src.official_drivers.yamaha.discovery.device_identifier import (
    DeviceIdentifier,
)
from src.official_drivers.yamaha.discovery.discovery_result import (
    DiscoveryResult,
)


def test_identify_returns_same_result() -> None:
    """
    Deve retornar o mesmo objeto recebido.
    """

    identifier = DeviceIdentifier()

    result = DiscoveryResult(
        model="DM7",
        ip_address="192.168.0.10",
    )

    identified = identifier.identify(result)

    assert identified is result


def test_manufacturer() -> None:
    """
    Deve retornar o fabricante do resultado.
    """

    identifier = DeviceIdentifier()

    result = DiscoveryResult()

    assert identifier.manufacturer(result) == MANUFACTURER


def test_model() -> None:
    """
    Deve retornar o modelo informado.
    """

    identifier = DeviceIdentifier()

    result = DiscoveryResult(
        model="QL5",
    )

    assert identifier.model(result) == "QL5"


def test_is_identified_returns_true() -> None:
    """
    Deve indicar equipamento identificado.
    """

    identifier = DeviceIdentifier()

    result = DiscoveryResult(
        ip_address="10.0.0.1",
    )

    assert identifier.is_identified(result) is True


def test_is_identified_returns_false() -> None:
    """
    Deve indicar equipamento não identificado.
    """

    identifier = DeviceIdentifier()

    result = DiscoveryResult()

    assert identifier.is_identified(result) is False


def test_repr() -> None:
    """
    Deve gerar representaÃ§Ã£o textual.
    """

    identifier = DeviceIdentifier()

    assert repr(identifier) == "DeviceIdentifier()"

