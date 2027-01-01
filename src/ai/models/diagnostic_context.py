from dataclasses import dataclass, field


@dataclass
class DiagnosticContext:
    """
    Contexto recebido pela Engine.

    Toda informação necessária para execução das regras
    deverá estar aqui.
    """

    project = None

    event = None

    mixer = None

    channels: list = field(default_factory=list)

    scenes: list = field(default_factory=list)

    profiles: list = field(default_factory=list)

    presets: list = field(default_factory=list)

    metadata: dict = field(default_factory=dict)


