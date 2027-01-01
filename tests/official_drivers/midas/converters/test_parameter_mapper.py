"""
Tests for MidasParameterMapper.
"""

from src.official_drivers.midas.converters.parameter_mapper import (
    MidasParameterMapper,
)


def test_register() -> None:
    """
    Deve registrar um novo mapeamento.
    """

    mapper = MidasParameterMapper()

    mapper.register(
        "gain",
        "/ch/01/preamp/gain",
    )

    assert mapper.mapping_count == 1
    assert mapper.contains("gain") is True


def test_unregister() -> None:
    """
    Deve remover um mapeamento.
    """

    mapper = MidasParameterMapper()

    mapper.register(
        "gain",
        "/ch/01/preamp/gain",
    )

    mapper.unregister("gain")

    assert mapper.mapping_count == 0
    assert mapper.contains("gain") is False


def test_map_registered_parameter() -> None:
    """
    Deve retornar o parâmetro mapeado.
    """

    mapper = MidasParameterMapper()

    mapper.register(
        "gain",
        "/ch/01/preamp/gain",
    )

    assert (
        mapper.map("gain")
        == "/ch/01/preamp/gain"
    )


def test_map_unknown_parameter() -> None:
    """
    Deve retornar o próprio parâmetro quando não existir
    mapeamento.
    """

    mapper = MidasParameterMapper()

    assert mapper.map("unknown") == "unknown"


def test_contains() -> None:
    """
    Deve verificar se um mapeamento existe.
    """

    mapper = MidasParameterMapper()

    mapper.register(
        "mute",
        "/ch/01/mix/on",
    )

    assert mapper.contains("mute") is True
    assert mapper.contains("gain") is False


def test_clear() -> None:
    """
    Deve remover todos os mapeamentos.
    """

    mapper = MidasParameterMapper()

    mapper.register(
        "gain",
        "/ch/01/preamp/gain",
    )

    mapper.register(
        "mute",
        "/ch/01/mix/on",
    )

    mapper.clear()

    assert mapper.mapping_count == 0
    assert mapper.mappings == {}


def test_repr() -> None:
    """
    Deve gerar uma representação textual.
    """

    mapper = MidasParameterMapper()

    mapper.register(
        "gain",
        "/ch/01/preamp/gain",
    )

    representation = repr(mapper)

    assert "MidasParameterMapper" in representation
    assert "mappings=1" in representation
