"""Test helpers that hide differences between Home Assistant versions.

Home Assistant ships its own plugin since 2026.11. The job for the minimum
version runs an older release and still needs the plugin before it. Once
hacs.json reaches 2026.11, the plugin import needs no fallback.

Never import this from conftest.py: the nested pytest run in
test_deprecations.py loads conftest before the plugin, and the plugin then
refuses to start because the recorder is already imported.
"""

from __future__ import annotations

import dataclasses
from typing import Any

try:
    from pytest_homeassistant.common import MockConfigEntry
except ModuleNotFoundError as error:
    if error.name != "pytest_homeassistant":
        raise
    from pytest_homeassistant_custom_component.common import MockConfigEntry

__all__ = ["MockConfigEntry", "device_info_value"]


def device_info_value(info: Any, key: str) -> Any:
    """Read one field of a DeviceInfo.

    DeviceInfo is a dict on 2026.10 and a dataclass from 2026.11; 2026.12
    deprecates reading the dataclass by key. Once hacs.json reaches 2026.11,
    read the attribute directly.
    """
    if dataclasses.is_dataclass(info):
        return getattr(info, key)
    return info[key]
