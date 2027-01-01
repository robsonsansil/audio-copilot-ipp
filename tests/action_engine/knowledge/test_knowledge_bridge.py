"""
Tests for KnowledgeBridge.
"""

from __future__ import annotations

from action_engine.knowledge.knowledge_bridge import KnowledgeBridge


def test_create_knowledge_bridge() -> None:
    """Deve criar um KnowledgeBridge."""
    bridge = KnowledgeBridge()

    assert isinstance(bridge, KnowledgeBridge)


def test_get_equipment_returns_none() -> None:
    """get_equipment() deve retornar None por padrão."""
    bridge = KnowledgeBridge()

    result = bridge.get_equipment("SM58")

    assert result is None


def test_get_category_returns_none() -> None:
    """get_category() deve retornar None por padrão."""
    bridge = KnowledgeBridge()

    result = bridge.get_category("Microphone")

    assert result is None


def test_get_application_returns_none() -> None:
    """get_application() deve retornar None por padrão."""
    bridge = KnowledgeBridge()

    result = bridge.get_application("Vocal")

    assert result is None


def test_get_recommendation_returns_none() -> None:
    """get_recommendation() deve retornar None por padrão."""
    bridge = KnowledgeBridge()

    result = bridge.get_recommendation("HPF")

    assert result is None


def test_get_profile_returns_none() -> None:
    """get_profile() deve retornar None por padrão."""
    bridge = KnowledgeBridge()

    result = bridge.get_profile("Speech")

    assert result is None


def test_supports_phantom_returns_false() -> None:
    """supports_phantom() deve retornar False por padrão."""
    bridge = KnowledgeBridge()

    result = bridge.supports_phantom("SM58")

    assert result is False


def test_repr() -> None:
    """Valida repr()."""
    bridge = KnowledgeBridge()

    assert repr(bridge) == "KnowledgeBridge()"


