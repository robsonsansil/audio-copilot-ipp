"""
Audio Copilot

Official Driver Plugin
Midas

Command translation.
"""

from dataclasses import dataclass, field


@dataclass(slots=True)
class MidasCommandTranslation:
    """
    Responsável pela tradução de comandos genéricos do
    Audio Copilot para comandos específicos das consoles
    Midas.

    Nesta implementação inicial o tradutor mantém apenas uma
    tabela simples de traduções em memória. Futuramente será
    integrado ao Console Driver Framework para suportar
    múltiplos modelos de consoles, tradução contextual,
    validação de parâmetros e geração automática de comandos
    OSC.
    """

    translations: dict[str, str] = field(
        default_factory=dict,
    )

    def register(
        self,
        command: str,
        translation: str,
    ) -> None:
        """
        Registra uma tradução de comando.
        """

        self.translations[command] = translation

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
    ) -> str:
        """
        Traduz um comando.

        Caso não exista tradução registrada, retorna o
        próprio comando informado.
        """

        return self.translations.get(
            command,
            command,
        )

    def contains(
        self,
        command: str,
    ) -> bool:
        """
        Indica se existe tradução para um comando.
        """

        return command in self.translations

    def clear(self) -> None:
        """
        Remove todas as traduções registradas.
        """

        self.translations.clear()

    @property
    def translation_count(self) -> int:
        """
        Retorna a quantidade de traduções registradas.
        """

        return len(self.translations)

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"translations={self.translation_count})"
        )
