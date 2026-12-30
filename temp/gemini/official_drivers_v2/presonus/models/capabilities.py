"""Shim de retrocompatibilidade para capabilities da PreSonus."""

from dataclasses import dataclass

from official_driver_framework import OfficialCapabilities

from .capability_info import build_default_capabilities


@dataclass(slots=True)
class Capabilities:
    supports_snapshots: bool = False
    supports_scenes: bool = False
    supports_dca: bool = False
    supports_groups: bool = False
    supports_recording: bool = False
    supports_remote_control: bool = False
    supports_usb_recording: bool = False

    def __bool__(self) -> bool:
        return any((
            self.supports_snapshots, self.supports_scenes, self.supports_dca,
            self.supports_groups, self.supports_recording, self.supports_remote_control,
            self.supports_usb_recording,
        ))

    def has_snapshots(self) -> bool:
        return self.supports_snapshots

    def has_dca(self) -> bool:
        return self.supports_dca

    def has_groups(self) -> bool:
        return self.supports_groups

    def has_recording(self) -> bool:
        return self.supports_recording

    def has_remote_control(self) -> bool:
        return self.supports_remote_control

    def to_domain(self) -> OfficialCapabilities:
        return build_default_capabilities(
            snapshots=self.supports_snapshots, scenes=self.supports_scenes,
            dca=self.supports_dca, groups=self.supports_groups,
            recording=self.supports_recording, remote_control=self.supports_remote_control,
            usb_recording=self.supports_usb_recording,
        )

    @classmethod
    def from_domain(cls, capabilities: OfficialCapabilities) -> "Capabilities":
        return cls(
            supports_snapshots=capabilities.has("snapshots"),
            supports_scenes=capabilities.has("scenes"),
            supports_dca=capabilities.has("dca"),
            supports_groups=capabilities.has("groups"),
            supports_recording=capabilities.has("recording"),
            supports_remote_control=capabilities.has("remote_control"),
            supports_usb_recording=capabilities.has("usb_recording"),
        )
