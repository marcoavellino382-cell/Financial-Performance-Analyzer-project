"""Funzioni di validazione dei dati dell'applicazione."""

import pandas as pd


REQUIRED_COLUMNS: list[str] = [
    "Anno",
    "Ricavi",
    "EBITDA",
    "EBIT",
    "Utile_Netto",
    "Attivita_Correnti",
    "Rimanenze",
    "Totale_Attivo",
    "Passivita_Correnti",
    "Debiti_Finanziari",
    "Totale_Debiti",
    "Patrimonio_Netto",
]


def validate_company_profile(nome: str, settore: str) -> tuple[bool, list[str]]:
    """Valida il profilo aziendale verificando il nome dell'azienda.

    Il nome è valido quando contiene almeno un carattere diverso dagli spazi.
    Il settore viene accettato senza ulteriori controlli.
    """
    if not isinstance(nome, str) or not nome.strip():
        return False, ["Il nome dell'azienda non può essere vuoto."]

    return True, []


def validate_financial_dataframe(
    df: pd.DataFrame,
) -> tuple[bool, list[str]]:
    """Valida la struttura e i contenuti di un DataFrame di bilancio.

    Controlla che il DataFrame contenga dati, includa tutte le colonne
    obbligatorie, non presenti anni duplicati e abbia valori numerici nelle
    colonne obbligatorie.
    """
    errors: list[str] = []

    if df.empty:
        errors.append("Il DataFrame di bilancio non può essere vuoto.")

    missing_columns = [
        column for column in REQUIRED_COLUMNS if column not in df.columns
    ]
    if missing_columns:
        errors.append(
            "Colonne obbligatorie mancanti: " + ", ".join(missing_columns) + "."
        )

    if "Anno" in df.columns and df["Anno"].duplicated().any():
        errors.append("Sono presenti anni duplicati.")

    non_numeric_columns = [
        column
        for column in REQUIRED_COLUMNS
        if column in df.columns
        and not pd.api.types.is_numeric_dtype(df[column])
    ]
    if non_numeric_columns:
        errors.append(
            "Le colonne devono contenere solo valori numerici: "
            + ", ".join(non_numeric_columns)
            + "."
        )

    return not errors, errors