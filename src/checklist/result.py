"""
Audio Copilot 
Checklist Result

Representa o resultado da execução do Checklist Inteligente.
"""

from dataclasses import dataclass, field

from checklist.item import ChecklistItem
from checklist.level import ChecklistLevel


@dataclass(slots=True)
class ChecklistResult:
    """
    Resultado da execução do checklist.
    """

    items: list[ChecklistItem] = field(default_factory=list)

    def add(
        self,
        item: ChecklistItem,
    ) -> None:
        """
        Adiciona um item ao resultado.
        """
        self.items.append(item)

    @property
    def success(self) -> list[ChecklistItem]:
        """
        Retorna os itens de sucesso.
        """
        return [
            item
            for item in self.items
            if item.level == ChecklistLevel.SUCCESS
        ]

    @property
    def info(self) -> list[ChecklistItem]:
        """
        Retorna os itens informativos.
        """
        return [
            item
            for item in self.items
            if item.level == ChecklistLevel.INFO
        ]

    @property
    def warnings(self) -> list[ChecklistItem]:
        """
        Retorna os avisos.
        """
        return [
            item
            for item in self.items
            if item.level == ChecklistLevel.WARNING
        ]

    @property
    def errors(self) -> list[ChecklistItem]:
        """
        Retorna os erros.
        """
        return [
            item
            for item in self.items
            if item.level == ChecklistLevel.ERROR
        ]

    @property
    def has_errors(self) -> bool:
        """
        Indica se existem erros.
        """
        return len(self.errors) > 0

    @property
    def has_warnings(self) -> bool:
        """
        Indica se existem avisos.
        """
        return len(self.warnings) > 0

    @property
    def is_ok(self) -> bool:
        """
        Indica se o checklist não possui
        erros nem avisos.
        """
        return (
            not self.has_errors
            and not self.has_warnings
        )

    @property
    def total(self) -> int:
        """
        Total de itens do resultado.
        """
        return len(self.items)

    def clear(self) -> None:
        """
        Remove todos os itens.
        """
        self.items.clear()


