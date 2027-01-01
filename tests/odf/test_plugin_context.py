"""
Testes unitÃ¡rios para official_driver_framework.plugin_context.
"""

from __future__ import annotations

import logging

from official_driver_framework.constants import DEFAULT_LOGGER_NAME
from official_driver_framework.plugin_context import PluginContext


def test_default_context_creates_logger() -> None:
    context = PluginContext.default()

    assert isinstance(context, PluginContext)
    assert isinstance(context.logger, logging.Logger)
    assert context.logger.name == DEFAULT_LOGGER_NAME


def test_default_context_has_empty_configuration() -> None:
    context = PluginContext.default()

    assert context.configuration == {}


def test_default_context_has_empty_services() -> None:
    context = PluginContext.default()

    assert context.services == {}


def test_get_service_returns_registered_service() -> None:
    context = PluginContext(
        services={
            "database": object(),
        }
    )

    service = context.get_service("database")

    assert service is context.services["database"]


def test_get_service_returns_default_when_missing() -> None:
    context = PluginContext()

    sentinel = object()

    assert context.get_service("missing", sentinel) is sentinel


def test_has_service_returns_true_when_registered() -> None:
    context = PluginContext(
        services={
            "cache": object(),
        }
    )

    assert context.has_service("cache") is True


def test_has_service_returns_false_when_missing() -> None:
    context = PluginContext()

    assert context.has_service("cache") is False


def test_get_config_returns_registered_value() -> None:
    context = PluginContext(
        configuration={
            "host": "127.0.0.1",
        }
    )

    assert context.get_config("host") == "127.0.0.1"


def test_get_config_returns_default_when_missing() -> None:
    context = PluginContext()

    assert context.get_config("host", "localhost") == "localhost"


def test_has_config_returns_true_when_present() -> None:
    context = PluginContext(
        configuration={
            "timeout": 5,
        }
    )

    assert context.has_config("timeout") is True


def test_has_config_returns_false_when_missing() -> None:
    context = PluginContext()

    assert context.has_config("timeout") is False


def test_with_logger_returns_new_instance() -> None:
    logger = logging.getLogger("custom")

    original = PluginContext.default()

    cloned = original.with_logger(logger)

    assert cloned is not original
    assert cloned.logger is logger

    assert cloned.configuration == original.configuration
    assert cloned.configuration is not original.configuration

    assert cloned.services == original.services
    assert cloned.services is not original.services


def test_with_configuration_returns_new_instance() -> None:
    original = PluginContext.default()

    configuration = {
        "ip": "192.168.0.10",
    }

    cloned = original.with_configuration(configuration)

    assert cloned is not original
    assert cloned.configuration == configuration
    assert cloned.configuration is not configuration

    assert cloned.logger is original.logger

    assert cloned.services == original.services
    assert cloned.services is not original.services


def test_with_services_returns_new_instance() -> None:
    original = PluginContext.default()

    services = {
        "transport": object(),
    }

    cloned = original.with_services(services)

    assert cloned is not original
    assert cloned.services == services
    assert cloned.services is not services

    assert cloned.logger is original.logger

    assert cloned.configuration == original.configuration
    assert cloned.configuration is not original.configuration


def test_repr_contains_summary_information() -> None:
    context = PluginContext(
        logger=logging.getLogger("plugin"),
        configuration={"a": 1},
        services={"b": 2},
    )

    representation = repr(context)

    assert "PluginContext" in representation
    assert "configuration=1 itens" in representation
    assert "services=1 serviços" in representation

