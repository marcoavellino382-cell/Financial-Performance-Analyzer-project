"""Gestione dell'inserimento dei dati di bilancio."""

import json

import pandas as pd
import streamlit as st

from modules.company import CompanyProfile
from utils.validation import REQUIRED_COLUMNS, validate_financial_dataframe


def load_demo_data(
    filepath: str = "data/companies.json",
) -> pd.DataFrame:
    """Carica i dati demo dal JSON e aggiorna il profilo aziendale."""
    with open(filepath, encoding="utf-8") as file:
        data = json.load(file)

    st.session_state["company"] = CompanyProfile(**data["company_profile"])

    return pd.DataFrame(data["financial_statements"])


def get_empty_financial_df() -> pd.DataFrame:
    """Restituisce un DataFrame vuoto con tutte le colonne obbligatorie."""
    return pd.DataFrame(
        {
            column: pd.Series(dtype="float64")
            for column in REQUIRED_COLUMNS
        }
    )


def render_financial_input() -> None:
    """Mostra l'editor dei bilanci e gestisce il caricamento e la validazione."""
    if "financial_df" not in st.session_state:
        st.session_state["financial_df"] = get_empty_financial_df()

    if st.button("Carica Dati Demo"):
        st.session_state["financial_df"] = load_demo_data()

    edited_df = st.data_editor(
        st.session_state["financial_df"],
        num_rows="dynamic",
        key="financial_data_editor",
    )

    if st.button("Salva e Valida Bilanci"):
        is_valid, errors = validate_financial_dataframe(edited_df)
        if is_valid:
            st.session_state["financial_df"] = edited_df.sort_values(
                by="Anno"
            )
            st.success("Bilanci salvati e validati correttamente.")
        else:
            for error in errors:
                st.error(error)