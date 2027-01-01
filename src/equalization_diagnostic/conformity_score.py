"""
Audio Copilot 

Calcula o score de conformidade
da equalização.
"""


class ConformityScore:
    """
    Calcula o percentual de conformidade
    entre a configuração atual do canal
    e o perfil recomendado.
    """

    def _create_check_list(
        self,
        gain_ok: bool,
        frequency_ok: bool,
        q_ok: bool,
        hpf_ok: bool,
        lpf_ok: bool,
    ) -> list[bool]:
        """
        Cria a lista de verificações
        de conformidade.
        """

        return [
            gain_ok,
            frequency_ok,
            q_ok,
            hpf_ok,
            lpf_ok,
        ]

    def _calculate_score(
        self,
        checks: list[bool],
    ) -> float:
        """
        Calcula o percentual de
        conformidade.
        """

        total = len(
            checks
        )

        passed = sum(
            checks
        )

        return round(
            (passed / total) * 100,
            2,
        )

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

        Cada verificação possui o
        mesmo peso.

        Retorna um valor entre
        0.0 e 100.0.
        """

        checks = self._create_check_list(
            gain_ok=gain_ok,
            frequency_ok=frequency_ok,
            q_ok=q_ok,
            hpf_ok=hpf_ok,
            lpf_ok=lpf_ok,
        )

        return self._calculate_score(
            checks,
        )

