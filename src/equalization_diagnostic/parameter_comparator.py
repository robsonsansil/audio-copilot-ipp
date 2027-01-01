"""
Audio Copilot 

Responsável por comparar parâmetros
numéricos da equalização.
"""


class ParameterComparator:
    """
    Compara parâmetros entre um canal
    e um perfil recomendado.
    """

    DEFAULT_GAIN_TOLERANCE = 1.0
    DEFAULT_FREQUENCY_TOLERANCE = 50.0
    DEFAULT_Q_TOLERANCE = 0.2
    DEFAULT_HPF_TOLERANCE = 10.0
    DEFAULT_LPF_TOLERANCE = 500.0

    def compare_gain(
        self,
        current: float,
        expected: float,
    ) -> float:
        """
        Retorna a diferença entre
        os valores de ganho.
        """

        return current - expected

    def compare_frequency(
        self,
        current: float,
        expected: float,
    ) -> float:
        """
        Retorna a diferença entre
        as frequências.
        """

        return current - expected

    def compare_q(
        self,
        current: float,
        expected: float,
    ) -> float:
        """
        Retorna a diferença entre
        os fatores Q.
        """

        return current - expected

    def compare_hpf(
        self,
        current: float,
        expected: float,
    ) -> float:
        """
        Retorna a diferença entre
        as frequências do HPF.
        """

        return current - expected

    def compare_lpf(
        self,
        current: float,
        expected: float,
    ) -> float:
        """
        Retorna a diferença entre
        as frequências do LPF.
        """

        return current - expected

    def is_within_tolerance(
        self,
        difference: float,
        tolerance: float,
    ) -> bool:
        """
        Verifica se um desvio está
        dentro da tolerância.
        """

        return abs(difference) <= tolerance

    def is_gain_ok(
        self,
        current: float,
        expected: float,
    ) -> bool:
        """
        Verifica o ganho.
        """

        return self.is_within_tolerance(
            self.compare_gain(
                current,
                expected,
            ),
            self.DEFAULT_GAIN_TOLERANCE,
        )

    def is_frequency_ok(
        self,
        current: float,
        expected: float,
    ) -> bool:
        """
        Verifica a frequência.
        """

        return self.is_within_tolerance(
            self.compare_frequency(
                current,
                expected,
            ),
            self.DEFAULT_FREQUENCY_TOLERANCE,
        )

    def is_q_ok(
        self,
        current: float,
        expected: float,
    ) -> bool:
        """
        Verifica o fator Q.
        """

        return self.is_within_tolerance(
            self.compare_q(
                current,
                expected,
            ),
            self.DEFAULT_Q_TOLERANCE,
        )

    def is_hpf_ok(
        self,
        current: float,
        expected: float,
    ) -> bool:
        """
        Verifica o HPF.
        """

        return self.is_within_tolerance(
            self.compare_hpf(
                current,
                expected,
            ),
            self.DEFAULT_HPF_TOLERANCE,
        )

    def is_lpf_ok(
        self,
        current: float,
        expected: float,
    ) -> bool:
        """
        Verifica o LPF.
        """

        return self.is_within_tolerance(
            self.compare_lpf(
                current,
                expected,
            ),
            self.DEFAULT_LPF_TOLERANCE,
        )

