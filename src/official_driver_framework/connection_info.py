"""
Informações de conexão utilizadas pelos Official Driver Plugins.

Este módulo define um modelo canônico de conexão compartilhado por todos os
drivers oficiais do Audio Copilot.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True, slots=True)
class OfficialConnectionInfo:
    """
    Informações de conexão para um driver oficial.

    Attributes
    ----------
    host:
        Endereço IP ou hostname do equipamento.

    port:
        Porta TCP/UDP utilizada pela comunicação.
        Pode ser ``None`` quando o protocolo não utilizar porta fixa.

    protocol:
        Nome do protocolo utilizado.

    timeout:
        Tempo máximo (em segundos) para operações de conexão.

    username:
        Usuário opcional.

    password:
        Senha opcional.

    metadata:
        Informações adicionais específicas do fabricante.
    """

    host: str = "127.0.0.1"
    port: int | None = None
    protocol: str = "TCP"
    timeout: float = 5.0

    username: str | None = None
    password: str | None = None

    metadata: dict[str, object] = field(default_factory=dict)

    def __post_init__(self) -> None:
        """Valida os parâmetros básicos."""

        if not self.host:
            raise ValueError("host não pode ser vazio.")

        if self.port is not None and not (0 < self.port <= 65535):
            raise ValueError("port deve estar entre 1 e 65535.")

        if self.timeout <= 0:
            raise ValueError("timeout deve ser maior que zero.")

    @property
    def has_credentials(self) -> bool:
        """
        Retorna ``True`` quando usuário e senha foram informados.
        """
        return bool(self.username and self.password)

    def as_dict(self) -> dict[str, object]:
        """
        Retorna a conexão em formato serializável.
        """
        return {
            "host": self.host,
            "port": self.port,
            "protocol": self.protocol,
            "timeout": self.timeout,
            "username": self.username,
            "password": self.password,
            "metadata": dict(self.metadata),
        }

    def with_host(self, host: str) -> "OfficialConnectionInfo":
        """
        Retorna uma nova instância alterando apenas o host.
        """
        return OfficialConnectionInfo(
            host=host,
            port=self.port,
            protocol=self.protocol,
            timeout=self.timeout,
            username=self.username,
            password=self.password,
            metadata=dict(self.metadata),
        )

    def with_port(self, port: int | None) -> "OfficialConnectionInfo":
        """
        Retorna uma nova instância alterando apenas a porta.
        """
        return OfficialConnectionInfo(
            host=self.host,
            port=port,
            protocol=self.protocol,
            timeout=self.timeout,
            username=self.username,
            password=self.password,
            metadata=dict(self.metadata),
        )

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"host={self.host!r}, "
            f"port={self.port!r}, "
            f"protocol={self.protocol!r})"
        )


