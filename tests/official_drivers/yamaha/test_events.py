"""
Tests

Official Driver Plugin
Yamaha

Event manager.
"""

from src.official_drivers.yamaha.events import (
    YamahaEvents,
)
from src.official_drivers.yamaha.plugin_contract import (
    YamahaPlugin,
)


def test_should_create_events() -> None:
    """
    Deve criar o gerenciador de eventos.
    """

    events = YamahaEvents()

    assert isinstance(events, YamahaEvents)


def test_should_create_plugin() -> None:
    """
    Deve criar o plugin automaticamente.
    """

    events = YamahaEvents()

    assert isinstance(events.plugin, YamahaPlugin)


def test_should_start_events() -> None:
    """
    Deve iniciar o gerenciador de eventos.
    """

    events = YamahaEvents()

    events.start()

    assert events.is_running() is True


def test_should_stop_events() -> None:
    """
    Deve interromper o gerenciador de eventos.
    """

    events = YamahaEvents()

    events.start()
    events.stop()

    assert events.is_running() is False


def test_should_return_manufacturer() -> None:
    """
    Deve retornar o fabricante.
    """

    events = YamahaEvents()

    assert events.manufacturer() == "Yamaha"


def test_should_return_plugin_name() -> None:
    """
    Deve retornar o nome do plugin.
    """

    events = YamahaEvents()

    assert (
        events.plugin_name()
        == "Yamaha Official Driver Plugin"
    )


def test_should_return_version() -> None:
    """
    Deve retornar a versão do plugin.
    """

    events = YamahaEvents()

    assert events.version() == "1.0.0"


def test_should_have_string_representation() -> None:
    """
    Deve possuir representação textual.
    """

    events = YamahaEvents()

    representation = repr(events)

    assert "YamahaEvents" in representation
    assert "manufacturer='Yamaha'" in representation
    assert "running=False" in representation

