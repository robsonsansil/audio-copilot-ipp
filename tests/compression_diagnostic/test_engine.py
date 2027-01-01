"""
Audio Copilot 

Testes da classe CompressionEngine.
"""

from compression_diagnostic.engine import CompressionEngine


class DummyChannel:
    """
    Canal fictício utilizado nos testes.
    """

    compressor = None


def test_engine_creation():
    """
    Deve criar corretamente o mecanismo de diagnóstico.
    """

    engine = CompressionEngine()

    assert engine is not None


def test_engine_has_analyzer():
    """
    Deve possuir um analisador interno.
    """

    engine = CompressionEngine()

    assert engine._analyzer is not None


def test_engine_returns_result():
    """
    Deve retornar um objeto CompressionResult.
    """

    engine = CompressionEngine()
    channel = DummyChannel()

    result = engine.analyze(channel)

    assert result is not None
    assert result.__class__.__name__ == "CompressionResult"


