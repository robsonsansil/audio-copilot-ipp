"""
Audio Copilot IPP

Geração do resumo executivo
do diagnóstico de equalização.
"""


class ExecutiveSummary:
    """
    Responsável por gerar um
    resumo amigável do resultado
    da validação.
    """

    def generate(
        self,
        score: float,
        recommendations: list[str],
    ) -> str:
        """
        Gera um resumo executivo.
        """

        lines = []

        lines.append(
            f"Score de conformidade: {score:.2f}%"
        )

        lines.append("")

        if score >= 90:
            lines.append(
                "Status: Excelente."
            )

        elif score >= 75:
            lines.append(
                "Status: Bom."
            )

        elif score >= 50:
            lines.append(
                "Status: Regular."
            )

        else:
            lines.append(
                "Status: Necessita atenção."
            )

        lines.append("")

        if recommendations:

            lines.append("Recomendações:")

            for recommendation in recommendations:
                lines.append(
                    f"- {recommendation}"
                )

        else:

            lines.append(
                "Nenhuma recomendação necessária."
            )

        return "\n".join(lines)