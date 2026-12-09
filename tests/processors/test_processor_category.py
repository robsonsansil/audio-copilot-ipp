"""
Audio Copilot IPP

Testes do
ProcessorCategory.
"""

from processors.processor_category import (
    ProcessorCategory,
)


def test_dynamics() -> None:
    """
    Deve possuir a
    categoria Dynamics.
    """

    assert (
        ProcessorCategory.DYNAMICS.value
        == "Dynamics"
    )


def test_equalization() -> None:
    """
    Deve possuir a
    categoria Equalization.
    """

    assert (
        ProcessorCategory.EQUALIZATION.value
        == "Equalization"
    )


def test_effects() -> None:
    """
    Deve possuir a
    categoria Effects.
    """

    assert (
        ProcessorCategory.EFFECTS.value
        == "Effects"
    )


def test_routing() -> None:
    """
    Deve possuir a
    categoria Routing.
    """

    assert (
        ProcessorCategory.ROUTING.value
        == "Routing"
    )


def test_total_categories() -> None:
    """
    Deve possuir quatro
    categorias cadastradas.
    """

    assert (
        len(
            ProcessorCategory
        )
        == 4
    )
