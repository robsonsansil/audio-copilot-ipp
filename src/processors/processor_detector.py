"""
Audio Copilot 

Detector de
processadores.
"""

from processors.processor_mapper import (
    ProcessorMapper,
)

from processors.processor_repository import (
    ProcessorRepository,
)


class ProcessorDetector:
    """
    Detecta os
    processadores
    disponíveis em um
    Snapshot do console.

    Atua como ponto de
    entrada da camada de
    detecção, delegando a
    interpretação do
    Snapshot ao Mapper.
    """

    def __init__(
        self,
    ) -> None:
        """
        Inicializa o detector.
        """

        self._mapper = (
            ProcessorMapper()
        )

    def detect(
        self,
        snapshot: (
            dict
            | None
        ),
    ) -> ProcessorRepository:
        """
        Detecta todos os
        processadores
        disponíveis.

        Parameters
        ----------
        snapshot:
            Snapshot bruto do
            console.

        Returns
        -------
        ProcessorRepository
            Repositório com
            todos os
            processadores
            encontrados.
        """

        if snapshot is None:

            return (
                ProcessorRepository()
            )

        return (
            self._mapper.map(
                snapshot,
            )
        )


