"""
Audio Copilot IPP
Action Engine - Action Queue

M2.3 — Queue

Implementa a fila oficial de execução do Action Engine.

A Action Queue é responsável exclusivamente por armazenar, ordenar e
gerenciar Actions pendentes de execução.

Este módulo não executa Actions e não possui conhecimento sobre
Executors, Ui24R ou regras de negócio.
"""

from __future__ import annotations

import heapq
from itertools import count
from threading import RLock

from action_engine.models.action import Action
from action_engine.queue.queue_exception import QueueEmptyError


class ActionQueue:
    """
    Fila oficial de execução do Action Engine.

    As Actions são ordenadas por prioridade.

    Prioridades maiores são executadas primeiro.

    Em prioridades iguais, a ordem de chegada (FIFO) é preservada.
    """

    def __init__(self) -> None:
        self._heap: list[tuple[int, int, Action]] = []
        self._sequence = count()
        self._lock = RLock()

    def push(self, action: Action) -> None:
        """
        Insere uma Action na fila.
        """

        with self._lock:
            heapq.heappush(
                self._heap,
                (
                    -action.priority,
                    next(self._sequence),
                    action,
                ),
            )

    def pop(self) -> Action:
        """
        Remove e retorna a próxima Action.

        Raises
        ------
        QueueEmptyError
            Quando a fila estiver vazia.
        """

        with self._lock:
            if not self._heap:
                raise QueueEmptyError("Action Queue is empty.")

            return heapq.heappop(self._heap)[2]

    def peek(self) -> Action:
        """
        Retorna a próxima Action sem removê-la.

        Raises
        ------
        QueueEmptyError
            Quando a fila estiver vazia.
        """

        with self._lock:
            if not self._heap:
                raise QueueEmptyError("Action Queue is empty.")

            return self._heap[0][2]

    def cancel(self, action_id: str) -> bool:
        """
        Remove uma Action da fila utilizando seu identificador.

        Returns
        -------
        bool
            True se a Action foi removida.
            False caso contrário.
        """

        with self._lock:
            for index, (_, _, action) in enumerate(self._heap):
                if action.id == action_id:
                    del self._heap[index]
                    heapq.heapify(self._heap)
                    return True

            return False

    def clear(self) -> None:
        """
        Remove todas as Actions da fila.
        """

        with self._lock:
            self._heap.clear()

    def size(self) -> int:
        """
        Retorna a quantidade de Actions presentes na fila.
        """

        with self._lock:
            return len(self._heap)

    def is_empty(self) -> bool:
        """
        Informa se a fila está vazia.
        """

        return self.size() == 0

    def __repr__(self) -> str:
        """
        Representação textual da fila.
        """

        return f"ActionQueue(size={self.size()})"