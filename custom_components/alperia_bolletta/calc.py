"""Calcolo della bolletta (nessuna dipendenza da Home Assistant)."""
from __future__ import annotations

from decimal import ROUND_HALF_UP, Decimal


def _r2(value: float) -> float:
    return float(Decimal(str(value)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def _r0(value: float) -> int:
    return int(Decimal(str(value)).quantize(Decimal("1"), rounding=ROUND_HALF_UP))


def compute_bill(kwh: float, month: int, p: dict) -> dict:
    """Stima la bolletta di un mese con i parametri tariffari p (chiavi di const.DEFAULTS).

    La bolletta fattura i kWh arrotondati all'intero (82,90 kWh letti -> 83 kWh in tutte
    le righe), quindi il calcolo parte dallo stesso valore.
    """
    kwh = _r0(kwh)
    energia = _r2(kwh * p["energy_price"])
    perdite = _r2(_r0(kwh * p["loss_pct"]) * p["energy_price"])
    dispacc = _r2(kwh * p["dispatch_price"])
    rete = _r2(kwh * p["grid_variable_price"])
    consumi = _r2(energia + perdite + dispacc + rete)
    fissa = _r2(_r2(p["fixed_sale"]) + _r2(p["fixed_grid"]))
    potenza = _r2(p["power_kw"] * p["power_price"])
    imponibile = _r2(consumi + fissa + potenza)
    accise = _r2(kwh * p["excise"])
    iva = _r2((imponibile + accise) * p["vat"])
    totale_bolletta = _r2(imponibile + accise + iva)
    canone = p["tv_fee"] if month <= int(p["tv_months"]) else 0.0
    return {
        "quota_consumi": consumi,
        "quota_fissa": fissa,
        "quota_potenza": potenza,
        "accise": accise,
        "iva": iva,
        "totale_bolletta": totale_bolletta,
        "canone_tv": canone,
        "totale_da_pagare": _r2(totale_bolletta + canone),
        "costo_medio_kwh": round(totale_bolletta / kwh, 4) if kwh > 0 else None,
    }
