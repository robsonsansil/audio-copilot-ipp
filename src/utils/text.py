"""
Audio Copilot 

Funções utilitárias para manipulação de textos.
"""

import unicodedata


def normalize_text(text: str) -> str:
    """
    Normaliza um texto para facilitar pesquisas.

    A normalização realiza:

    - conversão para minúsculas;
    - remoção de acentos;
    - remoção de espaços nas extremidades.

    Parameters
    ----------
    text : str

    Returns
    -------
    str
    """

    if text is None:
        return ""

    text = text.strip().lower()

    text = unicodedata.normalize(
        "NFD",
        text,
    )

    text = "".join(
        character
        for character in text
        if unicodedata.category(character) != "Mn"
    )

    return text


