import sys
from pathlib import Path

# Adiciona a pasta src ao PYTHONPATH
ROOT_DIR = Path(__file__).resolve().parents[1]
SRC_DIR = ROOT_DIR / "src"

sys.path.insert(0, str(SRC_DIR))

from ai.enums import (
    DiagnosticCategory,
    RecommendationType,
    Severity,
)

from ai.models import (
    DiagnosticContext,
    DiagnosticResult,
    DiagnosticRule,
    Recommendation,
)

from ai.services import DiagnosticService


class SampleRule(DiagnosticRule):
    """
    Regra fictícia utilizada apenas para testar a Engine.
    """

    name = "Sample Rule"

    description = "Regra de teste da Engine."

    def execute(
        self,
        context: DiagnosticContext,
    ) -> list[DiagnosticResult]:

        recommendation = Recommendation(
            title="Ativar HPF",
            description="Recomenda-se habilitar HPF em 100 Hz.",
            recommendation_type=RecommendationType.ADJUSTMENT,
            impact="Redução de graves desnecessários.",
        )

        result = DiagnosticResult(
            title="HPF desativado",
            description="Foi identificado um canal com HPF desligado.",
            category=DiagnosticCategory.EQUALIZATION,
            severity=Severity.MEDIUM,
            passed=False,
        )

        result.add_recommendation(recommendation)

        return [result]


def main():

    print("=" * 60)
    print("DIAGNOSTIC ENGINE")
    print("=" * 60)

    service = DiagnosticService()

    service.add_rule(SampleRule())

    context = DiagnosticContext()

    results = service.execute(context)

    print(f"\nDiagnósticos encontrados: {len(results)}\n")

    for result in results:

        print("-" * 60)

        print(f"Título......: {result.title}")
        print(f"Categoria...: {result.category.label}")
        print(f"Severidade..: {result.severity.label}")
        print(f"Descrição...: {result.description}")

        if result.recommendations:

            print("\nRecomendações:")

            for recommendation in result.recommendations:

                print(f" • {recommendation.title}")
                print(f"   Tipo......: {recommendation.recommendation_type.label}")
                print(f"   Descrição.: {recommendation.description}")

                if recommendation.impact:
                    print(f"   Impacto...: {recommendation.impact}")

    print("\n" + "=" * 60)
    print("TESTE FINALIZADO")
    print("=" * 60)


if __name__ == "__main__":
    main()



