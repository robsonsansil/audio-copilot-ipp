"""
Audio Copilot 

Factory de
processadores.
"""

from processors.processor import (
    Processor,
)

from processors.processor_category import (
    ProcessorCategory,
)

from processors.processor_parameter import (
    ProcessorParameter,
)

from processors.processor_type import (
    ProcessorType,
)


class ProcessorFactory:
    """
    Responsável por criar
    objetos Processor com
    configuração padrão.

    Centraliza a criação
    dos processadores,
    evitando duplicação
    de código em mappers,
    detectores e testes.
    """

    @staticmethod
    def create(
        *,
        name: str,
        processor_type: (
            ProcessorType
        ),
        category: (
            ProcessorCategory
        ),
        enabled: bool = True,
        bypass: bool = False,
        available: bool = True,
        parameters: list[
            ProcessorParameter
        ]
        | None = None,
    ) -> Processor:
        """
        Cria um novo
        Processor.
        """

        return Processor(
            name=name,
            processor_type=(
                processor_type
            ),
            category=(
                category
            ),
            enabled=enabled,
            bypass=bypass,
            available=available,
            parameters=(
                parameters
                or []
            ),
        )

