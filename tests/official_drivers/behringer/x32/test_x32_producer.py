"""
Audio Copilot

Official Driver Plugin
Behringer

Tests for Behringer X32 Producer.
"""

from src.official_drivers.behringer.models.console_info import (
    ConsoleInfo,
)
from src.official_drivers.behringer.x32.x32_producer import (
    BehringerX32Producer,
)


def create_console(
    model: str = "X32 Producer",
) -> ConsoleInfo:
    """
    Cria uma console para utilização nos testes.
    """

    return ConsoleInfo(
        model=model,
        ip_address="192.168.1.102",
        firmware="4.10",
        online=True,
    )


def test_constructor() -> None:
    """
    Deve criar a instância corretamente.
    """

    console = create_console()

    producer = BehringerX32Producer(console)

    assert producer.console is console
    assert producer.manufacturer == "Behringer"
    assert producer.family == "X32"


def test_product_name() -> None:
    """
    Deve retornar o nome comercial.
    """

    producer = BehringerX32Producer(create_console())

    assert (
        producer.product_name
        == "Behringer X32 Producer"
    )


def test_model_code() -> None:
    """
    Deve retornar o código do modelo.
    """

    producer = BehringerX32Producer(create_console())

    assert producer.model_code == "X32 Producer"


def test_is_compatible_returns_true() -> None:
    """
    Deve reconhecer uma console X32 Producer.
    """

    producer = BehringerX32Producer(
        create_console("X32 Producer")
    )

    assert producer.is_compatible() is True


def test_is_compatible_returns_false() -> None:
    """
    Não deve reconhecer outro modelo.
    """

    producer = BehringerX32Producer(
        create_console("X32 Rack")
    )

    assert producer.is_compatible() is False


def test_inherited_properties() -> None:
    """
    Deve expor corretamente as propriedades herdadas.
    """

    producer = BehringerX32Producer(create_console())

    assert producer.model == "X32 Producer"
    assert producer.ip_address == "192.168.1.102"
    assert producer.firmware == "4.10"
    assert producer.online is True


def test_repr_contains_main_information() -> None:
    """
    Deve gerar uma representação textual útil.
    """

    producer = BehringerX32Producer(create_console())

    representation = repr(producer)

    assert "BehringerX32Producer" in representation
    assert "model='X32 Producer'" in representation
    assert "ip='192.168.1.102'" in representation
    assert "online=True" in representation
