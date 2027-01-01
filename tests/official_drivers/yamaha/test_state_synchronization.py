"""
Tests for Yamaha State Synchronization.
"""

from src.official_drivers.yamaha.state_synchronization import (
    YamahaStateSynchronization,
)
from src.official_drivers.yamaha.plugin_contract import (
    YamahaPlugin,
)


def test_should_create_state_synchronization():
    synchronization = YamahaStateSynchronization()

    assert isinstance(synchronization, YamahaStateSynchronization)


def test_should_create_plugin():
    synchronization = YamahaStateSynchronization()

    assert isinstance(synchronization.plugin, YamahaPlugin)


def test_should_start_synchronization():
    synchronization = YamahaStateSynchronization()

    synchronization.start()

    assert synchronization.is_running() is True


def test_should_stop_synchronization():
    synchronization = YamahaStateSynchronization()

    synchronization.start()
    synchronization.stop()

    assert synchronization.is_running() is False


def test_should_return_manufacturer():
    synchronization = YamahaStateSynchronization()

    assert synchronization.manufacturer() == "Yamaha"


def test_should_return_plugin_name():
    synchronization = YamahaStateSynchronization()

    assert (
        synchronization.plugin_name()
        == "Yamaha Official Driver Plugin"
    )


def test_should_return_version():
    synchronization = YamahaStateSynchronization()

    assert synchronization.version() == "1.0.0"


def test_should_not_synchronize_when_stopped():
    synchronization = YamahaStateSynchronization()

    assert synchronization.synchronize() is False


def test_should_synchronize_when_running():
    synchronization = YamahaStateSynchronization()

    synchronization.start()

    assert synchronization.synchronize() is True


def test_should_repr_contain_class_name():
    synchronization = YamahaStateSynchronization()

    text = repr(synchronization)

    assert "YamahaStateSynchronization" in text


def test_should_repr_contain_manufacturer():
    synchronization = YamahaStateSynchronization()

    text = repr(synchronization)

    assert "Yamaha" in text


def test_should_repr_contain_running_status():
    synchronization = YamahaStateSynchronization()

    synchronization.start()

    text = repr(synchronization)

    assert "running=True" in text

