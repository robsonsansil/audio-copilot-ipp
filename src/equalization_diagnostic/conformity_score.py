"""
Audio Copilot IPP

Calcula o score de conformidade
da equalização do canal.
"""


class ConformityScore:
    """
    Responsável por calcular o
    percentual de conformidade
    entre a configuração atual
    e o perfil recomendado.
    """

    def calculate(
        self,
        gain_ok: bool = True,
        frequency_ok: bool = True,
        q_ok: bool = True,
        hpf_ok: bool = True,
        lpf_ok: bool = True,
    ) -> float:
        """
        Calcula o score de conformidade.

        Cada parâmetro possui o mesmo peso.

        Retorna um valor entre
        0.0 e 100.0.
        """

        checks = [
            gain_ok,
            frequency_ok,
            q_ok,
            hpf_ok,
            lpf_ok,
        ]

        total = len(checks)

        passed = sum(checks)

        return round((passed / total) * 100, 2)