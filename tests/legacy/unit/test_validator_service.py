"""
==========================================================
Audio Copilot 

test_validator_service.py

Testes do ValidatorService.

Autor: Robson Sanches Silva
Projeto: Audio Copilot 
==========================================================
"""

from ai.models.mixer_config import MixerConfig
from ai.models.validation_result import ValidationResult

from ai.services.validator_service import ValidatorService

from ai.validators.aux_validator import AuxValidator
from ai.validators.compressor_validator import CompressorValidator
from ai.validators.fx_validator import FXValidator
from ai.validators.gain_validator import GainValidator
from ai.validators.gate_validator import GateValidator
from ai.validators.phantom_validator import PhantomValidator
from ai.validators.routing_validator import RoutingValidator


# ==========================================================
# Utilitário
# ==========================================================


def criar_service() -> ValidatorService:

    return ValidatorService()


def criar_mixer() -> MixerConfig:

    return MixerConfig()


# ==========================================================
# Testes
# ==========================================================


def test_service_created():

    service = criar_service()

    assert service is not None


def test_validate_returns_validation_result():

    service = criar_service()

    resultado = service.validate(
        criar_mixer()
    )

    assert isinstance(
        resultado,
        ValidationResult
    )


def test_validate_empty_configuration():

    service = criar_service()

    resultado = service.validate(
        criar_mixer()
    )

    assert resultado.total == 0
    assert resultado.is_valid


def test_validators_registered():

    service = criar_service()

    assert len(service.validators) == 7


def test_gain_validator_registered():

    service = criar_service()

    assert any(
        isinstance(v, GainValidator)
        for v in service.validators
    )


def test_phantom_validator_registered():

    service = criar_service()

    assert any(
        isinstance(v, PhantomValidator)
        for v in service.validators
    )


def test_gate_validator_registered():

    service = criar_service()

    assert any(
        isinstance(v, GateValidator)
        for v in service.validators
    )


def test_compressor_validator_registered():

    service = criar_service()

    assert any(
        isinstance(v, CompressorValidator)
        for v in service.validators
    )


def test_routing_validator_registered():

    service = criar_service()

    assert any(
        isinstance(v, RoutingValidator)
        for v in service.validators
    )


def test_aux_validator_registered():

    service = criar_service()

    assert any(
        isinstance(v, AuxValidator)
        for v in service.validators
    )


def test_fx_validator_registered():

    service = criar_service()

    assert any(
        isinstance(v, FXValidator)
        for v in service.validators
    )


def test_validate_multiple_times():

    service = criar_service()

    mixer = criar_mixer()

    r1 = service.validate(mixer)
    r2 = service.validate(mixer)

    assert isinstance(
        r1,
        ValidationResult
    )

    assert isinstance(
        r2,
        ValidationResult
    )


def test_result_is_iterable():

    service = criar_service()

    resultado = service.validate(
        criar_mixer()
    )

    assert list(resultado) == []


def test_result_length():

    service = criar_service()

    resultado = service.validate(
        criar_mixer()
    )

    assert len(resultado) == 0



