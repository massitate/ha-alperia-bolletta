"""Costanti per Alperia Bolletta."""

DOMAIN = "alperia_bolletta"

CONF_SOURCE = "source_entity"
CONF_POWER_KW = "power_kw"
CONF_ENERGY_PRICE = "energy_price"
CONF_LOSS_PCT = "loss_pct"
CONF_DISPATCH = "dispatch_price"
CONF_GRID_VAR = "grid_variable_price"
CONF_FIXED_SALE = "fixed_sale"
CONF_FIXED_GRID = "fixed_grid"
CONF_POWER_PRICE = "power_price"
CONF_EXCISE = "excise"
CONF_VAT = "vat"
CONF_TV_FEE = "tv_fee"
CONF_TV_MONTHS = "tv_months"

# Valori di default: bolletta Alperia ottobre 2026 (Smile Easy Summer)
DEFAULTS = {
    CONF_POWER_KW: 10.0,
    CONF_ENERGY_PRICE: 0.09336,
    CONF_LOSS_PCT: 0.10,
    CONF_DISPATCH: 0.014642,
    CONF_GRID_VAR: 0.047883,
    CONF_FIXED_SALE: 7.95,
    CONF_FIXED_GRID: 1.92,
    CONF_POWER_PRICE: 1.976667,
    CONF_EXCISE: 0.0227,
    CONF_VAT: 0.10,
    CONF_TV_FEE: 9.0,
    CONF_TV_MONTHS: 10,
}
