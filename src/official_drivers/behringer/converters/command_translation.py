"""
Audio Copilot

Official Driver Plugin
Behringer

Command translation.
"""

from dataclasses import dataclass, field


@dataclass(slots=True)
class BehringerCommandTranslation:
    """
    Responsável pela tradução de comandos do Audio Copilot
    para os comandos nativos utilizados pelas consoles
    Behringer.

    Nesta implementação inicial, as traduções são mantidas
    apenas em memória.
    """

    translations: dict[str, str] = field(default_factory=dict)

    def register(
        self,
        command: str,
        native_command: str,
    ) -> None:
        """
        Registra uma tradução de comando.
        """

        self.translations[command] = native_command

    def unregister(
        self,
        command: str,
    ) -> None:
        """
        Remove uma tradução registrada.
        """

        self.translations.pop(command, None)

    def translate(
        self,
        command: str,
    ) -> str | None:
        """
        Traduz um comando para o formato nativo.
        """

        return self.translations.get(command)

    def contains(
        self,
        command: str,
    ) -> bool:
        """
        Verifica se existe tradução para o comando informado.
        """

        return command in self.translations

    def clear(self) -> None:
        """
        Remove todas as traduções registradas.
        """

        self.translations.clear()

    @property
    def count(self) -> int:
        """
        Quantidade de traduções registradas.
        """

        return len(self.translations)
