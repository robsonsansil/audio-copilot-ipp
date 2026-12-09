"""
Audio Copilot IPP

Processador
de Ã¡udio.
"""

from dataclasses import (
    dataclass,
    field,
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


@dataclass
class Processor:
    """
    Representa um
    processador de
    Ã¡udio disponÃ­vel
    em um console.

    Um processador
    abstrai qualquer
    recurso de
    processamento de
    Ã¡udio, como
    equalizadores,
    compressores,
    gates, reverbs
    e delays.

    Esta classe possui
    um modelo Ãºnico,
    permitindo
    normalizar
    diferentes
    fabricantes de
    mesas digitais.
    """

    name: str

    processor_type: (
        ProcessorType
    )

    category: (
        ProcessorCategory
    )

    parameters: list[
        ProcessorParameter
    ] = field(
        default_factory=list,
    )

    enabled: bool = True

    bypass: bool = False

    available: bool = True

    def add_parameter(
        self,
        parameter: (
            ProcessorParameter
        ),
    ) -> None:
        """
        Adiciona um
        parÃ¢metro ao
        processador.
        """

        self.parameters.append(
            parameter,
        )

    def get_parameter(
        self,
        name: str,
    ) -> (
        ProcessorParameter
        | None
    ):
        """
        Retorna um
        parÃ¢metro pelo
        nome.
        """

        for parameter in (
            self.parameters
        ):

            if (
                parameter.name
                == name
            ):

                return (
                    parameter
                )

        return None

    def has_parameter(
        self,
        name: str,
    ) -> bool:
        """
        Informa se o
        processador
        possui um
        parÃ¢metro.
        """

        return (
            self.get_parameter(
                name,
            )
            is not None
        )

    def is_enabled(
        self,
    ) -> bool:
        """
        Informa se o
        processador
        estÃ¡ habilitado.
        """

        return (
            self.enabled
        )

    def is_bypassed(
        self,
    ) -> bool:
        """
        Informa se o
        processador
        estÃ¡ em bypass.
        """

        return (
            self.bypass
        )


