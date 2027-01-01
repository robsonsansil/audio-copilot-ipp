"""
Audio Copilot

Exceção base do
Continuous
Monitoring.
"""


class MonitoringException(
    Exception,
):
    """
    Representa erros
    relacionados ao
    Continuous
    Monitoring.
    """

    def __init__(
        self,
        message: str,
    ) -> None:
        """
        Inicializa a
        exceção.
        """

        super().__init__(
            message,
        )

