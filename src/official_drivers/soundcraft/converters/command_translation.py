"""
Audio Copilot

Official Driver Plugin
Soundcraft

Command Translation.
"""

from typing import Any


class CommandTranslation:
    """
    Responsável por traduzir comandos genéricos do
    Audio Copilot para comandos utilizados pelo
    Plugin Oficial da Soundcraft.

    Nesta primeira implementação as traduções são
    armazenadas apenas em memória.
    """

    def __init__(self) -> None:
        self._commands: dict[str, str] = {}

    @property
    def commands(self) -> dict[str, str]:
        """
        Retorna uma cópia das traduções atuais.
        """
        return dict(self._commands)

    def register(
        self,
        generic_command: str,
        soundcraft_command: str,
    ) -> None:
        """
        Registra uma tradução de comando.
        """
        self._commands[generic_command] = soundcraft_command

    def unregister(self, generic_command: str) -> None:
        """
        Remove uma tradução registrada.
        """
        self._commands.pop(generic_command, None)

    def get(
        self,
        generic_command: str,
        default: Any = None,
    ) -> str | Any:
        """
        Retorna o comando traduzido.
        """
        return self._commands.get(
            generic_command,
            default,
        )

    def exists(self, generic_command: str) -> bool:
        """
        Verifica se uma tradução existe.
        """
        return generic_command in self._commands

    def clear(self) -> None:
        """
        Remove todas as traduções.
        """
        self._commands.clear()

    def count(self) -> int:
        """
        Retorna a quantidade de traduções.
        """
        return len(self._commands)

    def all(self) -> tuple[tuple[str, str], ...]:
        """
        Retorna todas as traduções registradas.
        """
        return tuple(self._commands.items())

    def __len__(self) -> int:
        return len(self._commands)

    def __contains__(self, generic_command: str) -> bool:
        return generic_command in self._commands

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}"
            f"(commands={self.count()})"
        )
