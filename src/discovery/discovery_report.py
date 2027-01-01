"""
Audio Copilot 

Relatório da
Discovery Engine.
"""

from dataclasses import (
    dataclass,
    field,
)

from discovery.console_model import (
    ConsoleModel,
)


@dataclass
class DiscoveryReport:
    """
    Representa o
    resultado da
    execução da
    Discovery Engine.

    O relatório contém
    o ConsoleModel
    consolidado após
    todas as etapas da
    Discovery, além de
    avisos, erros e
    informações sobre a
    execução.

    O ConsoleModel é a
    representação
    definitiva do
    console e será
    utilizada por todas
    as demais etapas do
    Audio Copilot .
    """

    console_model: (
        ConsoleModel
    ) = field(
        default_factory=(
            ConsoleModel
        ),
    )

    warnings: list[
        str
    ] = field(
        default_factory=list,
    )

    errors: list[
        str
    ] = field(
        default_factory=list,
    )

    duration_ms: int = 0

    success: bool = True

    def add_warning(
        self,
        message: str,
    ) -> None:
        """
        Adiciona um
        aviso ao
        relatório.
        """

        self.warnings.append(
            message,
        )

    def add_error(
        self,
        message: str,
    ) -> None:
        """
        Adiciona um
        erro ao
        relatório.
        """

        self.errors.append(
            message,
        )

        self.success = (
            False
        )

    def has_warnings(
        self,
    ) -> bool:
        """
        Informa se o
        relatório possui
        avisos.
        """

        return (
            len(
                self.warnings,
            )
            > 0
        )

    def has_errors(
        self,
    ) -> bool:
        """
        Informa se o
        relatório possui
        erros.
        """

        return (
            len(
                self.errors,
            )
            > 0
        )

    def is_success(
        self,
    ) -> bool:
        """
        Informa se a
        Discovery foi
        concluída com
        sucesso.
        """

        return (
            self.success
        )

