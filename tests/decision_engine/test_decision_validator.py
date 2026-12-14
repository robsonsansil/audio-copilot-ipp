"""
Audio Copilot IPP
-----------------
I-103 - Decision Engine

Testes da classe
DecisionValidator.
"""

from decision_engine.decision_validator import (
    DecisionValidator,
)
from decision_engine.models.decision_plan import (
    DecisionPlan,
)


def test_validate_empty_plan() -> None:
    """
    Deve detectar
    plano vazio.
    """

    validator = (
        DecisionValidator()
    )

    plan = (
        DecisionPlan()
    )

    result = (
        validator.validate(
            plan
        )
    )

    assert (
        not result
    )

    assert (
        validator.has_errors
    )

    assert (
        len(
            validator.errors
        )
        == 1
    )


def test_validate_valid_plan() -> None:
    """
    Deve validar um
    plano válido.
    """

    validator = (
        DecisionValidator()
    )

    plan = (
        DecisionPlan(
            name="Feedback",
            description=(
                "Plano de ação."
            ),
        )
    )

    plan.add_action(
        "Aplicar notch"
    )

    result = (
        validator.validate(
            plan
        )
    )

    assert result

    assert (
        validator.is_valid
    )

    assert (
        not validator.has_errors
    )


def test_plan_without_name() -> None:
    """
    Deve gerar aviso
    para plano sem
    nome.
    """

    validator = (
        DecisionValidator()
    )

    plan = (
        DecisionPlan(
            description=(
                "Plano."
            ),
        )
    )

    plan.add_action(
        "Ação"
    )

    validator.validate(
        plan
    )

    assert (
        validator.has_warnings
    )

    assert (
        "Plano sem nome."
        in validator.warnings
    )


def test_plan_without_description() -> None:
    """
    Deve gerar aviso
    para plano sem
    descrição.
    """

    validator = (
        DecisionValidator()
    )

    plan = (
        DecisionPlan(
            name="Plano"
        )
    )

    plan.add_action(
        "Ação"
    )

    validator.validate(
        plan
    )

    assert (
        validator.has_warnings
    )

    assert (
        "Plano sem "
        "descrição."
        in validator.warnings
    )


def test_report() -> None:
    """
    Deve retornar
    relatório da
    validação.
    """

    validator = (
        DecisionValidator()
    )

    validator.validate(
        DecisionPlan()
    )

    report = (
        validator.report()
    )

    assert (
        "valid"
        in report
    )

    assert (
        "warnings"
        in report
    )

    assert (
        "errors"
        in report
    )


def test_clear() -> None:
    """
    Deve limpar os
    resultados da
    validação.
    """

    validator = (
        DecisionValidator()
    )

    validator.validate(
        DecisionPlan()
    )

    validator.clear()

    assert (
        not validator.has_errors
    )

    assert (
        not validator.has_warnings
    )


def test_is_valid_property() -> None:
    """
    Deve refletir o
    estado da última
    validação.
    """

    validator = (
        DecisionValidator()
    )

    plan = (
        DecisionPlan(
            name="Plano",
            description=(
                "Descrição"
            ),
        )
    )

    plan.add_action(
        "Executar ação"
    )

    validator.validate(
        plan
    )

    assert (
        validator.is_valid
    )