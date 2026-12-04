"""Config flow per Alperia Bolletta."""
from __future__ import annotations

import voluptuous as vol

from homeassistant.config_entries import ConfigFlow, ConfigFlowResult, OptionsFlow
from homeassistant.core import callback
from homeassistant.helpers import selector

from .const import (
    CONF_DISPATCH, CONF_ENERGY_PRICE, CONF_EXCISE, CONF_FIXED_GRID,
    CONF_FIXED_SALE, CONF_GRID_VAR, CONF_LOSS_PCT, CONF_POWER_KW,
    CONF_POWER_PRICE, CONF_SOURCE, CONF_TV_FEE, CONF_TV_MONTHS, CONF_VAT,
    DEFAULTS, DOMAIN,
)


def _num(maximum: float, step: float = 0.000001):
    return selector.NumberSelector(
        selector.NumberSelectorConfig(
            min=0, max=maximum, step=step, mode=selector.NumberSelectorMode.BOX
        )
    )


def _tariff_schema(d: dict) -> dict:
    return {
        vol.Required(CONF_POWER_KW, default=d[CONF_POWER_KW]): _num(100, 0.5),
        vol.Required(CONF_ENERGY_PRICE, default=d[CONF_ENERGY_PRICE]): _num(2),
        vol.Required(CONF_LOSS_PCT, default=d[CONF_LOSS_PCT]): _num(1, 0.001),
        vol.Required(CONF_DISPATCH, default=d[CONF_DISPATCH]): _num(2),
        vol.Required(CONF_GRID_VAR, default=d[CONF_GRID_VAR]): _num(2),
        vol.Required(CONF_FIXED_SALE, default=d[CONF_FIXED_SALE]): _num(100, 0.01),
        vol.Required(CONF_FIXED_GRID, default=d[CONF_FIXED_GRID]): _num(100, 0.01),
        vol.Required(CONF_POWER_PRICE, default=d[CONF_POWER_PRICE]): _num(20),
        vol.Required(CONF_EXCISE, default=d[CONF_EXCISE]): _num(1),
        vol.Required(CONF_VAT, default=d[CONF_VAT]): _num(1, 0.01),
        vol.Required(CONF_TV_FEE, default=d[CONF_TV_FEE]): _num(100, 0.01),
        vol.Required(CONF_TV_MONTHS, default=d[CONF_TV_MONTHS]): _num(12, 1),
    }


class AlperiaConfigFlow(ConfigFlow, domain=DOMAIN):
    VERSION = 1

    async def async_step_user(self, user_input=None) -> ConfigFlowResult:
        if user_input is not None:
            return self.async_create_entry(title="Alperia Bolletta", data={}, options=user_input)
        schema = {
            vol.Required(CONF_SOURCE): selector.EntitySelector(
                selector.EntitySelectorConfig(domain="sensor", device_class="energy")
            ),
            **_tariff_schema(DEFAULTS),
        }
        return self.async_show_form(step_id="user", data_schema=vol.Schema(schema))

    @staticmethod
    @callback
    def async_get_options_flow(config_entry) -> OptionsFlow:
        return AlperiaOptionsFlow()


class AlperiaOptionsFlow(OptionsFlow):
    async def async_step_init(self, user_input=None) -> ConfigFlowResult:
        if user_input is not None:
            return self.async_create_entry(data=user_input)
        cur = {**DEFAULTS, **self.config_entry.options}
        schema = {
            vol.Required(CONF_SOURCE, default=cur[CONF_SOURCE]): selector.EntitySelector(
                selector.EntitySelectorConfig(domain="sensor", device_class="energy")
            ),
            **_tariff_schema(cur),
        }
        return self.async_show_form(step_id="init", data_schema=vol.Schema(schema))
