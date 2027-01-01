"""
Audio Copilot 

Priorização dos problemas
encontrados na equalização.
"""


class IssuePrioritizer:
    """
    Responsável por classificar
    os problemas encontrados
    conforme sua prioridade.
    """

    PRIORITY_CRITICAL = "Crítica"
    PRIORITY_HIGH = "Alta"
    PRIORITY_MEDIUM = "Média"
    PRIORITY_LOW = "Baixa"

    def prioritize(
        self,
        issue: str,
    ) -> str:
        """
        Retorna a prioridade
        de um problema.
        """

        critical = {
            "ENABLE_EQUALIZER",
        }

        high = {
            "ENABLE_HPF",
            "ENABLE_LPF",
        }

        medium = {
            "ADJUST_LOW_GAIN",
            "ADJUST_LOW_MID_GAIN",
            "ADJUST_HIGH_MID_GAIN",
            "ADJUST_HIGH_GAIN",
        }

        low = {
            "REVIEW_EQUALIZATION",
            "NONE",
        }

        if issue in critical:
            return self.PRIORITY_CRITICAL

        if issue in high:
            return self.PRIORITY_HIGH

        if issue in medium:
            return self.PRIORITY_MEDIUM

        if issue in low:
            return self.PRIORITY_LOW

        return self.PRIORITY_LOW

