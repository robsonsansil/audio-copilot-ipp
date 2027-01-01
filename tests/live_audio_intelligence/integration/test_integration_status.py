"""
Testes unitários para integration_status.py

I-105.7 — Final Integration
"""

from datetime import datetime

from src.audio_copilot.live_audio_intelligence.integration.integration_status import (
    IntegrationState,
    IntegrationStatus,
)


def test_default_status():
    """Deve criar um status padrão."""

    status = IntegrationStatus()

    assert status.state == IntegrationState.NOT_STARTED

    assert status.started_at is None
    assert status.finished_at is None

    assert status.total_modules == 0
    assert status.validated_modules == 0
    assert status.failed_modules == 0

    assert status.messages == []


def test_is_running():
    """Deve indicar quando a integração está em execução."""

    status = IntegrationStatus()

    assert status.is_running is False

    status.start()

    assert status.is_running is True


def test_is_success():
    """Deve indicar sucesso."""

    status = IntegrationStatus()

    assert status.is_success is False

    status.finish_success()

    assert status.is_success is True


def test_is_failed():
    """Deve indicar falha."""

    status = IntegrationStatus()

    assert status.is_failed is False

    status.finish_failure()

    assert status.is_failed is True


def test_progress_without_modules():
    """Sem módulos o progresso deve ser zero."""

    status = IntegrationStatus()

    assert status.progress == 0.0


def test_progress():
    """Deve calcular corretamente o progresso."""

    status = IntegrationStatus()

    status.total_modules = 20
    status.validated_modules = 5

    assert status.progress == 25.0


def test_progress_rounding():
    """Deve arredondar corretamente."""

    status = IntegrationStatus()

    status.total_modules = 3
    status.validated_modules = 2

    assert status.progress == 66.67


def test_start():
    """Deve iniciar a integração."""

    status = IntegrationStatus()

    status.start()

    assert status.state == IntegrationState.RUNNING
    assert isinstance(status.started_at, datetime)
    assert status.finished_at is None


def test_finish_success():
    """Deve finalizar com sucesso."""

    status = IntegrationStatus()

    status.start()
    status.finish_success()

    assert status.state == IntegrationState.SUCCESS
    assert isinstance(status.finished_at, datetime)


def test_finish_failure():
    """Deve finalizar com falha."""

    status = IntegrationStatus()

    status.start()
    status.finish_failure()

    assert status.state == IntegrationState.FAILED
    assert isinstance(status.finished_at, datetime)


def test_register_success():
    """Deve registrar sucesso."""

    status = IntegrationStatus()

    status.register_success()
    status.register_success()

    assert status.validated_modules == 2


def test_register_failure():
    """Deve registrar falha."""

    status = IntegrationStatus()

    status.register_failure()

    assert status.failed_modules == 1


def test_add_message():
    """Deve adicionar mensagens."""

    status = IntegrationStatus()

    status.add_message("Mensagem 1")
    status.add_message("Mensagem 2")

    assert len(status.messages) == 2
    assert status.messages[0] == "Mensagem 1"
    assert status.messages[1] == "Mensagem 2"


def test_clear_messages():
    """Deve remover todas as mensagens."""

    status = IntegrationStatus()

    status.add_message("A")
    status.add_message("B")

    status.clear_messages()

    assert status.messages == []


def test_summary():
    """Deve gerar resumo consistente."""

    status = IntegrationStatus()

    status.total_modules = 10
    status.validated_modules = 8
    status.failed_modules = 2

    status.add_message("Pipeline validado")

    summary = status.summary

    assert summary["state"] == "not_started"
    assert summary["total_modules"] == 10
    assert summary["validated_modules"] == 8
    assert summary["failed_modules"] == 2
    assert summary["progress"] == 80.0
    assert summary["messages"] == ["Pipeline validado"]


def test_summary_after_success():
    """Resumo deve refletir sucesso."""

    status = IntegrationStatus()

    status.total_modules = 5
    status.validated_modules = 5

    status.finish_success()

    summary = status.summary

    assert summary["state"] == "success"
    assert summary["progress"] == 100.0


def test_reset():
    """Deve restaurar o estado inicial."""

    status = IntegrationStatus()

    status.start()

    status.total_modules = 10
    status.validated_modules = 7
    status.failed_modules = 1

    status.add_message("Teste")

    status.reset()

    assert status.state == IntegrationState.NOT_STARTED

    assert status.started_at is None
    assert status.finished_at is None

    assert status.total_modules == 0
    assert status.validated_modules == 0
    assert status.failed_modules == 0

    assert status.messages == []


def test_multiple_messages():
    """Deve preservar a ordem das mensagens."""

    status = IntegrationStatus()

    for i in range(10):
        status.add_message(f"Mensagem {i}")

    assert len(status.messages) == 10

    for i in range(10):
        assert status.messages[i] == f"Mensagem {i}"


