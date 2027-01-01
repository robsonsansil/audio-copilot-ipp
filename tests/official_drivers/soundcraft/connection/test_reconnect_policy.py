"""
Audio Copilot

Official Driver Plugin
Soundcraft

Tests for Reconnect Policy.
"""

from src.official_drivers.soundcraft.connection.reconnect_policy import (
    ReconnectPolicy,
)


def test_default_values():
    policy = ReconnectPolicy()

    assert policy.enabled is True
    assert policy.max_attempts == 5
    assert policy.retry_interval == 5.0
    assert policy.exponential_backoff is True
    assert policy.backoff_factor == 2.0
    assert policy.attempts == 0


def test_can_retry_initially():
    policy = ReconnectPolicy()

    assert policy.can_retry is True


def test_register_attempt():
    policy = ReconnectPolicy()

    policy.register_attempt()

    assert policy.attempts == 1


def test_register_attempt_until_limit():
    policy = ReconnectPolicy(max_attempts=3)

    policy.register_attempt()
    policy.register_attempt()
    policy.register_attempt()
    policy.register_attempt()

    assert policy.attempts == 3
    assert policy.can_retry is False


def test_disabled_policy_cannot_retry():
    policy = ReconnectPolicy(enabled=False)

    assert policy.can_retry is False

    policy.register_attempt()

    assert policy.attempts == 0


def test_reset_attempts():
    policy = ReconnectPolicy()

    policy.register_attempt()
    policy.register_attempt()

    assert policy.attempts == 2

    policy.reset()

    assert policy.attempts == 0
    assert policy.can_retry is True


def test_current_interval_without_attempts():
    policy = ReconnectPolicy()

    assert policy.current_interval() == 5.0


def test_current_interval_without_exponential_backoff():
    policy = ReconnectPolicy(exponential_backoff=False)

    policy.register_attempt()
    policy.register_attempt()

    assert policy.current_interval() == 5.0


def test_current_interval_with_exponential_backoff():
    policy = ReconnectPolicy()

    policy.register_attempt()
    assert policy.current_interval() == 5.0

    policy.register_attempt()
    assert policy.current_interval() == 10.0

    policy.register_attempt()
    assert policy.current_interval() == 20.0


def test_custom_backoff_factor():
    policy = ReconnectPolicy(
        retry_interval=2.0,
        backoff_factor=3.0,
    )

    policy.register_attempt()
    policy.register_attempt()

    assert policy.current_interval() == 6.0


def test_repr():
    policy = ReconnectPolicy()

    text = repr(policy)

    assert "ReconnectPolicy" in text
    assert "enabled=True" in text
    assert "attempts=0" in text
    assert "max_attempts=5" in text
