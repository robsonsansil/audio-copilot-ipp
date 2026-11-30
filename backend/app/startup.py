"""
Audio Copilot IPP

Inicialização do sistema.
"""

from app.configuration_manager import ConfigurationManager
from app.system_validator import SystemValidator
from app.logger import Logger


class Startup:
    """Responsável pela inicialização do Audio Copilot."""

    def initialize(self):

        # Componentes da aplicação
        config = ConfigurationManager()
        validator = SystemValidator()
        logger = Logger()

        # Cabeçalho
        print("=" * 50)
        print(f"{config.app_name:^50}")
        print(f"Versão {config.version:^41}")
        print("=" * 50)

        print()
        print("Inicializando sistema...\n")

        # Configuração
        print("✓ Configuração carregada")
        logger.info("Configuração carregada.")

        print()

        # Estrutura do projeto
        validator.validate()
        logger.info("Estrutura do projeto validada.")

        print()

        # Configuração da Ui24R
        print("Configuração da Ui24R")
        print(f"Host : {config.ui24r_host}")
        print(f"Porta: {config.ui24r_port}")

        logger.info(
            f"Configuração Ui24R carregada ({config.ui24r_host}:{config.ui24r_port})."
        )

        print()

        # Inicialização concluída
        print("✓ Sistema iniciado")
        logger.info("Sistema iniciado com sucesso.")

        print()
        print("Audio Copilot pronto para operar.")