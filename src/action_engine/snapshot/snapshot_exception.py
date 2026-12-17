"""
Audio Copilot IPP
Action Engine - M2.6 Snapshot Manager

snapshot_exception.py

Define a exceção oficial utilizada pelo Snapshot Manager.

Toda falha relacionada ao gerenciamento de Snapshots deverá utilizar
esta exceção.

Autor: Audio Copilot IPP
"""


class SnapshotError(Exception):
    """
    Exceção base do Snapshot Manager.

    Deve ser utilizada para representar qualquer erro relacionado ao
    gerenciamento de Snapshots.

    Exemplos
    --------
    >>> raise SnapshotError("Snapshot operation failed.")
    """

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}({self.args!r})"