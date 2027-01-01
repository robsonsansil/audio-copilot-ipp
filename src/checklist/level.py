"""
Audio Copilot 
Checklist Levels

Define os níveis de severidade utilizados pelo Checklist Inteligente.
"""

from enum import Enum


class ChecklistLevel(Enum):
    """
    Níveis de severidade dos itens do checklist.
    """

    SUCCESS = "success"
    INFO = "info"
    WARNING = "warning"
    ERROR = "error"

    def __str__(self) -> str:
        return self.value


