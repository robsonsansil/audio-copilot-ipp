"""
Audio Copilot

Official Driver Plugin
Midas

Tests for reconnect policy.
"""

from src.official_drivers.midas.connection.reconnect_policy import (
    MidasReconnectPolicy,
)


def test_default_values() -> None:
    """
    Deve inicializar a política com os valores padrão.
    """

    policy = MidasReconnectPolicy()

    assert policy.enabled is True
    assert policy.max_attempts == 5
    assert policy.retry_interval == 5.0
    assert policy.attempts == 0


def test_register_attempt() -> None:
    """
    Deve registrar uma tentativa de reconexão.
    """

    policy = MidasReconnectPolicy()

    policy.register_attempt()

    assert policy.attempts == 1


def test_reset() -> None:
    """
    Deve reiniciar o contador de tentativas.
    """

    policy = MidasReconnectPolicy()

    policy.register_attempt()
    policy.register_attempt()

    assert policy.attempts == 2

    policy.reset()

    assert policy.attempts == 0


def test_can_retry_when_enabled() -> None:
    """
    Deve permitir nova tentativa quando abaixo do limite.
    """

    policy = MidasReconnectPolicy()

    assert policy.can_retry() is True


def test_can_retry_when_limit_reached() -> None:
    """
    Não deve permitir nova tentativa após atingir o limite.
    """

    policy = MidasReconnectPolicy()

    for _ in range(policy.max_attempts):
        policy.register_attempt()

    assert policy.can_retry() is False


def test_has_exceeded_attempts() -> None:
    """
    Deve indicar quando o limite foi atingido.
    """

    policy = MidasReconnectPolicy()

    for _ in range(policy.max_attempts):
        policy.register_attempt()

    assert policy.has_exceeded_attempts() is True


def test_is_enabled() -> None:
    """
    Deve indicar que a política está habilitada.
    """

    policy = MidasReconnectPolicy()

    assert policy.is_enabled() is True


def test_disabled_policy() -> None:
    """
    Não deve permitir novas tentativas quando desabilitada.
    """

    policy = MidasReconnectPolicy(
        enabled=False,
    )

    assert policy.is_enabled() is False
    assert policy.can_retry() is False


def test_repr() -> None:
    """
    Deve gerar representação textual.
    """

    policy = MidasReconnectPolicy()

    text = repr(policy)

    assert "MidasReconnectPolicy" in text
    assert "enabled=True" in text
    assert "attempts=0" in text
    assert "max_attempts=5" in text
