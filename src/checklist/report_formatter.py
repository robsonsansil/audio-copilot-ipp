"""
Audio Copilot 
Report Formatter

Formata o resultado do Checklist Inteligente em texto.
"""

from __future__ import annotations

from checklist.level import ChecklistLevel
from checklist.result import ChecklistResult
from checklist.summary import ChecklistSummary


class ReportFormatter:
    """
    Formata o resultado do checklist para exibição.
    """

    @staticmethod
    def format(
        result: ChecklistResult,
    ) -> str:
        """
        Gera um relatório em texto.
        """

        summary = ChecklistSummary.from_result(result)

        lines: list[str] = []

        lines.append("=" * 60)
        lines.append("CHECKLIST INTELIGENTE")
        lines.append("=" * 60)
        lines.append("")

        lines.append(
            f"Itens analisados : {summary.total_items}"
        )
        lines.append(
            f"Sucessos         : {summary.success_count}"
        )
        lines.append(
            f"Avisos           : {summary.warning_count}"
        )
        lines.append(
            f"Erros            : {summary.error_count}"
        )
        lines.append(
            f"Informações      : {summary.info_count}"
        )
        lines.append(
            f"Conformidade     : {summary.success_rate:.1f}%"
        )

        lines.append("")
        lines.append("-" * 60)
        lines.append("DETALHAMENTO")
        lines.append("-" * 60)

        if not result.items:

            lines.append("")
            lines.append(
                "Nenhum item foi encontrado."
            )

            return "\n".join(lines)

        for item in result.items:

            icon = ReportFormatter._icon(item.level)

            lines.append("")
            lines.append(
                f"{icon} {item.title}"
            )

            lines.append(
                f"   {item.description}"
            )

            if item.recommendation:

                lines.append(
                    f"   Recomendação: "
                    f"{item.recommendation}"
                )

            if item.channel is not None:

                lines.append(
                    f"   Canal: {item.channel:02d}"
                )

        return "\n".join(lines)

    @staticmethod
    def _icon(
        level: ChecklistLevel,
    ) -> str:
        """
        Retorna o ícone correspondente ao nível.
        """

        if level == ChecklistLevel.SUCCESS:
            return "✓"

        if level == ChecklistLevel.WARNING:
            return "⚠"

        if level == ChecklistLevel.ERROR:
            return "✖"

        if level == ChecklistLevel.INFO:
            return "ℹ"

        return "•"


