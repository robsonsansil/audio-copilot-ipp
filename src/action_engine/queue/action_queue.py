"""
Audio Copilot
Action Engine - Action Queue

M2.3 — Queue

Implementa a fila oficial de execução do Action Engine.

A Action Queue é responsável exclusivamente por armazenar, ordenar e
gerenciar ActionPlans pendentes de execução.

Cada ActionPlan representa um plano completo produzido pelo Decision
Engine e aprovado pelo Safety Engine.

A Queue não executa planos, não realiza validações, não conhece
Executors, Drivers, Consoles ou regras de negócio.

Sua única responsabilidade é controlar a ordem de execução dos
ActionPlans.
"""

from __future__ import annotations

import heapq
from itertools import count
from threading import RLock

from src.action_engine.models.action_plan import ActionPlan
from src.action_engine.queue.queue_exception import QueueEmptyError


class ActionQueue:
    """
    Fila oficial de execução do Action Engine.

    A Queue armazena ActionPlans completos.

    Os planos são ordenados pela prioridade definida pelo Decision
    Engine.

    Em prioridades iguais é preservada a ordem de chegada (FIFO).

    Fluxo arquitetural:

        Decision Engine
                ↓
            ActionPlan
                ↓
          Safety Engine
                ↓
          SafetyResult
                ↓
            ActionQueue
                ↓
          Action Engine
                ↓
        Console Driver Framework
                ↓
            ExecutionResult
    """

    def __init__(self) -> None:
        """
        Inicializa uma Action Queue vazia.
        """
        self._heap: list[tuple[int, int, ActionPlan]] = []
        self._sequence = count()
        self._lock = RLock()

    def push(self, plan: ActionPlan) -> None:
        """
        Insere um ActionPlan na fila.

        Parameters
        ----------
        plan:
            Plano de execução.
        """

        with self._lock:
            heapq.heappush(
                self._heap,
                (
                    -plan.priority,
                    next(self._sequence),
                    plan,
                ),
            )

    def pop(self) -> ActionPlan:
        """
        Remove e retorna o próximo ActionPlan.

        Raises
        ------
        QueueEmptyError
            Quando a fila estiver vazia.
        """

        with self._lock:
            if not self._heap:
                raise QueueEmptyError("Action Queue is empty.")

            return heapq.heappop(self._heap)[2]

    def peek(self) -> ActionPlan:
        """
        Retorna o próximo ActionPlan sem removê-lo.

        Raises
        ------
        QueueEmptyError
            Quando a fila estiver vazia.
        """

        with self._lock:
            if not self._heap:
                raise QueueEmptyError("Action Queue is empty.")

            return self._heap[0][2]

    def cancel(self, plan_id: str) -> bool:
        """
        Remove um ActionPlan da fila.

        Parameters
        ----------
        plan_id:
            Identificador do plano.

        Returns
        -------
        bool
            True quando o plano for removido.
            False caso não exista.
        """

        with self._lock:
            for index, (_, _, plan) in enumerate(self._heap):
                if plan.id == plan_id:
                    del self._heap[index]
                    heapq.heapify(self._heap)
                    return True

            return False

    def clear(self) -> None:
        """
        Remove todos os ActionPlans da fila.
        """

        with self._lock:
            self._heap.clear()

    def size(self) -> int:
        """
        Retorna a quantidade de planos presentes na fila.
        """

        with self._lock:
            return len(self._heap)

    def is_empty(self) -> bool:
        """
        Indica se a fila está vazia.
        """

        return self.size() == 0

    def __len__(self) -> int:
        """
        Retorna a quantidade de planos na fila.
        """
        return self.size()

    def __repr__(self) -> str:
        """
        Retorna uma representação resumida da fila.
        """

        return f"ActionQueue(size={self.size()})"

