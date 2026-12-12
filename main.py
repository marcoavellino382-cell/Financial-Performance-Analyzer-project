"""Entry point dell'applicazione Streamlit Financial Performance Analyzer."""

from dataclasses import asdict

import pandas as pd
import plotly.express as px
import streamlit as st
from pandas.io.formats.style import Styler

from modules.company import CompanyProfile, render_company_form
from modules.financial_data import render_financial_input
from modules.performance import analyze_performance
from modules.ratios import RATIO_CATEGORIES, calculate_all_ratios
from modules.report import generate_excel_report
from utils.validation import REQUIRED_COLUMNS, validate_financial_dataframe


st.set_page_config(
    page_title="Financial Performance Analyzer",
    layout="wide",
)


def _has_valid_financial_data(df: pd.DataFrame) -> bool:
    """Verifica che il DataFrame contenga dati validi e non tutti zero."""
    is_valid, _ = validate_financial_dataframe(df)
    if not is_valid:
        return False

    value_columns = [column for column in REQUIRED_COLUMNS if column != "Anno"]
    return not df[value_columns].eq(0).all().all()


def _format_ratios_table(ratios_df: pd.DataFrame) -> Styler:
    """Formatta gli indici come percentuali o valori decimali."""
    percentage_columns = [
        "ROE",
        "ROA",
        "ROS",
        "Net_Profit_Margin",
        "EBITDA_Margin",
        "EBIT_Margin",
    ]
    decimal_columns = [
        "Current_Ratio",
        "Quick_Ratio",
        "Debt_to_Equity",
        "Debt_Ratio",
    ]
    format_dict = {
        column: "{:.2%}" for column in percentage_columns
    }
    format_dict.update(
        {column: "{:.2f}" for column in decimal_columns}
    )
    return ratios_df.style.format(format_dict)


def _status_style(status_series: pd.Series) -> list[str]:
    """Restituisce lo stile condizionale per la colonna Stato."""
    colors = {
        "Positivo": "background-color: #d4edda; color: #155724",
        "Nella Media": "background-color: #fff3cd; color: #856404",
        "Attenzione": "background-color: #f8d7da; color: #721c24",
    }
    return [colors.get(status, "") for status in status_series]


def _render_ratio_charts(ratios_df: pd.DataFrame) -> None:
    """Mostra quattro grafici interattivi, uno per categoria."""
    chart_columns = st.columns(2)

    for index, (category, ratio_names) in enumerate(
        RATIO_CATEGORIES.items()
    ):
        chart_data = ratios_df.melt(
            id_vars=["Anno"],
            value_vars=ratio_names,
            var_name="Indice",
            value_name="Valore",
        )
        figure = px.line(
            chart_data,
            x="Anno",
            y="Valore",
            color="Indice",
            markers=True,
            title=category,
        )
        figure.update_layout(
            xaxis_title="Anno",
            yaxis_title="Valore",
            legend_title="Indice",
        )
        with chart_columns[index % 2]:
            st.plotly_chart(figure, use_container_width=True)


def _render_financial_ratios_tab() -> pd.DataFrame:
    """Mostra indici finanziari, tabella formattata e grafici."""
    financial_df = st.session_state.get("financial_df")
    if not isinstance(financial_df, pd.DataFrame) or not _has_valid_financial_data(
        financial_df
    ):
        st.warning(
            "Inserisci e salva bilanci validi nella tab "
            "'Financial Statements'."
        )
        return pd.DataFrame()

    ratios_df = calculate_all_ratios(financial_df)
    st.session_state["ratios_df"] = ratios_df
    st.subheader("Indici finanziari")
    st.dataframe(_format_ratios_table(ratios_df), use_container_width=True)
    st.subheader("Andamento degli indici")
    _render_ratio_charts(ratios_df)
    return ratios_df


def _render_performance_tab(ratios_df: pd.DataFrame) -> pd.DataFrame:
    """Mostra KPI dell'ultimo anno e tabella di analisi."""
    if ratios_df.empty:
        st.warning("Calcola gli indici finanziari prima dell'analisi.")
        return pd.DataFrame()

    performance_df = analyze_performance(ratios_df)
    st.session_state["performance_df"] = performance_df
    latest = ratios_df.sort_values(by="Anno").iloc[-1]
    latest_year = int(latest["Anno"])

    st.subheader(f"KPI principali - anno {latest_year}")
    metric_columns = st.columns(4)
    metric_specs = [
        ("ROE", "ROE", "{:.2%}"),
        ("ROA", "ROA", "{:.2%}"),
        ("Current_Ratio", "Current Ratio", "{:.2f}"),
        ("Debt_to_Equity", "Debt to Equity", "{:.2f}"),
    ]

    for column, (ratio_name, label, value_format) in zip(
        metric_columns, metric_specs
    ):
        ratio_row = performance_df[
            performance_df["Indice"] == ratio_name
        ].iloc[0]
        yoy = ratio_row["Variazione_YoY_%"]
        delta = (
            f"{float(yoy):+.2f}% YoY"
            if pd.notna(yoy)
            else "YoY non disponibile"
        )
        latest_value = latest[ratio_name]
        display_value = (
            value_format.format(float(latest_value))
            if pd.notna(latest_value)
            else "N/D"
        )
        with column:
            st.metric(
                label,
                display_value,
                delta=delta,
            )

    st.subheader("Riepilogo della performance")
    styled_performance = performance_df.style.apply(
        _status_style,
        subset=["Stato"],
    )
    st.dataframe(styled_performance, use_container_width=True)
    return performance_df


def _render_report_tab(
    financial_df: pd.DataFrame,
    ratios_df: pd.DataFrame,
    performance_df: pd.DataFrame,
) -> None:
    """Mostra il riepilogo e consente il download del report Excel."""
    company: CompanyProfile = st.session_state.get(
        "company", CompanyProfile()
    )

    st.subheader("Riepilogo aziendale")
    profile_df = pd.DataFrame(
        list(asdict(company).items()),
        columns=["Chiave", "Valore"],
    )
    st.dataframe(profile_df, hide_index=True, use_container_width=True)

    if financial_df.empty:
        st.warning("Non sono presenti bilanci da esportare.")
        return

    years = sorted(financial_df["Anno"].unique().tolist())
    st.write(f"Anni analizzati: {', '.join(map(str, years))}")

    if st.button("Genera Report Excel"):
        report_bytes = generate_excel_report(
            company=company,
            financial_df=financial_df,
            ratios_df=ratios_df,
            performance_df=performance_df,
            save_local=True,
        )
        safe_name = company.nome.replace(" ", "_")
        st.download_button(
            "Scarica Report Excel",
            data=report_bytes,
            file_name=f"report_{safe_name}.xlsx",
            mime=(
                "application/vnd.openxmlformats-officedocument."
                "spreadsheetml.sheet"
            ),
        )


def main() -> None:
    """Inizializza la sidebar e organizza l'applicazione in cinque tab."""
    if "company" not in st.session_state:
        st.session_state["company"] = CompanyProfile()

    company: CompanyProfile = st.session_state["company"]
    with st.sidebar:
        st.header("Azienda attiva")
        st.write(company.nome if company.nome else "Nessuna azienda impostata")

    st.title("Financial Performance Analyzer")

    (
        company_tab,
        financial_tab,
        ratios_tab,
        performance_tab,
        report_tab,
    ) = st.tabs(
        [
            "Company Profile",
            "Financial Statements",
            "Financial Ratios",
            "Performance Analysis",
            "Financial Report",
        ]
    )

    with company_tab:
        render_company_form()

    with financial_tab:
        render_financial_input()

    with ratios_tab:
        ratios_df = _render_financial_ratios_tab()

    with performance_tab:
        if not ratios_df.empty:
            performance_df = _render_performance_tab(ratios_df)
        else:
            performance_df = pd.DataFrame()
            st.warning("Calcola gli indici finanziari prima dell'analisi.")

    with report_tab:
        financial_df = st.session_state.get("financial_df", pd.DataFrame())
        _render_report_tab(
            financial_df=financial_df,
            ratios_df=ratios_df,
            performance_df=performance_df,
        )


if __name__ == "__main__":
    main()