"""
Tests for KnowledgeError.
"""

from __future__ import annotations

import pytest

from action_engine.knowledge.knowledge_exception import KnowledgeError


def test_knowledge_error_inherits_exception() -> None:
    """KnowledgeError deve herdar de Exception."""
    error = KnowledgeError()

    assert isinstance(error, Exception)


def test_raise_knowledge_error() -> None:
    """Deve ser possível lançar KnowledgeError."""
    with pytest.raises(KnowledgeError):
        raise KnowledgeError("Knowledge error")


def test_knowledge_error_message() -> None:
    """Valida a mensagem da exceção."""
    error = KnowledgeError("Knowledge unavailable")

    assert str(error) == "Knowledge unavailable"


def test_repr() -> None:
    """Valida repr()."""
    error = KnowledgeError("Knowledge unavailable")

    assert repr(error) == "KnowledgeError(('Knowledge unavailable',))"


