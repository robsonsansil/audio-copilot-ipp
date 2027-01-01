"""
learning_engine.py

Implementação principal do Learning Engine.

O Learning Engine é responsável por registrar e disponibilizar
conhecimentos aprendidos localmente pela instalação, permitindo a
evolução contínua do sistema sem modificar a Biblioteca Oficial.

Nesta sprint (I-107), o mecanismo possui uma implementação base,
cuja responsabilidade é apenas armazenar registros de aprendizagem.
Recursos mais avançados serão adicionados em sprints futuras.

O módulo é totalmente independente de fabricantes de consoles.
"""

from __future__ import annotations

from .learning_record import LearningRecord


class LearningEngine:
    """
    Motor responsável pelo gerenciamento da aprendizagem local.
    """

    def __init__(self) -> None:
        self._records: list[LearningRecord] = []

    @property
    def records(self) -> list[LearningRecord]:
        """
        Retorna os registros de aprendizagem armazenados.
        """
        return self._records

    def add(
        self,
        record: LearningRecord,
    ) -> None:
        """
        Adiciona um registro de aprendizagem.
        """
        self._records.append(record)

    def clear(self) -> None:
        """
        Remove todos os registros de aprendizagem.
        """
        self._records.clear()

    def __len__(self) -> int:
        """
        Retorna a quantidade de registros armazenados.
        """
        return len(self._records)

