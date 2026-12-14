"""
Audio Copilot IPP
-----------------
I-103 - Decision Engine

Objeto que reúne todas
as informações
necessárias para que o
Decision Engine possa
tomar uma decisão.

O Decision Context
representa a entrada
completa do motor de
decisão.
"""

from __future__ import annotations

from dataclasses import (
    dataclass,
    field,
)

from audio.mixer import (
    Mixer,
)
from event_bus.event import (
    Event,
)


@dataclass(
    slots=True,
)
class DecisionContext:
    """
    Representa todo o
    contexto utilizado
    durante o processo
    de decisão.

    Centraliza todas as
    entradas do Decision
    Engine.
    """

    events: list[
        Event
    ] = field(
        default_factory=list,
    )

    mixer: Mixer | None = (
        None
    )

    knowledge: object | None = (
        None
    )

    history: object | None = (
        None
    )

    graph: object | None = (
        None
    )

    learning: object | None = (
        None
    )

    metadata: dict[
        str,
        object,
    ] = field(
        default_factory=dict,
    )

    def add_event(
        self,
        event: Event,
    ) -> None:
        """
        Adiciona um
        evento ao
        contexto.
        """

        self.events.append(
            event
        )

    def add_metadata(
        self,
        key: str,
        value: object,
    ) -> None:
        """
        Adiciona um
        metadado ao
        contexto.
        """

        self.metadata[
            key
        ] = value

    def get_metadata(
        self,
        key: str,
        default: object | None = (
            None
        ),
    ) -> object | None:
        """
        Obtém um
        metadado do
        contexto.
        """

        return (
            self.metadata.get(
                key,
                default,
            )
        )

    @property
    def has_events(
        self,
    ) -> bool:
        """
        Indica se existem
        eventos no
        contexto.
        """

        return (
            len(
                self.events
            )
            > 0
        )

    @property
    def has_mixer(
        self,
    ) -> bool:
        """
        Indica se existe
        uma mesa de som
        associada ao
        contexto.
        """

        return (
            self.mixer
            is not None
        )

    @property
    def has_knowledge(
        self,
    ) -> bool:
        """
        Indica se existe
        acesso ao
        Knowledge
        Engine.
        """

        return (
            self.knowledge
            is not None
        )

    @property
    def has_history(
        self,
    ) -> bool:
        """
        Indica se existe
        acesso ao
        histórico.
        """

        return (
            self.history
            is not None
        )

    @property
    def has_graph(
        self,
    ) -> bool:
        """
        Indica se existe
        um Audio Signal
        Graph.
        """

        return (
            self.graph
            is not None
        )

    @property
    def has_learning(
        self,
    ) -> bool:
        """
        Indica se existe
        um Learning
        Engine.
        """

        return (
            self.learning
            is not None
        )

    @property
    def has_metadata(
        self,
    ) -> bool:
        """
        Indica se existem
        metadados no
        contexto.
        """

        return (
            len(
                self.metadata
            )
            > 0
        )

    @property
    def total_events(
        self,
    ) -> int:
        """
        Retorna a
        quantidade de
        eventos.
        """

        return len(
            self.events
        )

    def clear(
        self,
    ) -> None:
        """
        Reinicia todo o
        contexto.
        """

        self.events.clear()

        self.metadata.clear()

        self.mixer = (
            None
        )

        self.knowledge = (
            None
        )

        self.history = (
            None
        )

        self.graph = (
            None
        )

        self.learning = (
            None
        )