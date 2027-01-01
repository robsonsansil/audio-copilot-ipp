from enum import Enum


class DiagnosticCategory(Enum):
    """
    Categoria do diagnóstico.
    """

    GENERAL = "general"

    CHANNEL = "channel"

    MICROPHONE = "microphone"

    EQUALIZATION = "equalization"

    COMPRESSOR = "compressor"

    GATE = "gate"

    GAIN = "gain"

    PHANTOM = "phantom"

    AUX = "aux"

    FX = "fx"

    MONITOR = "monitor"

    ROUTING = "routing"

    SCENE = "scene"

    EVENT = "event"

    PROJECT = "project"

    SYSTEM = "system"

    @property
    def label(self) -> str:
        labels = {
            DiagnosticCategory.GENERAL: "Geral",
            DiagnosticCategory.CHANNEL: "Canal",
            DiagnosticCategory.MICROPHONE: "Microfone",
            DiagnosticCategory.EQUALIZATION: "Equalização",
            DiagnosticCategory.COMPRESSOR: "Compressor",
            DiagnosticCategory.GATE: "Gate",
            DiagnosticCategory.GAIN: "Ganho",
            DiagnosticCategory.PHANTOM: "Phantom Power",
            DiagnosticCategory.AUX: "Auxiliar",
            DiagnosticCategory.FX: "Efeitos",
            DiagnosticCategory.MONITOR: "Monitor",
            DiagnosticCategory.ROUTING: "Roteamento",
            DiagnosticCategory.SCENE: "Cena",
            DiagnosticCategory.EVENT: "Evento",
            DiagnosticCategory.PROJECT: "Projeto",
            DiagnosticCategory.SYSTEM: "Sistema",
        }

        return labels[self]


