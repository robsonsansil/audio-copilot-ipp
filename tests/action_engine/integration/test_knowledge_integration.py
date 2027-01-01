"""
Audio Copilot

M2.10 — Final Integration Tests

Arquivo:
    test_knowledge_integration.py

Objetivo:
    Validar a integração da camada pública de conhecimento
    utilizada pelo Action Engine.

Todos os testes utilizam exclusivamente a API pública do
Knowledge Manager, preservando o desacoplamento entre o
Action Engine e o Knowledge Engine.
"""

from action_engine.knowledge.knowledge_bridge import KnowledgeBridge
from action_engine.knowledge.knowledge_manager import KnowledgeManager


def test_create_knowledge_manager() -> None:
    """Valida a criação do KnowledgeManager."""
    manager = KnowledgeManager()

    assert manager is not None


def test_create_knowledge_bridge() -> None:
    """Valida a criação do KnowledgeBridge."""
    bridge = KnowledgeBridge()

    assert bridge is not None


def test_create_manager_with_bridge() -> None:
    """Valida a criação utilizando um bridge externo."""
    bridge = KnowledgeBridge()

    manager = KnowledgeManager(bridge)

    assert manager.bridge is bridge


def test_get_equipment_integration() -> None:
    """Valida consulta de equipamento."""
    manager = KnowledgeManager()

    result = manager.get_equipment("SM58")

    assert result is None


def test_get_category_integration() -> None:
    """Valida consulta de categoria."""
    manager = KnowledgeManager()

    result = manager.get_category("microfone")

    assert result is None


def test_get_application_integration() -> None:
    """Valida consulta de aplicação."""
    manager = KnowledgeManager()

    result = manager.get_application("voz")

    assert result is None


def test_get_recommendation_integration() -> None:
    """Valida consulta de recomendações."""
    manager = KnowledgeManager()

    result = manager.get_recommendation("SM58")

    assert result is None


def test_get_profile_integration() -> None:
    """Valida consulta de perfil recomendado."""
    manager = KnowledgeManager()

    result = manager.get_profile("SM58")

    assert result is None


def test_supports_phantom_integration() -> None:
    """Valida consulta de Phantom Power."""
    manager = KnowledgeManager()

    result = manager.supports_phantom("SM58")

    assert result is False


def test_bridge_reference_is_preserved() -> None:
    """Valida preservação da referência do Bridge."""
    bridge = KnowledgeBridge()

    manager = KnowledgeManager(bridge)

    assert manager.bridge is bridge


def test_public_api_contract() -> None:
    """Valida a API pública do KnowledgeManager."""
    manager = KnowledgeManager()

    methods = (
        "get_equipment",
        "get_category",
        "get_application",
        "get_recommendation",
        "get_profile",
        "supports_phantom",
    )

    for method in methods:
        assert hasattr(manager, method)
        assert callable(getattr(manager, method))


def test_repr() -> None:
    """Valida repr()."""
    manager = KnowledgeManager()

    assert repr(manager) == "KnowledgeManager()"


