"""
Tests for Behringer parameter mapper.
"""

from src.official_drivers.behringer.converters.parameter_mapper import (
    BehringerParameterMapper,
)


def test_mapper_starts_empty():
    """Valida o estado inicial do mapper."""

    mapper = BehringerParameterMapper()

    assert mapper.count == 0
    assert mapper.mappings == {}


def test_register_mapping():
    """Valida o registro de um mapeamento."""

    mapper = BehringerParameterMapper()

    mapper.register(
        "gain",
        "/ch/01/preamp/gain",
    )

    assert mapper.count == 1
    assert mapper.get("gain") == "/ch/01/preamp/gain"
    assert mapper.contains("gain") is True


def test_register_overwrites_existing_mapping():
    """Valida substituição de um mapeamento existente."""

    mapper = BehringerParameterMapper()

    mapper.register(
        "gain",
        "/old/path",
    )

    mapper.register(
        "gain",
        "/new/path",
    )

    assert mapper.count == 1
    assert mapper.get("gain") == "/new/path"


def test_unregister_mapping():
    """Valida remoção de um mapeamento."""

    mapper = BehringerParameterMapper()

    mapper.register(
        "mute",
        "/ch/01/mix/on",
    )

    mapper.unregister("mute")

    assert mapper.count == 0
    assert mapper.get("mute") is None
    assert mapper.contains("mute") is False


def test_unregister_unknown_mapping():
    """Remover um mapeamento inexistente não deve gerar erro."""

    mapper = BehringerParameterMapper()

    mapper.unregister("unknown")

    assert mapper.count == 0


def test_get_unknown_mapping():
    """Valida consulta de um mapeamento inexistente."""

    mapper = BehringerParameterMapper()

    assert mapper.get("unknown") is None


def test_contains_existing_mapping():
    """Valida contains para um mapeamento existente."""

    mapper = BehringerParameterMapper()

    mapper.register(
        "pan",
        "/ch/01/mix/pan",
    )

    assert mapper.contains("pan") is True


def test_contains_unknown_mapping():
    """Valida contains para um mapeamento inexistente."""

    mapper = BehringerParameterMapper()

    assert mapper.contains("pan") is False


def test_clear_mapper():
    """Valida limpeza do mapper."""

    mapper = BehringerParameterMapper()

    mapper.register("gain", "/gain")
    mapper.register("mute", "/mute")

    mapper.clear()

    assert mapper.count == 0
    assert mapper.mappings == {}


def test_count_property():
    """Valida a propriedade count."""

    mapper = BehringerParameterMapper()

    assert mapper.count == 0

    mapper.register("gain", "/gain")
    assert mapper.count == 1

    mapper.register("mute", "/mute")
    assert mapper.count == 2

    mapper.unregister("gain")
    assert mapper.count == 1
