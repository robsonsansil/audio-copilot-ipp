from ai.engine.rule_engine import RuleEngine
from ai.models.diagnostic_context import DiagnosticContext
from ai.models.diagnostic_result import DiagnosticResult
from ai.models.diagnostic_rule import DiagnosticRule


class DiagnosticEngine:
    """
    Núcleo da inteligência do Audio Copilot.

    A DiagnosticEngine coordena toda a execução dos diagnósticos.

    Ela utiliza a RuleEngine para executar todas as regras
    cadastradas e retornar os resultados encontrados.
    """

    def __init__(self) -> None:

        self._rule_engine = RuleEngine()

    @property
    def rules(self) -> list[DiagnosticRule]:
        """
        Retorna todas as regras cadastradas.
        """
        return self._rule_engine.rules

    def add_rule(self, rule: DiagnosticRule) -> None:
        """
        Adiciona uma nova regra.
        """
        self._rule_engine.add_rule(rule)

    def clear_rules(self) -> None:
        """
        Remove todas as regras cadastradas.
        """
        self._rule_engine.clear()

    def run(
        self,
        context: DiagnosticContext,
    ) -> list[DiagnosticResult]:
        """
        Executa o diagnóstico completo.

        Retorna todos os resultados encontrados.
        """

        return self._rule_engine.execute(context)


