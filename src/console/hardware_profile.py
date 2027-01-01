"""
Audio Copilot 

Define o perfil de hardware
de um console de áudio.
"""

from dataclasses import (
    dataclass,
)


@dataclass(
    frozen=True,
    slots=True,
)
class HardwareProfile:
    """
    Representa os recursos
    físicos disponíveis em
    um console de áudio.
    """

    input_channels: int

    aux_buses: int

    fx_engines: int

    fx_returns: int

    matrix_buses: int

    dca_groups: int

    mute_groups: int

    main_outputs: int

    monitor_outputs: int

    headphone_outputs: int

    usb_inputs: int

    usb_outputs: int

    ethernet_ports: int

    midi_ports: int

    local_preamps: int

    digital_inputs: int

    digital_outputs: int

    stereo_channels: int

    def total_mix_buses(
        self,
    ) -> int:
        """
        Retorna a quantidade
        total de barramentos
        de mixagem.
        """

        return (
            self.aux_buses
            + self.matrix_buses
            + self.main_outputs
        )

    def supports_matrix(
        self,
    ) -> bool:
        """
        Indica se o hardware
        possui Matrix.
        """

        return (
            self.matrix_buses > 0
        )

    def supports_dca(
        self,
    ) -> bool:
        """
        Indica se o hardware
        possui grupos DCA.
        """

        return (
            self.dca_groups > 0
        )

    def supports_usb(
        self,
    ) -> bool:
        """
        Indica se possui
        interface USB.
        """

        return (
            self.usb_inputs > 0
            or self.usb_outputs > 0
        )

    def supports_midi(
        self,
    ) -> bool:
        """
        Indica se possui
        portas MIDI.
        """

        return (
            self.midi_ports > 0
        )

