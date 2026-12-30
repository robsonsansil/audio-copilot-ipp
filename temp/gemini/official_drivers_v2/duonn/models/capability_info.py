"""Modelo canônico de capabilities da Duonn."""

from dataclasses import dataclass

from official_driver_framework import OfficialCapabilities, OfficialCapability


@dataclass(frozen=True)
class DuonnCapabilityInfo(OfficialCapability):
    """Capability específica da família Duonn (Atrium/Axios)."""

    supports_snapshots: bool = False
    supports_scenes: bool = False
    supports_dca: bool = False
    supports_groups: bool = False
    supports_recording: bool = False
    supports_remote_control: bool = False
    supports_usb_recording: bool = False


def build_default_capabilities(
    *,
    snapshots: bool = False,
    scenes: bool = False,
    dca: bool = False,
    groups: bool = False,
    recording: bool = False,
    remote_control: bool = False,
    usb_recording: bool = False,
) -> OfficialCapabilities:
    return OfficialCapabilities(
        items=(
            DuonnCapabilityInfo(_name="snapshots", _supported=snapshots, aliases=("scenes",), supports_snapshots=snapshots),
            DuonnCapabilityInfo(_name="scenes", _supported=scenes, supports_scenes=scenes),
            DuonnCapabilityInfo(_name="dca", _supported=dca, supports_dca=dca),
            DuonnCapabilityInfo(_name="groups", _supported=groups, supports_groups=groups),
            DuonnCapabilityInfo(_name="recording", _supported=recording, supports_recording=recording),
            DuonnCapabilityInfo(_name="remote_control", _supported=remote_control, supports_remote_control=remote_control),
            DuonnCapabilityInfo(_name="usb_recording", _supported=usb_recording, supports_usb_recording=usb_recording),
        )
    )
