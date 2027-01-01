"""
Audio Copilot 
Checklist Summary

Resumo estatístico do resultado do Checklist Inteligente.
"""

from __future__ import annotations

from dataclasses import dataclass

from checklist.level import ChecklistLevel
from checklist.result import ChecklistResult


@dataclass(slots=True)
class ChecklistSummary:
    """
    Representa um resumo do resultado do checklist.
    """

    total_items: int = 0

    success_count: int = 0
    warning_count: int = 0
    error_count: int = 0
    info_count: int = 0

    @property
    def has_errors(self) -> bool:
        """
        Indica se existem erros.
        """
        return self.error_count > 0

    @property
    def has_warnings(self) -> bool:
        """
        Indica se existem avisos.
        """
        return self.warning_count > 0

    @property
    def success_rate(self) -> float:
        """
        Percentual de sucesso.
        """
        if self.total_items == 0:
            return 100.0

        return (
            self.success_count
            / self.total_items
        ) * 100.0

    @classmethod
    def from_result(
        cls,
        result: ChecklistResult,
    ) -> "ChecklistSummary":
        """
        Cria um resumo a partir do resultado do checklist.
        """

        summary = cls()

        summary.total_items = len(result.items)

        for item in result.items:

            if item.level == ChecklistLevel.SUCCESS:
                summary.success_count += 1

            elif item.level == ChecklistLevel.WARNING:
                summary.warning_count += 1

            elif item.level == ChecklistLevel.ERROR:
                summary.error_count += 1

            elif item.level == ChecklistLevel.INFO:
                summary.info_count += 1

        return summary

    def to_dict(self) -> dict:
        """
        Converte o resumo para dicionário.
        """

        return {
            "total_items": self.total_items,
            "success_count": self.success_count,
            "warning_count": self.warning_count,
            "error_count": self.error_count,
            "info_count": self.info_count,
            "success_rate": round(
                self.success_rate,
                2,
            ),
        }

    def __str__(self) -> str:
        """
        Retorna um resumo em formato textual.
        """

        return (
            f"Itens: {self.total_items} | "
            f"OK: {self.success_count} | "
            f"Avisos: {self.warning_count} | "
            f"Erros: {self.error_count} | "
            f"Informações: {self.info_count} | "
            f"Sucesso: {self.success_rate:.1f}%"
        )


