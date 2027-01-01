"""
Testes do HardwareProfile.
"""

from console.hardware_profile import (
    HardwareProfile,
)


def create_profile() -> HardwareProfile:
    """
    Cria um perfil de hardware
    para os testes.
    """

    return HardwareProfile(
        input_channels=24,
        aux_buses=10,
        fx_engines=4,
        fx_returns=4,
        matrix_buses=0,
        dca_groups=0,
        mute_groups=6,
        main_outputs=2,
        monitor_outputs=10,
        headphone_outputs=1,
        usb_inputs=32,
        usb_outputs=32,
        ethernet_ports=1,
        midi_ports=0,
        local_preamps=20,
        digital_inputs=2,
        digital_outputs=2,
        stereo_channels=2,
    )


def test_input_channels() -> None:
    """
    Deve armazenar a quantidade
    de canais de entrada.
    """

    profile = create_profile()

    assert (
        profile.input_channels
        == 24
    )


def test_aux_buses() -> None:
    """
    Deve armazenar a quantidade
    de barramentos AUX.
    """

    profile = create_profile()

    assert (
        profile.aux_buses
        == 10
    )


def test_total_mix_buses() -> None:
    """
    Deve calcular corretamente
    a quantidade total de
    barramentos de mixagem.
    """

    profile = create_profile()

    assert (
        profile.total_mix_buses()
        == 12
    )


def test_supports_matrix_true() -> None:
    """
    Deve indicar suporte
    à Matrix.
    """

    profile = HardwareProfile(
        input_channels=16,
        aux_buses=8,
        fx_engines=4,
        fx_returns=4,
        matrix_buses=2,
        dca_groups=0,
        mute_groups=4,
        main_outputs=2,
        monitor_outputs=8,
        headphone_outputs=1,
        usb_inputs=16,
        usb_outputs=16,
        ethernet_ports=1,
        midi_ports=0,
        local_preamps=16,
        digital_inputs=0,
        digital_outputs=0,
        stereo_channels=2,
    )

    assert (
        profile.supports_matrix()
        is True
    )


def test_supports_matrix_false() -> None:
    """
    Não deve indicar suporte
    à Matrix.
    """

    profile = create_profile()

    assert (
        profile.supports_matrix()
        is False
    )


def test_supports_dca_true() -> None:
    """
    Deve indicar suporte
    a grupos DCA.
    """

    profile = HardwareProfile(
        input_channels=32,
        aux_buses=16,
        fx_engines=8,
        fx_returns=8,
        matrix_buses=6,
        dca_groups=8,
        mute_groups=8,
        main_outputs=2,
        monitor_outputs=16,
        headphone_outputs=1,
        usb_inputs=32,
        usb_outputs=32,
        ethernet_ports=2,
        midi_ports=2,
        local_preamps=32,
        digital_inputs=0,
        digital_outputs=0,
        stereo_channels=2,
    )

    assert (
        profile.supports_dca()
        is True
    )


def test_supports_dca_false() -> None:
    """
    Não deve indicar suporte
    a grupos DCA.
    """

    profile = create_profile()

    assert (
        profile.supports_dca()
        is False
    )


def test_supports_usb_true() -> None:
    """
    Deve indicar suporte
    à interface USB.
    """

    profile = create_profile()

    assert (
        profile.supports_usb()
        is True
    )


def test_supports_usb_false() -> None:
    """
    Não deve indicar suporte
    à interface USB.
    """

    profile = HardwareProfile(
        input_channels=8,
        aux_buses=2,
        fx_engines=2,
        fx_returns=2,
        matrix_buses=0,
        dca_groups=0,
        mute_groups=0,
        main_outputs=2,
        monitor_outputs=2,
        headphone_outputs=1,
        usb_inputs=0,
        usb_outputs=0,
        ethernet_ports=1,
        midi_ports=0,
        local_preamps=8,
        digital_inputs=0,
        digital_outputs=0,
        stereo_channels=0,
    )

    assert (
        profile.supports_usb()
        is False
    )


def test_supports_midi_true() -> None:
    """
    Deve indicar suporte
    à interface MIDI.
    """

    profile = HardwareProfile(
        input_channels=32,
        aux_buses=16,
        fx_engines=8,
        fx_returns=8,
        matrix_buses=6,
        dca_groups=8,
        mute_groups=8,
        main_outputs=2,
        monitor_outputs=16,
        headphone_outputs=1,
        usb_inputs=32,
        usb_outputs=32,
        ethernet_ports=2,
        midi_ports=2,
        local_preamps=32,
        digital_inputs=0,
        digital_outputs=0,
        stereo_channels=2,
    )

    assert (
        profile.supports_midi()
        is True
    )


def test_supports_midi_false() -> None:
    """
    Não deve indicar suporte
    à interface MIDI.
    """

    profile = create_profile()

    assert (
        profile.supports_midi()
        is False
    )


def test_equals() -> None:
    """
    Deve considerar iguais
    dois perfis idênticos.
    """

    first = create_profile()

    second = create_profile()

    assert (
        first == second
    )


def test_not_equals() -> None:
    """
    Deve considerar diferentes
    dois perfis distintos.
    """

    first = create_profile()

    second = HardwareProfile(
        input_channels=16,
        aux_buses=8,
        fx_engines=4,
        fx_returns=4,
        matrix_buses=0,
        dca_groups=0,
        mute_groups=4,
        main_outputs=2,
        monitor_outputs=8,
        headphone_outputs=1,
        usb_inputs=16,
        usb_outputs=16,
        ethernet_ports=1,
        midi_ports=0,
        local_preamps=16,
        digital_inputs=0,
        digital_outputs=0,
        stereo_channels=2,
    )

    assert (
        first != second
    )


