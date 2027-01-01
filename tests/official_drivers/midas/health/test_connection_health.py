"""
Audio Copilot

Official Driver Plugin
Midas

Connection health tests.
"""

from src.official_drivers.midas.health.connection_health import (
    MidasConnectionHealth,
)


def create_health(
    **kwargs,
) -> MidasConnectionHealth:
    """
    Cria um estado de saúde da conexão para testes.
    """

    health = MidasConnectionHealth()

    health.connected = True
    health.heartbeat_ok = True
    health.latency_ms = 5.0
    health.packet_loss = 0.01

    for key, value in kwargs.items():
        setattr(
            health,
            key,
            value,
        )

    return health


def test_update_status_healthy() -> None:
    """
    Deve indicar que a conexão está saudável.
    """

    health = create_health()

    health.update_status()

    assert health.is_healthy() is True


def test_update_status_unhealthy() -> None:
    """
    Deve indicar que a conexão não está saudável.
    """

    health = create_health(
        packet_loss=0.10,
    )

    health.update_status()

    assert health.is_healthy() is False


def test_has_packet_loss() -> None:
    """
    Deve indicar quando existe perda de pacotes.
    """

    health = create_health(
        packet_loss=0.02,
    )

    assert health.has_packet_loss() is True


def test_has_no_packet_loss() -> None:
    """
    Deve indicar quando não existe perda de pacotes.
    """

    health = create_health(
        packet_loss=0.0,
    )

    assert health.has_packet_loss() is False


def test_reset() -> None:
    """
    Deve reiniciar os indicadores da conexão.
    """

    health = create_health()

    health.update_status()
    health.reset()

    assert health.connected is False
    assert health.heartbeat_ok is False
    assert health.latency_ms == 0.0
    assert health.packet_loss == 0.0
    assert health.healthy is False


def test_repr() -> None:
    """
    Deve retornar uma representação textual.
    """

    health = create_health()

    health.update_status()

    representation = repr(health)

    assert "MidasConnectionHealth" in representation
    assert "connected=True" in representation
    assert "healthy=True" in representation
    assert "latency_ms=5.0" in representation
    assert "packet_loss=0.01" in representation
