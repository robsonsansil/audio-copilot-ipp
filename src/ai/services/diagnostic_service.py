from ai.engine.diagnostic_engine import DiagnosticEngine
from ai.models.diagnostic_context import DiagnosticContext
from ai.models.diagnostic_result import DiagnosticResult
from ai.models.diagnostic_rule import DiagnosticRule


class DiagnosticService:
    """
    Serviço responsável por executar diagnósticos.

    Esta classe representa a porta de entrada para a
    Engine de Diagnóstico, abstraindo sua utilização pelas
    demais camadas da aplicação.
    """

    def __init__(self) -> None:
        self._engine = DiagnosticEngine()

    @property
    def engine(self) -> DiagnosticEngine:
        """
        Retorna a Engine de Diagnóstico.
        """
        return self._engine

    @property
    def rules(self) -> list[DiagnosticRule]:
        """
        Retorna todas as regras cadastradas.
        """
        return self._engine.rules

    def add_rule(self, rule: DiagnosticRule) -> None:
        """
        Adiciona uma nova regra de diagnóstico.
        """
        self._engine.add_rule(rule)

    def clear_rules(self) -> None:
        """
        Remove todas as regras cadastradas.
        """
        self._engine.clear_rules()

    def execute(
        self,
        context: DiagnosticContext,
    ) -> list[DiagnosticResult]:
        """
        Executa o diagnóstico completo.

        Retorna todos os diagnósticos encontrados.
        """
        return self._engine.run(context)


