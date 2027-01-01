"""
Audio Copilot 

Geração do resumo executivo
do diagnóstico de equalização.
"""


class ExecutiveSummary:
    """
    Responsável por gerar um
    resumo amigável do resultado
    da validação.
    """

    def _build_status(
        self,
        score: float,
    ) -> str:
        """
        Retorna o status conforme
        o score de conformidade.
        """

        if score >= 90:
            return "Status: Excelente."

        if score >= 75:
            return "Status: Bom."

        if score >= 50:
            return "Status: Regular."

        return "Status: Necessita atenção."

    def _build_recommendations(
        self,
        recommendations: list[str],
    ) -> list[str]:
        """
        Gera a seção de
        recomendações.
        """

        if not recommendations:
            return [
                "Nenhuma recomendação necessária.",
            ]

        lines = [
            "Recomendações:",
        ]

        lines.extend(
            f"- {recommendation}"
            for recommendation in recommendations
        )

        return lines

    def generate(
        self,
        score: float,
        recommendations: list[str],
        issues: list[dict] | None = None,
        priorities: list[str] | None = None,
    ) -> str:
        """
        Gera um resumo executivo.
        """

        lines = [
            f"Score de conformidade: {score:.2f}%",
            "",
            self._build_status(score),
            "",
        ]

        lines.extend(
            self._build_recommendations(
                recommendations,
            )
        )

        return "\n".join(lines)

