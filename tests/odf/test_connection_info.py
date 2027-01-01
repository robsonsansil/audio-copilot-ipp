"""
Testes unitÃ¡rios para official_driver_framework.connection_info.
"""

from __future__ import annotations

import re

import pytest

from official_driver_framework.connection_info import OfficialConnectionInfo


def test_default_values() -> None:
    connection = OfficialConnectionInfo()

    assert connection.host == "127.0.0.1"
    assert connection.port is None
    assert connection.protocol == "TCP"
    assert connection.timeout == 5.0
    assert connection.username is None
    assert connection.password is None
    assert connection.metadata == {}


def test_custom_values() -> None:
    connection = OfficialConnectionInfo(
        host="192.168.0.100",
        port=10024,
        protocol="UDP",
        timeout=10.5,
        username="admin",
        password="1234",
        metadata={"model": "X32"},
    )

    assert connection.host == "192.168.0.100"
    assert connection.port == 10024
    assert connection.protocol == "UDP"
    assert connection.timeout == 10.5
    assert connection.username == "admin"
    assert connection.password == "1234"
    assert connection.metadata == {"model": "X32"}


def test_empty_host_raises_value_error() -> None:
    with pytest.raises(
        ValueError,
        match=re.escape("host não pode ser vazio."),
    ):
        OfficialConnectionInfo(host="")


@pytest.mark.parametrize(
    "port",
    [
        0,
        -1,
        65536,
        99999,
    ],
)
def test_invalid_port_raises_value_error(port: int) -> None:
    with pytest.raises(
        ValueError,
        match=re.escape("port deve estar entre 1 e 65535."),
    ):
        OfficialConnectionInfo(port=port)


@pytest.mark.parametrize(
    "timeout",
    [
        0,
        -1,
        -5.5,
    ],
)
def test_invalid_timeout_raises_value_error(timeout: float) -> None:
    with pytest.raises(
        ValueError,
        match=re.escape("timeout deve ser maior que zero."),
    ):
        OfficialConnectionInfo(timeout=timeout)


def test_none_port_is_allowed() -> None:
    connection = OfficialConnectionInfo(port=None)

    assert connection.port is None


def test_has_credentials_returns_true() -> None:
    connection = OfficialConnectionInfo(
        username="admin",
        password="secret",
    )

    assert connection.has_credentials is True


@pytest.mark.parametrize(
    ("username", "password"),
    [
        (None, None),
        ("admin", None),
        (None, "secret"),
        ("", ""),
    ],
)
def test_has_credentials_returns_false(
    username: str | None,
    password: str | None,
) -> None:
    connection = OfficialConnectionInfo(
        username=username,
        password=password,
    )

    assert connection.has_credentials is False


def test_as_dict_returns_serializable_dictionary() -> None:
    connection = OfficialConnectionInfo(
        host="10.0.0.1",
        port=9000,
        protocol="TCP",
        timeout=8.5,
        username="user",
        password="pass",
        metadata={"family": "X32"},
    )

    assert connection.as_dict() == {
        "host": "10.0.0.1",
        "port": 9000,
        "protocol": "TCP",
        "timeout": 8.5,
        "username": "user",
        "password": "pass",
        "metadata": {"family": "X32"},
    }


def test_as_dict_returns_metadata_copy() -> None:
    connection = OfficialConnectionInfo(
        metadata={"manufacturer": "Behringer"},
    )

    data = connection.as_dict()

    assert data["metadata"] == {"manufacturer": "Behringer"}
    assert data["metadata"] is not connection.metadata


def test_with_host_returns_new_instance() -> None:
    original = OfficialConnectionInfo(
        host="192.168.1.10",
        port=10023,
    )

    cloned = original.with_host("10.0.0.20")

    assert cloned is not original
    assert cloned.host == "10.0.0.20"
    assert cloned.port == original.port
    assert cloned.protocol == original.protocol
    assert cloned.timeout == original.timeout
    assert cloned.metadata == original.metadata
    assert cloned.metadata is not original.metadata


def test_with_port_returns_new_instance() -> None:
    original = OfficialConnectionInfo(
        host="192.168.1.10",
        port=10023,
    )

    cloned = original.with_port(10024)

    assert cloned is not original
    assert cloned.host == original.host
    assert cloned.port == 10024
    assert cloned.protocol == original.protocol
    assert cloned.timeout == original.timeout
    assert cloned.metadata == original.metadata
    assert cloned.metadata is not original.metadata


def test_repr_contains_basic_information() -> None:
    connection = OfficialConnectionInfo(
        host="192.168.0.50",
        port=12345,
        protocol="TCP",
    )

    representation = repr(connection)

    assert "OfficialConnectionInfo" in representation
    assert "192.168.0.50" in representation
    assert "12345" in representation
    assert "TCP" in representation

