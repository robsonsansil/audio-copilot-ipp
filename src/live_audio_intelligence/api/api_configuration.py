"""
Public API configuration for the Live Audio Intelligence.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class APIConfiguration:
    """
    Configuration for the Live Audio Intelligence Public API.
    """

    enabled: bool = True
    history_enabled: bool = True
    predictions_enabled: bool = True
    analysis_enabled: bool = True
    assistance_enabled: bool = True

    def is_enabled(self) -> bool:
        """
        Indicates whether the Public API is enabled.
        """
        return self.enabled

    def is_history_enabled(self) -> bool:
        """
        Indicates whether history operations are enabled.
        """
        return self.history_enabled

    def is_predictions_enabled(self) -> bool:
        """
        Indicates whether prediction operations are enabled.
        """
        return self.predictions_enabled

    def is_analysis_enabled(self) -> bool:
        """
        Indicates whether analysis operations are enabled.
        """
        return self.analysis_enabled

    def is_assistance_enabled(self) -> bool:
        """
        Indicates whether assistance operations are enabled.
        """
        return self.assistance_enabled

