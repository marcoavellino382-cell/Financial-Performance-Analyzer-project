"""Valutazione della salute finanziaria degli indici."""

import math

import pandas as pd

from modules.ratios import RATIO_CATEGORIES
from utils.calculations import calculate_yoy


def evaluate_ratio_health(
    ratio_name: str, value: float | None
) -> tuple[str, str]:
    """Valuta un indice restituendo stato e commento in italiano."""
    if value is None or math.isnan(value):
        return "Attenzione", "Valore dell'indice non disponibile."

    if ratio_name == "ROE":
        if value > 0.10:
            return "Positivo", "Il ROE supera la soglia positiva del 10%."
        if value <= 0:
            return "Attenzione", "Il ROE è nullo o negativo."
        return "Nella Media", "Il ROE è compreso nella fascia media."

    if ratio_name in {
        "ROA",
        "ROS",
        "Net_Profit_Margin",
        "EBITDA_Margin",
        "EBIT_Margin",
    }:
        if value > 0.08:
            return "Positivo", "Il valore supera la soglia positiva dell'8%."
        if value <= 0:
            return "Attenzione", "Il valore è nullo o negativo."
        return "Nella Media", "Il valore è compreso nella fascia media."

    if ratio_name == "Current_Ratio":
        if value >= 1.5:
            return "Positivo", "La liquidità corrente è superiore alla soglia positiva."
        if value < 1.0:
            return "Attenzione", "La liquidità corrente è inferiore a 1."
        return "Nella Media", "La liquidità corrente è nella fascia media."

    if ratio_name == "Quick_Ratio":
        if value >= 1.0:
            return "Positivo", "La liquidità immediata supera la soglia positiva."
        if value < 0.5:
            return "Attenzione", "La liquidità immediata è molto bassa."
        return "Nella Media", "La liquidità immediata è nella fascia media."

    if ratio_name == "Debt_to_Equity":
        if value <= 1.0:
            return "Positivo", "Il rapporto debiti/patrimonio è contenuto."
        if value > 2.0:
            return "Attenzione", "Il rapporto debiti/patrimonio è elevato."
        return "Nella Media", "Il rapporto debiti/patrimonio è nella fascia media."

    if ratio_name == "Debt_Ratio":
        if value <= 0.6:
            return "Positivo", "Il rapporto debiti/attivo è contenuto."
        if value > 0.8:
            return "Attenzione", "Il rapporto debiti/attivo è elevato."
        return "Nella Media", "Il rapporto debiti/attivo è nella fascia media."

    return "Attenzione", "Indice finanziario non riconosciuto."


def analyze_performance(ratios_df: pd.DataFrame) -> pd.DataFrame:
    """Crea il riepilogo degli indici dell'ultimo anno disponibile."""
    columns = [
        "Categoria",
        "Indice",
        "Ultimo_Anno",
        "Variazione_YoY_%",
        "Stato",
        "Valutazione",
    ]

    if ratios_df.empty:
        return pd.DataFrame(columns=columns)

    ordered_df = ratios_df.sort_values(by="Anno")
    last_year = ordered_df.iloc[-1]
    previous_year = ordered_df.iloc[-2] if len(ordered_df) >= 2 else None
    rows: list[dict[str, object]] = []

    for category, ratio_names in RATIO_CATEGORIES.items():
        for ratio_name in ratio_names:
            current_value = last_year[ratio_name]
            current = (
                float(current_value)
                if pd.notna(current_value)
                else None
            )
            previous = None
            if previous_year is not None:
                previous_value = previous_year[ratio_name]
                previous = (
                    float(previous_value)
                    if pd.notna(previous_value)
                    else None
                )

            status, comment = evaluate_ratio_health(ratio_name, current)
            rows.append(
                {
                    "Categoria": category,
                    "Indice": ratio_name,
                    "Ultimo_Anno": last_year["Anno"],
                    "Variazione_YoY_%": calculate_yoy(current, previous),
                    "Stato": status,
                    "Valutazione": comment,
                }
            )

    return pd.DataFrame(rows, columns=columns)