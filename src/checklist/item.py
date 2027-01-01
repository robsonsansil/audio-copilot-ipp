"""
Audio Copilot 
Checklist Item

Representa um único item gerado pelo Checklist Inteligente.
"""

from dataclasses import dataclass
from typing import Optional

from checklist.level import ChecklistLevel


@dataclass(slots=True)
class ChecklistItem:
    """
    Representa um único item do checklist.
    """

    level: ChecklistLevel
    title: str
    description: str
    recommendation: Optional[str] = None
    channel: Optional[int] = None
    rule: Optional[str] = None

    @property
    def is_error(self) -> bool:
        return self.level == ChecklistLevel.ERROR

    @property
    def is_warning(self) -> bool:
        return self.level == ChecklistLevel.WARNING

    @property
    def is_info(self) -> bool:
        return self.level == ChecklistLevel.INFO

    @property
    def is_success(self) -> bool:
        return self.level == ChecklistLevel.SUCCESS


