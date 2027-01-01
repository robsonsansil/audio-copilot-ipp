"""
Tests for KnowledgeManager.
"""

from __future__ import annotations

from action_engine.knowledge.knowledge_bridge import KnowledgeBridge
from action_engine.knowledge.knowledge_manager import KnowledgeManager


def test_create_knowledge_manager() -> None:
    """Deve criar um KnowledgeManager."""
    manager = KnowledgeManager()

    assert isinstance(manager, KnowledgeManager)


def test_create_with_bridge() -> None:
    """Deve preservar a referência do KnowledgeBridge."""
    bridge = KnowledgeBridge()

    manager = KnowledgeManager(bridge)

    assert manager.bridge is bridge


def test_get_equipment_returns_none() -> None:
    """get_equipment() deve delegar ao bridge."""
    manager = KnowledgeManager()

    result = manager.get_equipment("SM58")

    assert result is None


def test_get_category_returns_none() -> None:
    """get_category() deve delegar ao bridge."""
    manager = KnowledgeManager()

    result = manager.get_category("Microphone")

    assert result is None


def test_get_application_returns_none() -> None:
    """get_application() deve delegar ao bridge."""
    manager = KnowledgeManager()

    result = manager.get_application("Vocal")

    assert result is None


def test_get_recommendation_returns_none() -> None:
    """get_recommendation() deve delegar ao bridge."""
    manager = KnowledgeManager()

    result = manager.get_recommendation("HPF")

    assert result is None


def test_get_profile_returns_none() -> None:
    """get_profile() deve delegar ao bridge."""
    manager = KnowledgeManager()

    result = manager.get_profile("Speech")

    assert result is None


def test_supports_phantom_returns_false() -> None:
    """supports_phantom() deve delegar ao bridge."""
    manager = KnowledgeManager()

    result = manager.supports_phantom("SM58")

    assert result is False


def test_preserve_bridge_reference() -> None:
    """Deve preservar a referência do bridge."""
    bridge = KnowledgeBridge()

    manager = KnowledgeManager(bridge)

    assert manager.bridge is bridge


def test_repr() -> None:
    """Valida repr()."""
    manager = KnowledgeManager()

    assert repr(manager) == "KnowledgeManager()"


