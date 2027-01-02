"""
Tests

Soundcraft

Discovery Protocol.
"""

from src.official_drivers.soundcraft.discovery.discovery_protocol import (
    SoundcraftDiscoveryProtocol,
)


def test_discovery_protocol_instance() -> None:
    """
    Deve criar uma instância do protocolo.
    """
    protocol = SoundcraftDiscoveryProtocol()

    assert isinstance(
        protocol,
        SoundcraftDiscoveryProtocol,
    )
