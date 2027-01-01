"""
Audio Copilot
Knowledge Engine

Consistency Validator

Valida a consistência lógica dos registros da Biblioteca Oficial.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

from knowledge_engine.validators.base_validator import BaseValidator
from knowledge_engine.validators.validation_error import ValidationError
from knowledge_engine.validators.validation_result import ValidationResult


class ConsistencyValidator(BaseValidator):
    """
    Validador responsável pela consistência lógica dos registros.

    Este validator não verifica schema nem tipos.
    Seu objetivo é identificar informações contraditórias.

    Exemplos:

    • microfone dinâmico utilizando phantom
    • speaker passivo marcado como ativo
    • instrumento acústico com saída digital
    • potência negativa
    • frequência mínima maior que a máxima

    As regras são genéricas para permitir reutilização por
    qualquer categoria da Biblioteca Oficial.
    """

    def validate(
        self,
        source: Path |dict[str, Any] | list[dict[str, Any]],
    ) -> ValidationResult:

        self.reset()

        if isinstance(source, Path):
            raise TypeError(
                "ConsistencyValidator aceita apenas objetos carregados em memória."
            )

        if isinstance(source, dict):
            source = [source]

        for index, document in enumerate(source):

            self._validate_document(
                document=document,
                location=f"[{index}]",
            )

        return self.result

    def _validate_document(
        self,
        document: dict[str, Any],
        location: str,
    ) -> None:
        """
        Executa todas as validações de consistência.
        """

        self._validate_frequency(document, location)
        self._validate_power(document, location)
        self._validate_phantom(document, location)
        self._validate_active_passive(document, location)

    # ---------------------------------------------------------

    def _validate_frequency(
        self,
        document: dict[str, Any],
        location: str,
    ) -> None:

        specs = document.get("specs")

        if not isinstance(specs, dict):
            return

        minimum = specs.get("frequency_min_hz")
        maximum = specs.get("frequency_max_hz")

        if (
            isinstance(minimum, (int, float))
            and isinstance(maximum, (int, float))
            and minimum > maximum
        ):

            self.result.add(
                ValidationError(
                    validator=self.name,
                    file=location,
                    field="specs.frequency_min_hz",
                    message=(
                        "A frequência mínima não pode ser maior "
                        "que a frequência máxima."
                    ),
                    value=minimum,
                )
            )

    # ---------------------------------------------------------

    def _validate_power(
        self,
        document: dict[str, Any],
        location: str,
    ) -> None:

        specs = document.get("specs")

        if not isinstance(specs, dict):
            return

        power = specs.get("power_w")

        if isinstance(power, (int, float)) and power < 0:

            self.result.add(
                ValidationError(
                    validator=self.name,
                    file=location,
                    field="specs.power_w",
                    message="A potência não pode ser negativa.",
                    value=power,
                )
            )

    # ---------------------------------------------------------

    def _validate_phantom(
        self,
        document: dict[str, Any],
        location: str,
    ) -> None:

        specs = document.get("specs")

        if not isinstance(specs, dict):
            return

        transducer = specs.get("transducer")
        phantom = specs.get("phantom_power")

        if (
            transducer == "dynamic"
            and phantom is True
        ):

            self.result.add(
                ValidationError(
                    validator=self.name,
                    file=location,
                    field="specs.phantom_power",
                    message=(
                        "Microfones dinâmicos normalmente "
                        "não utilizam phantom power."
                    ),
                    value=True,
                )
            )

    # ---------------------------------------------------------

    def _validate_active_passive(
        self,
        document: dict[str, Any],
        location: str,
    ) -> None:

        specs = document.get("specs")

        if not isinstance(specs, dict):
            return

        category = specs.get("category")
        active = specs.get("active")

        if (
            category == "passive"
            and active is True
        ):

            self.result.add(
                ValidationError(
                    validator=self.name,
                    file=location,
                    field="specs.active",
                    message=(
                        "Um equipamento passivo não pode ser "
                        "marcado como ativo."
                    ),
                    value=active,
                )
            )

