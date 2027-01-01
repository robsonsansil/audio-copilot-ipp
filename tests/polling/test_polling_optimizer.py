"""
Audio Copilot

Testes do
PollingOptimizer.
"""

from polling.polling_optimizer import (
    PollingOptimizer,
)


def test_create_optimizer() -> None:
    """
    Deve criar uma
    instância válida.
    """

    optimizer = (
        PollingOptimizer()
    )

    assert isinstance(
        optimizer,
        PollingOptimizer,
    )


def test_default_statistics() -> None:
    """
    Deve iniciar com
    estatísticas
    zeradas.
    """

    optimizer = (
        PollingOptimizer()
    )

    assert (
        optimizer.optimized
        == 0
    )

    assert (
        optimizer.duplicates_removed
        == 0
    )


def test_optimize_empty_commands() -> None:
    """
    Deve aceitar uma
    coleção vazia.
    """

    optimizer = (
        PollingOptimizer()
    )

    commands = (
        optimizer.optimize(
            [],
        )
    )

    assert (
        commands
        == ()
    )

    assert (
        optimizer.optimized
        == 1
    )


def test_optimize_without_duplicates() -> None:
    """
    Não deve alterar
    comandos únicos.
    """

    optimizer = (
        PollingOptimizer()
    )

    commands = (
        optimizer.optimize(
            [
                "GET CH 1",
                "GET CH 2",
                "GET AUX 1",
            ],
        )
    )

    assert (
        commands
        == (
            "GET CH 1",
            "GET CH 2",
            "GET AUX 1",
        )
    )

    assert (
        optimizer.duplicates_removed
        == 0
    )


def test_remove_duplicates() -> None:
    """
    Deve remover
    comandos
    duplicados.
    """

    optimizer = (
        PollingOptimizer()
    )

    commands = (
        optimizer.optimize(
            [
                "GET CH 1",
                "GET CH 2",
                "GET CH 1",
                "GET AUX 1",
                "GET CH 2",
            ],
        )
    )

    assert (
        commands
        == (
            "GET CH 1",
            "GET CH 2",
            "GET AUX 1",
        )
    )

    assert (
        optimizer.duplicates_removed
        == 2
    )


def test_preserve_order() -> None:
    """
    Deve preservar a
    ordem original
    dos comandos.
    """

    optimizer = (
        PollingOptimizer()
    )

    commands = (
        optimizer.optimize(
            [
                "CMD 3",
                "CMD 1",
                "CMD 2",
                "CMD 3",
                "CMD 1",
            ],
        )
    )

    assert (
        commands
        == (
            "CMD 3",
            "CMD 1",
            "CMD 2",
        )
    )


def test_frequency() -> None:
    """
    Deve calcular a
    frequência dos
    comandos.
    """

    optimizer = (
        PollingOptimizer()
    )

    frequency = (
        optimizer.frequency(
            [
                "A",
                "B",
                "A",
                "C",
                "B",
                "A",
            ],
        )
    )

    assert (
        frequency["A"]
        == 3
    )

    assert (
        frequency["B"]
        == 2
    )

    assert (
        frequency["C"]
        == 1
    )


def test_should_poll_when_dirty() -> None:
    """
    Deve permitir a
    consulta quando
    o comando estiver
    marcado.
    """

    optimizer = (
        PollingOptimizer()
    )

    dirty = {
        "GET CH 1",
        "GET AUX 1",
    }

    assert (
        optimizer.should_poll(
            "GET CH 1",
            dirty,
        )
        is True
    )


def test_should_not_poll_when_clean() -> None:
    """
    Não deve permitir
    consulta quando
    o comando não
    estiver marcado.
    """

    optimizer = (
        PollingOptimizer()
    )

    dirty = {
        "GET CH 1",
    }

    assert (
        optimizer.should_poll(
            "GET CH 2",
            dirty,
        )
        is False
    )


def test_multiple_optimizations() -> None:
    """
    Deve contabilizar
    múltiplas
    otimizações.
    """

    optimizer = (
        PollingOptimizer()
    )

    optimizer.optimize(
        [
            "A",
            "A",
        ],
    )

    optimizer.optimize(
        [
            "B",
            "C",
        ],
    )

    assert (
        optimizer.optimized
        == 2
    )

    assert (
        optimizer.duplicates_removed
        == 1
    )


def test_reset_statistics() -> None:
    """
    Deve limpar as
    estatísticas do
    otimizador.
    """

    optimizer = (
        PollingOptimizer()
    )

    optimizer.optimize(
        [
            "A",
            "A",
        ],
    )

    optimizer.reset()

    assert (
        optimizer.optimized
        == 0
    )

    assert (
        optimizer.duplicates_removed
        == 0
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    optimizer = (
        PollingOptimizer()
    )

    assert isinstance(
        optimizer,
        PollingOptimizer,
    )


