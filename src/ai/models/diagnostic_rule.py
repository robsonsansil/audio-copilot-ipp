from abc import ABC, abstractmethod

from ai.models.diagnostic_context import DiagnosticContext
from ai.models.diagnostic_result import DiagnosticResult


class DiagnosticRule(ABC):
    """
    Classe base para todas as regras da Engine.
    """

    name: str = "Unnamed Rule"

    description: str = ""

    enabled: bool = True

    @abstractmethod
    def execute(
        self,
        context: DiagnosticContext,
    ) -> list[DiagnosticResult]:
        """
        Executa a regra.

        Deve retornar zero ou mais diagnósticos.
        """
        pass


