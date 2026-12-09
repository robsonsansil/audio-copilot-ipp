"""
Audio Copilot IPP

Mapper de
processadores.
"""

from processors.processor import (
    Processor,
)

from processors.processor_category import (
    ProcessorCategory,
)

from processors.processor_repository import (
    ProcessorRepository,
)

from processors.processor_type import (
    ProcessorType,
)


class ProcessorMapper:
    """
    Converte um
    Snapshot do
    console em um
    repositÃ³rio de
    processadores.

    O objetivo deste
    mapper Ã© abstrair
    diferenÃ§as entre
    fabricantes,
    produzindo uma
    representaÃ§Ã£o
    interna Ãºnica.
    """

    def map(
        self,
        snapshot: (
            dict
            | None
        ),
    ) -> (
        ProcessorRepository
    ):
        """
        Converte um
        Snapshot em um
        ProcessorRepository.
        """

        repository = (
            ProcessorRepository()
        )

        if (
            snapshot is None
        ):

            return (
                repository
            )

        processors = (
            snapshot.get(
                "processors",
                [],
            )
        )

        for data in (
            processors
        ):

            repository.add(
                self.create(
                    **data,
                ),
            )

        return (
            repository
        )

    def create(
        self,
        name: str,
        processor_type: (
            ProcessorType
        ) = (
            ProcessorType.FX
        ),
        category: (
            ProcessorCategory
        ) = (
            ProcessorCategory.EFFECTS
        ),
        enabled: bool = True,
        bypass: bool = False,
    ) -> (
        Processor
    ):
        """
        Cria um
        Processor.
        """

        return (
            Processor(
                name=name,
                processor_type=(
                    processor_type
                ),
                category=(
                    category
                ),
                enabled=enabled,
                bypass=bypass,
            )
        )

