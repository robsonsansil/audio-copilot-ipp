"""
Audio Copilot 

Testes da enumeração CompressionSeverity.
"""

from compression_diagnostic.severity import CompressionSeverity


def test_ok_value():
    """
    Deve possuir valor zero.
    """

    assert CompressionSeverity.OK.value == 0


def test_info_value():
    """
    Deve possuir valor um.
    """

    assert CompressionSeverity.INFO.value == 1


def test_warning_value():
    """
    Deve possuir valor dois.
    """

    assert CompressionSeverity.WARNING.value == 2


def test_critical_value():
    """
    Deve possuir valor três.
    """

    assert CompressionSeverity.CRITICAL.value == 3


def test_order():
    """
    Deve manter a ordem crescente de severidade.
    """

    assert (
        CompressionSeverity.OK
        < CompressionSeverity.INFO
        < CompressionSeverity.WARNING
        < CompressionSeverity.CRITICAL
    )


def test_string_representation():
    """
    Deve retornar o nome formatado.
    """

    assert str(CompressionSeverity.OK) == "Ok"
    assert str(CompressionSeverity.INFO) == "Info"
    assert str(CompressionSeverity.WARNING) == "Warning"
    assert str(CompressionSeverity.CRITICAL) == "Critical"


