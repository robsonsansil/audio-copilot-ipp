"""
Audio Copilot
Action Engine - M2.9

Knowledge Manager

Coordena o acesso ao conhecimento técnico utilizado pelo
Action Engine.

Responsabilidades:
- centralizar consultas ao KnowledgeBridge;
- preparar futuras integrações com a Knowledge API;
- manter o Action Engine desacoplado do Knowledge Engine.

Este módulo NÃO:
- lê arquivos JSON;
- acessa Repository;
- acessa Cache Engine;
- acessa Search Engine;
- implementa regras de negócio.
"""

from __future__ import annotations

from typing import Any

from action_engine.knowledge.knowledge_bridge import KnowledgeBridge


class KnowledgeManager:
    """
    Coordenador oficial das consultas ao Knowledge Engine.

    Toda comunicação com o Knowledge Engine deverá ocorrer
    através do KnowledgeBridge.
    """

    def __init__(
        self,
        bridge: KnowledgeBridge | None = None,
    ) -> None:
        """
        Inicializa o KnowledgeManager.

        Parameters
        ----------
        bridge:
            Instância do KnowledgeBridge.
            Caso não seja informada, uma nova instância será criada.
        """
        self.bridge = bridge or KnowledgeBridge()

    def get_equipment(self, equipment: str) -> Any:
        """
        Obtém informações de um equipamento.
        """
        return self.bridge.get_equipment(equipment)

    def get_category(self, category: str) -> Any:
        """
        Obtém informações de uma categoria.
        """
        return self.bridge.get_category(category)

    def get_application(self, application: str) -> Any:
        """
        Obtém recomendações para uma aplicação.
        """
        return self.bridge.get_application(application)

    def get_recommendation(self, name: str) -> Any:
        """
        Obtém uma recomendação técnica.
        """
        return self.bridge.get_recommendation(name)

    def get_profile(self, profile: str) -> Any:
        """
        Obtém um perfil recomendado.
        """
        return self.bridge.get_profile(profile)

    def supports_phantom(self, equipment: str) -> bool:
        """
        Verifica se um equipamento suporta Phantom Power.
        """
        return self.bridge.supports_phantom(equipment)

    def __repr__(self) -> str:
        """Representação textual."""
        return "KnowledgeManager()"

