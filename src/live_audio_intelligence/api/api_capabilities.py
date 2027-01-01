"""
Public API capabilities for the Live Audio Intelligence.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class APICapabilities:
    """
    Represents the capabilities exposed by the
    Live Audio Intelligence Public API.
    """

    analyze: bool = True
    detect: bool = True
    predict: bool = True
    assist: bool = True
    enable: bool = True
    disable: bool = True
    status: bool = True
    history: bool = True

    def can_analyze(self) -> bool:
        """Returns whether analyze() is supported."""
        return self.analyze

    def can_detect(self) -> bool:
        """Returns whether detect() is supported."""
        return self.detect

    def can_predict(self) -> bool:
        """Returns whether predict() is supported."""
        return self.predict

    def can_assist(self) -> bool:
        """Returns whether assist() is supported."""
        return self.assist

    def can_enable(self) -> bool:
        """Returns whether enable() is supported."""
        return self.enable

    def can_disable(self) -> bool:
        """Returns whether disable() is supported."""
        return self.disable

    def can_status(self) -> bool:
        """Returns whether status() is supported."""
        return self.status

    def can_history(self) -> bool:
        """Returns whether history() is supported."""
        return self.history

