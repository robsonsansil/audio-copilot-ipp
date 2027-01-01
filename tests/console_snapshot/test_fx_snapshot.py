"""
Audio Copilot

Testes do
FxSnapshot.
"""

from console_snapshot.fx_snapshot import (
    FxSnapshot,
)


def test_default_fx_id() -> None:
    """
    Deve iniciar com
    identificador
    igual a zero.
    """

    fx = (
        FxSnapshot()
    )

    assert (
        fx.fx_id
        == 0
    )


def test_default_name() -> None:
    """
    Deve iniciar sem
    nome.
    """

    fx = (
        FxSnapshot()
    )

    assert (
        fx.name
        == ""
    )


def test_default_processor() -> None:
    """
    Deve iniciar sem
    processador.
    """

    fx = (
        FxSnapshot()
    )

    assert (
        fx.processor
        == ""
    )


def test_default_preset() -> None:
    """
    Deve iniciar sem
    preset.
    """

    fx = (
        FxSnapshot()
    )

    assert (
        fx.preset
        == ""
    )


def test_default_enabled() -> None:
    """
    Deve iniciar
    habilitado.
    """

    fx = (
        FxSnapshot()
    )

    assert (
        fx.enabled
        is True
    )


def test_default_bypass() -> None:
    """
    Deve iniciar com
    bypass desligado.
    """

    fx = (
        FxSnapshot()
    )

    assert (
        fx.bypass
        is False
    )


def test_default_input_level() -> None:
    """
    Deve iniciar com
    nível de entrada
    zerado.
    """

    fx = (
        FxSnapshot()
    )

    assert (
        fx.input_level
        == 0.0
    )


def test_default_output_level() -> None:
    """
    Deve iniciar com
    nível de saída
    zerado.
    """

    fx = (
        FxSnapshot()
    )

    assert (
        fx.output_level
        == 0.0
    )


def test_default_mix() -> None:
    """
    Deve iniciar com
    mix em cem por
    cento.
    """

    fx = (
        FxSnapshot()
    )

    assert (
        fx.mix
        == 100.0
    )


def test_default_parameters() -> None:
    """
    Deve iniciar sem
    parâmetros.
    """

    fx = (
        FxSnapshot()
    )

    assert (
        fx.parameters
        == {}
    )


def test_default_routing() -> None:
    """
    Deve iniciar sem
    roteamento.
    """

    fx = (
        FxSnapshot()
    )

    assert (
        fx.routing
        == {}
    )


def test_default_metadata() -> None:
    """
    Deve iniciar sem
    metadados.
    """

    fx = (
        FxSnapshot()
    )

    assert (
        fx.metadata
        == {}
    )


def test_custom_values() -> None:
    """
    Deve aceitar
    valores
    personalizados.
    """

    fx = (
        FxSnapshot(
            fx_id=2,
            name="Hall",
            processor="Lexicon",
            preset="Large Hall",
            enabled=False,
            bypass=True,
            input_level=-6.0,
            output_level=-3.0,
            mix=45.0,
            parameters={
                "decay": 2.5,
            },
            routing={
                "FX Return": 1,
            },
            metadata={
                "favorite": True,
            },
        )
    )

    assert (
        fx.fx_id
        == 2
    )

    assert (
        fx.name
        == "Hall"
    )

    assert (
        fx.processor
        == "Lexicon"
    )

    assert (
        fx.preset
        == "Large Hall"
    )

    assert (
        fx.enabled
        is False
    )

    assert (
        fx.bypass
        is True
    )

    assert (
        fx.input_level
        == -6.0
    )

    assert (
        fx.output_level
        == -3.0
    )

    assert (
        fx.mix
        == 45.0
    )

    assert (
        fx.parameters
        == {
            "decay": 2.5,
        }
    )

    assert (
        fx.routing
        == {
            "FX Return": 1,
        }
    )

    assert (
        fx.metadata
        == {
            "favorite": True,
        }
    )


def test_reset() -> None:
    """
    Deve restaurar os
    valores padrão.
    """

    fx = (
        FxSnapshot(
            fx_id=4,
            name="Delay",
            processor="Delay",
            preset="Echo",
            enabled=False,
            bypass=True,
            input_level=-8.0,
            output_level=-5.0,
            mix=30.0,
        )
    )

    fx.parameters[
        "feedback"
    ] = 60

    fx.routing[
        "FX2"
    ] = True

    fx.metadata[
        "test"
    ] = True

    fx.reset()

    assert (
        fx.fx_id
        == 4
    )

    assert (
        fx.name
        == ""
    )

    assert (
        fx.processor
        == ""
    )

    assert (
        fx.preset
        == ""
    )

    assert (
        fx.enabled
        is True
    )

    assert (
        fx.bypass
        is False
    )

    assert (
        fx.input_level
        == 0.0
    )

    assert (
        fx.output_level
        == 0.0
    )

    assert (
        fx.mix
        == 100.0
    )

    assert (
        fx.parameters
        == {}
    )

    assert (
        fx.routing
        == {}
    )

    assert (
        fx.metadata
        == {}
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    fx = (
        FxSnapshot()
    )

    assert isinstance(
        fx,
        FxSnapshot,
    )


