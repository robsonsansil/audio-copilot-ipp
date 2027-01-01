"""
Tests

Audio Copilot

Device Discovery Engine

ProtocolType enumeration.
"""

from src.discovery.enums.protocol_type import ProtocolType


def test_protocol_type_is_enum() -> None:
    """
    Garante que ProtocolType possua todos os protocolos esperados.
    """

    assert len(ProtocolType) == 7


def test_udp_broadcast() -> None:
    assert ProtocolType.UDP_BROADCAST.value == "udp_broadcast"


def test_udp_unicast() -> None:
    assert ProtocolType.UDP_UNICAST.value == "udp_unicast"


def test_multicast() -> None:
    assert ProtocolType.MULTICAST.value == "multicast"


def test_mdns() -> None:
    assert ProtocolType.MDNS.value == "mdns"


def test_ssdp() -> None:
    assert ProtocolType.SSDP.value == "ssdp"


def test_manual() -> None:
    assert ProtocolType.MANUAL.value == "manual"


def test_proprietary() -> None:
    assert ProtocolType.PROPRIETARY.value == "proprietary"


def test_str_returns_value() -> None:
    """
    __str__ deve retornar o valor textual do enum.
    """

    assert str(ProtocolType.UDP_BROADCAST) == "udp_broadcast"
    assert str(ProtocolType.PROPRIETARY) == "proprietary"

