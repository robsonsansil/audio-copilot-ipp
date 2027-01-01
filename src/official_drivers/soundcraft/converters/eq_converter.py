"""
Audio Copilot

Official Driver Plugin
Soundcraft

EQ Converter.
"""


class EQConverter:
    """
    Responsável por converter parâmetros de equalização
    entre o formato genérico utilizado pelo Audio
    Copilot e o formato esperado pelo Plugin Oficial
    da Soundcraft.

    Nesta primeira implementação nenhuma conversão
    específica é realizada. Os valores são apenas
    normalizados para float.
    """

    def to_soundcraft(self, value: float | int) -> float:
        """
        Converte um valor genérico para o formato
        utilizado pela Soundcraft.

        Parameters
        ----------
        value:
            Valor de equalização.

        Returns
        -------
        float
            Valor convertido.
        """
        return float(value)

    def from_soundcraft(self, value: float | int) -> float:
        """
        Converte um valor proveniente da Soundcraft
        para o formato genérico do Audio Copilot.

        Parameters
        ----------
        value:
            Valor recebido da console.

        Returns
        -------
        float
            Valor convertido.
        """
        return float(value)

    def validate(self, value: float | int) -> bool:
        """
        Verifica se o valor informado é válido.

        Nesta implementação qualquer valor numérico
        é considerado válido.
        """
        return isinstance(value, (int, float))

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}()"
