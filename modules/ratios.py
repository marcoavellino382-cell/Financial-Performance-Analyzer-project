"""Calcolo degli indici finanziari."""

import pandas as pd

from utils.calculations import safe_divide


RATIO_CATEGORIES: dict[str, list[str]] = {
    "Profitability Ratios": [
        "ROE",
        "ROA",
        "ROS",
        "Net_Profit_Margin",
    ],
    "Liquidity Ratios": [
        "Current_Ratio",
        "Quick_Ratio",
    ],
    "Leverage Ratios": [
        "Debt_to_Equity",
        "Debt_Ratio",
    ],
    "Operating Performance": [
        "EBITDA_Margin",
        "EBIT_Margin",
    ],
}


def calculate_all_ratios(df: pd.DataFrame) -> pd.DataFrame:
    """Calcola i dieci indici finanziari per ogni anno del DataFrame."""
    rows: list[dict[str, float | int | None]] = []

    for _, row in df.iterrows():
        rows.append(
            {
                "Anno": row["Anno"],
                "ROE": safe_divide(
                    row["Utile_Netto"], row["Patrimonio_Netto"]
                ),
                "ROA": safe_divide(
                    row["Utile_Netto"], row["Totale_Attivo"]
                ),
                "ROS": safe_divide(row["EBIT"], row["Ricavi"]),
                "Net_Profit_Margin": safe_divide(
                    row["Utile_Netto"], row["Ricavi"]
                ),
                "Current_Ratio": safe_divide(
                    row["Attivita_Correnti"], row["Passivita_Correnti"]
                ),
                "Quick_Ratio": safe_divide(
                    row["Attivita_Correnti"] - row["Rimanenze"],
                    row["Passivita_Correnti"],
                ),
                "Debt_to_Equity": safe_divide(
                    row["Debiti_Finanziari"], row["Patrimonio_Netto"]
                ),
                "Debt_Ratio": safe_divide(
                    row["Totale_Debiti"], row["Totale_Attivo"]
                ),
                "EBITDA_Margin": safe_divide(
                    row["EBITDA"], row["Ricavi"]
                ),
                "EBIT_Margin": safe_divide(
                    row["EBIT"], row["Ricavi"]
                ),
            }
        )

    return pd.DataFrame(rows)