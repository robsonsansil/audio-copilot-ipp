"""
Audio Copilot IPP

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
    disponÃ­veis em um
    Snapshot do console.

    Atua como ponto de
    entrada da camada de
    detecÃ§Ã£o, delegando a
    interpretaÃ§Ã£o do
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
        disponÃ­veis.

        Parameters
        ----------
        snapshot:
            Snapshot bruto do
            console.

        Returns
        -------
        ProcessorRepository
            RepositÃ³rio com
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
