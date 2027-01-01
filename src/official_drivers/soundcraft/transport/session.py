"""
Audio Copilot

Official Driver Plugin
Soundcraft

Session.
"""

from uuid import uuid4


class Session:
    """
    Representa uma sessão de comunicação com uma
    console Soundcraft.

    Nesta primeira implementação a sessão apenas
    mantém um identificador único e o estado
    lógico de atividade.
    """

    def __init__(self) -> None:
        self._session_id = str(uuid4())
        self._active = False

    @property
    def session_id(self) -> str:
        """
        Retorna o identificador único da sessão.
        """
        return self._session_id

    @property
    def active(self) -> bool:
        """
        Indica se a sessão está ativa.
        """
        return self._active

    def start(self) -> None:
        """
        Inicia a sessão.
        """
        self._active = True

    def stop(self) -> None:
        """
        Finaliza a sessão.
        """
        self._active = False

    def reset(self) -> None:
        """
        Reinicia a sessão.

        Uma nova sessão recebe um novo identificador.
        """
        self._session_id = str(uuid4())
        self._active = False

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"session_id='{self.session_id}', "
            f"active={self.active})"
        )
