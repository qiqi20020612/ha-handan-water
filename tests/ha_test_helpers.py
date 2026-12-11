"""Expose the same test helpers on HA 2026.10 and newer versions."""

from importlib.util import find_spec

if find_spec("pytest_homeassistant") is not None:
    from pytest_homeassistant.common import MockConfigEntry, async_fire_time_changed
    from pytest_homeassistant.components.recorder.common import async_recorder_block_till_done
else:
    # HA 2026.10 predates the official pytest-homeassistant package.
    from pytest_homeassistant_custom_component.common import (
        MockConfigEntry,
        async_fire_time_changed,
    )
    from pytest_homeassistant_custom_component.components.recorder.common import (
        async_recorder_block_till_done,
    )

__all__ = ["MockConfigEntry", "async_fire_time_changed", "async_recorder_block_till_done"]
