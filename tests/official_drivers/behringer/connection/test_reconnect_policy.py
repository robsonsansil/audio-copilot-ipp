"""
Tests for Behringer reconnect policy.
"""

from src.official_drivers.behringer.connection.reconnect_policy import (
    BehringerReconnectPolicy,
)


def test_default_values():
    """Valida os valores padrão."""

    policy = BehringerReconnectPolicy()

    assert policy.enabled is True
    assert policy.max_attempts == 5
    assert policy.retry_interval == 5.0
    assert policy.current_attempt == 0


def test_can_retry_initially():
    """Valida que pode reconectar inicialmente."""

    policy = BehringerReconnectPolicy()

    assert policy.can_retry() is True


def test_next_attempt():
    """Valida registro de uma tentativa."""

    policy = BehringerReconnectPolicy()

    assert policy.next_attempt() is True
    assert policy.current_attempt == 1


def test_reaches_max_attempts():
    """Valida limite máximo de tentativas."""

    policy = BehringerReconnectPolicy()

    for _ in range(policy.max_attempts):
        assert policy.next_attempt() is True

    assert policy.current_attempt == policy.max_attempts
    assert policy.can_retry() is False


def test_next_attempt_after_limit():
    """Não deve permitir tentativa após atingir o limite."""

    policy = BehringerReconnectPolicy()

    for _ in range(policy.max_attempts):
        policy.next_attempt()

    assert policy.next_attempt() is False
    assert policy.current_attempt == policy.max_attempts


def test_disabled_policy():
    """Valida política desabilitada."""

    policy = BehringerReconnectPolicy(enabled=False)

    assert policy.can_retry() is False
    assert policy.next_attempt() is False
    assert policy.current_attempt == 0


def test_reset():
    """Valida reset da política."""

    policy = BehringerReconnectPolicy()

    policy.next_attempt()
    policy.next_attempt()

    assert policy.current_attempt == 2

    policy.reset()

    assert policy.current_attempt == 0
    assert policy.can_retry() is True


def test_remaining_attempts_initial():
    """Valida tentativas restantes no estado inicial."""

    policy = BehringerReconnectPolicy()

    assert policy.remaining_attempts == 5


def test_remaining_attempts_after_attempts():
    """Valida cálculo das tentativas restantes."""

    policy = BehringerReconnectPolicy()

    policy.next_attempt()
    policy.next_attempt()

    assert policy.remaining_attempts == 3


def test_remaining_attempts_never_negative():
    """Tentativas restantes nunca devem ser negativas."""

    policy = BehringerReconnectPolicy()

    for _ in range(policy.max_attempts + 3):
        policy.next_attempt()

    assert policy.remaining_attempts == 0
