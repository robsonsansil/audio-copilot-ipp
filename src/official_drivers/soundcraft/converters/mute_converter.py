"""
Audio Copilot

Official Driver Plugin
Soundcraft

Mute Converter.
"""


class MuteConverter:
    """
    Responsável por converter o estado de mute entre
    o formato genérico utilizado pelo Audio Copilot
    e o formato esperado pelo Plugin Oficial da
    Soundcraft.

    Nesta primeira implementação nenhuma conversão
    específica é realizada. Os valores são apenas
    normalizados para bool.
    """

    def to_soundcraft(self, value: bool) -> bool:
        """
        Converte um valor genérico para o formato
        utilizado pela Soundcraft.

        Parameters
        ----------
        value:
            Estado de mute.

        Returns
        -------
        bool
            Valor convertido.
        """
        return bool(value)

    def from_soundcraft(self, value: bool) -> bool:
        """
        Converte um valor proveniente da Soundcraft
        para o formato genérico do Audio Copilot.

        Parameters
        ----------
        value:
            Estado recebido da console.

        Returns
        -------
        bool
            Valor convertido.
        """
        return bool(value)

    def validate(self, value: object) -> bool:
        """
        Verifica se o valor informado é válido.

        Nesta implementação apenas valores booleanos
        são considerados válidos.
        """
        return isinstance(value, bool)

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}()"
