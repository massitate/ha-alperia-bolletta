"""Sensori di stima bolletta."""
from __future__ import annotations

from datetime import datetime

from homeassistant.components.sensor import SensorDeviceClass, SensorEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import ATTR_UNIT_OF_MEASUREMENT, UnitOfEnergy
from homeassistant.core import HomeAssistant, callback
from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.event import async_track_state_change_event, async_track_time_change
from homeassistant.util import dt as dt_util
from homeassistant.util.unit_conversion import EnergyConverter

from .calc import compute_bill
from .const import CONF_SOURCE, DEFAULTS, DOMAIN

SENSORS = (
    ("totale_da_pagare", "Bolletta stimata (con canone TV)", "€", SensorDeviceClass.MONETARY, 2),
    ("totale_bolletta", "Bolletta stimata (senza canone TV)", "€", SensorDeviceClass.MONETARY, 2),
    ("costo_medio_kwh", "Costo medio al kWh", "€/kWh", None, 4),
)


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry, async_add_entities) -> None:
    async_add_entities(AlperiaSensor(entry, *s) for s in SENSORS)


class AlperiaSensor(SensorEntity):
    _attr_should_poll = False
    _attr_has_entity_name = True

    def __init__(self, entry, key, name, unit, device_class, precision) -> None:
        self._entry = entry
        self._key = key
        self._attr_name = name
        self._attr_native_unit_of_measurement = unit
        self._attr_device_class = device_class
        self._attr_suggested_display_precision = precision
        self._attr_unique_id = f"{entry.entry_id}_{key}"
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, entry.entry_id)}, name="Alperia Bolletta"
        )
        self._bill: dict = {}

    @property
    def _params(self) -> dict:
        return {**DEFAULTS, **self._entry.options}

    @callback
    def _recalc(self, *_args) -> None:
        source = self._params[CONF_SOURCE]
        state = self.hass.states.get(source)
        try:
            kwh = EnergyConverter.convert(
                float(state.state),
                state.attributes.get(ATTR_UNIT_OF_MEASUREMENT, UnitOfEnergy.KILO_WATT_HOUR),
                UnitOfEnergy.KILO_WATT_HOUR,
            )
        except (AttributeError, TypeError, ValueError, HomeAssistantError):
            self._bill = {}
        else:
            self._bill = compute_bill(kwh, dt_util.now().month, self._params)
            self._bill["kwh_mese"] = kwh
        self.async_write_ha_state()

    async def async_added_to_hass(self) -> None:
        source = self._params[CONF_SOURCE]
        self.async_on_remove(
            async_track_state_change_event(self.hass, [source], self._recalc)
        )
        self.async_on_remove(
            async_track_time_change(self.hass, self._recalc, hour=0, minute=0, second=10)
        )
        self._recalc()

    @property
    def native_value(self):
        return self._bill.get(self._key)

    @property
    def available(self) -> bool:
        return bool(self._bill) and self._bill.get(self._key) is not None

    @property
    def extra_state_attributes(self) -> dict:
        if self._key != "totale_da_pagare" or not self._bill:
            return {}
        return {k: v for k, v in self._bill.items() if k != "totale_da_pagare"}
