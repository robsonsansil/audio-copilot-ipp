from ai.models.diagnostic_context import DiagnosticContext
from ai.models.diagnostic_result import DiagnosticResult
from ai.models.diagnostic_rule import DiagnosticRule


class RuleEngine:
    """
    Responsável por executar todas as regras cadastradas.

    A RuleEngine não conhece hardware, interface gráfica,
    banco de dados ou IA.

    Sua única responsabilidade é executar regras.
    """

    def __init__(self) -> None:
        self._rules: list[DiagnosticRule] = []

    @property
    def rules(self) -> list[DiagnosticRule]:
        """
        Retorna todas as regras cadastradas.
        """
        return self._rules

    def add_rule(self, rule: DiagnosticRule) -> None:
        """
        Adiciona uma regra à Engine.
        """
        self._rules.append(rule)

    def clear(self) -> None:
        """
        Remove todas as regras.
        """
        self._rules.clear()

    def execute(
        self,
        context: DiagnosticContext,
    ) -> list[DiagnosticResult]:
        """
        Executa todas as regras cadastradas.
        """

        results: list[DiagnosticResult] = []

        for rule in self._rules:

            if not rule.enabled:
                continue

            diagnostics = rule.execute(context)

            if diagnostics:
                results.extend(diagnostics)

        return results


