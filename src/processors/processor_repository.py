"""
Audio Copilot 

Repositório de
processadores.
"""

from processors.processor import (
    Processor,
)


class ProcessorRepository:
    """
    Repositório de
    processadores
    disponíveis no
    console.

    Esta classe é
    responsável por
    armazenar,
    localizar e
    recuperar os
    processadores
    detectados pelo
    sistema.
    """

    def __init__(
        self,
    ) -> None:
        """
        Inicializa um
        repositório vazio.
        """

        self._processors: list[
            Processor
        ] = []

    def add(
        self,
        processor: (
            Processor
        ),
    ) -> None:
        """
        Adiciona um
        processador ao
        repositório.
        """

        self._processors.append(
            processor,
        )

    def get_all(
        self,
    ) -> list[
        Processor
    ]:
        """
        Retorna todos os
        processadores.
        """

        return list(
            self._processors,
        )

    def get_by_name(
        self,
        name: str,
    ) -> (
        Processor
        | None
    ):
        """
        Localiza um
        processador pelo
        nome.
        """

        for processor in (
            self._processors
        ):

            if (
                processor.name
                == name
            ):

                return (
                    processor
                )

        return None

    def get_by_type(
        self,
        processor_type,
    ) -> list[
        Processor
    ]:
        """
        Retorna todos os
        processadores de
        um determinado
        tipo.
        """

        return [
            processor
            for processor
            in self._processors
            if (
                processor.processor_type
                == processor_type
            )
        ]

    def clear(
        self,
    ) -> None:
        """
        Remove todos os
        processadores do
        repositório.
        """

        self._processors.clear()

    def count(
        self,
    ) -> int:
        """
        Retorna a
        quantidade de
        processadores.
        """

        return len(
            self._processors
        )

    def is_empty(
        self,
    ) -> bool:
        """
        Informa se o
        repositório está
        vazio.
        """

        return (
            self.count()
            == 0
        )

    def is_not_empty(
        self,
    ) -> bool:
        """
        Informa se o
        repositório possui
        processadores.
        """

        return (
            not self.is_empty()
        )

