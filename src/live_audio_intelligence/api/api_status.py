"""
Public API status model for the Live Audio Intelligence.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class APIStatus:
    """
    Represents the current status of the Live Audio Intelligence Public API.
    """

    available: bool = True
    initialized: bool = False
    monitoring: bool = False
    analyzing: bool = False
    assisting: bool = False
    version: str = "1.0"

    def is_available(self) -> bool:
        """
        Returns whether the API is available.
        """
        return self.available

    def is_initialized(self) -> bool:
        """
        Returns whether the API has been initialized.
        """
        return self.initialized

    def is_monitoring(self) -> bool:
        """
        Returns whether continuous monitoring is active.
        """
        return self.monitoring

    def is_analyzing(self) -> bool:
        """
        Returns whether audio analysis is active.
        """
        return self.analyzing

    def is_assisting(self) -> bool:
        """
        Returns whether intelligent assistances are active.
        """
        return self.assisting

