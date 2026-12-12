"""Gestione del profilo aziendale nell'interfaccia Streamlit."""

from dataclasses import dataclass

import streamlit as st

from utils.validation import validate_company_profile


@dataclass
class CompanyProfile:
    """Dati anagrafici dell'azienda."""

    nome: str = ""
    settore: str = ""
    partita_iva: str = ""
    valuta: str = "EUR"
    note: str = ""


def render_company_form() -> None:
    """Mostra il form del profilo aziendale e salva i dati validati."""
    if "company" not in st.session_state:
        st.session_state["company"] = CompanyProfile()

    company: CompanyProfile = st.session_state["company"]

    with st.form("company_profile_form"):
        nome = st.text_input("Nome azienda", value=company.nome)
        settore = st.text_input("Settore", value=company.settore)
        partita_iva = st.text_input("Partita IVA", value=company.partita_iva)
        valuta = st.text_input("Valuta", value=company.valuta)
        note = st.text_area("Note", value=company.note)
        submitted = st.form_submit_button("Salva Profilo Aziendale")

    if submitted:
        is_valid, errors = validate_company_profile(nome, settore)
        if is_valid:
            st.session_state["company"] = CompanyProfile(
                nome=nome,
                settore=settore,
                partita_iva=partita_iva,
                valuta=valuta,
                note=note,
            )
            st.success("Profilo aziendale salvato correttamente.")
        else:
            for error in errors:
                st.error(error)