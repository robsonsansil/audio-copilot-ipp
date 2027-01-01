"""
==========================================================
Audio Copilot 

validator_service.py

Serviço responsável por executar todos os validadores
do Audio Copilot .

O ValidatorService percorre todos os canais da mesa de
som e executa cada validador registrado, consolidando
os resultados em um único ValidationResult.

Autor: Robson Sanches Silva
Projeto: Audio Copilot 
==========================================================
"""

from __future__ import annotations

from ai.models.mixer_config import MixerConfig
from ai.models.validation_result import ValidationResult

from ai.validators.aux_validator import AuxValidator
from ai.validators.compressor_validator import CompressorValidator
from ai.validators.fx_validator import FXValidator
from ai.validators.gain_validator import GainValidator
from ai.validators.gate_validator import GateValidator
from ai.validators.phantom_validator import PhantomValidator
from ai.validators.routing_validator import RoutingValidator


class ValidatorService:
    """
    Serviço responsável por executar todos os
    validadores da aplicação.

    Cada canal da mesa é enviado para todos os
    validadores registrados.
    """

    def __init__(self) -> None:
        """
        Inicializa os validadores disponíveis.
        """

        self.validators = self._create_validators()

    # ======================================================
    # Inicialização
    # ======================================================

    def _create_validators(self) -> list:
        """
        Cria a lista de validadores do sistema.

        Returns
        -------
        list
            Lista contendo todos os validadores.
        """

        return [
            GainValidator(),
            PhantomValidator(),
            GateValidator(),
            CompressorValidator(),
            RoutingValidator(),
            AuxValidator(),
            FXValidator(),
        ]

    # ======================================================
    # Interface pública
    # ======================================================

    def validate(
        self,
        mixer: MixerConfig,
    ) -> ValidationResult:
        """
        Executa todos os validadores para todos
        os canais da mesa.

        Parameters
        ----------
        mixer:
            Configuração completa da mesa.

        Returns
        -------
        ValidationResult
            Resultado consolidado da validação.
        """

        result = ValidationResult()

        for channel in mixer.channels:

            if not channel.enabled:
                continue

            for validator in self.validators:

                issues = validator.validate(channel)

                if issues:
                    result.extend(issues)

        return result

    # ======================================================
    # Gerenciamento de validadores
    # ======================================================

    def register(
        self,
        validator,
    ) -> None:
        """
        Registra um novo validador.

        Parameters
        ----------
        validator:
            Instância do validador.
        """

        self.validators.append(validator)

    @property
    def validator_count(self) -> int:
        """
        Quantidade de validadores registrados.
        """

        return len(self.validators)

    @property
    def validator_names(self) -> list[str]:
        """
        Retorna os nomes dos validadores registrados.
        """

        return [
            validator.name
            for validator in self.validators
        ]


