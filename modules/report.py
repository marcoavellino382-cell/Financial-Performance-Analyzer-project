"""Generazione del report Excel dell'analisi finanziaria."""

from dataclasses import asdict
from datetime import datetime
from io import BytesIO
from pathlib import Path
import re

import pandas as pd
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

from modules.company import CompanyProfile


def _format_worksheet(worksheet: object) -> None:
    """Applica intestazioni, filtri e larghezze alle colonne."""
    header_fill = PatternFill(
        fill_type="solid",
        fgColor="1F4E78",
    )
    header_font = Font(bold=True, color="FFFFFF")

    for cell in worksheet[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center")

    worksheet.freeze_panes = "A2"
    worksheet.auto_filter.ref = worksheet.dimensions

    for column_index, column in enumerate(worksheet.columns, start=1):
        values = [str(cell.value) if cell.value is not None else "" for cell in column]
        width = min(max(len(value) for value in values) + 2, 50)
        worksheet.column_dimensions[get_column_letter(column_index)].width = width


def generate_excel_report(
    company: CompanyProfile,
    financial_df: pd.DataFrame,
    ratios_df: pd.DataFrame,
    performance_df: pd.DataFrame,
    save_local: bool = True,
) -> bytes:
    """Genera il report Excel e restituisce i byte del file."""
    profile_df = pd.DataFrame(
        list(asdict(company).items()),
        columns=["Chiave", "Valore"],
    )
    sheets = [
        ("Profilo_Aziendale", profile_df),
        ("Bilanci", financial_df),
        ("Indici_Finanziari", ratios_df),
        ("Analisi_Performance", performance_df),
    ]

    buffer = BytesIO()
    with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
        for sheet_name, dataframe in sheets:
            dataframe.to_excel(writer, sheet_name=sheet_name, index=False)
            _format_worksheet(writer.sheets[sheet_name])

    excel_bytes = buffer.getvalue()

    if save_local:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        safe_company_name = re.sub(r'[<>:"/\\|?*]', "_", company.nome)
        reports_dir = Path("reports")
        reports_dir.mkdir(parents=True, exist_ok=True)
        report_path = reports_dir / (
            f"report_{safe_company_name}_{timestamp}.xlsx"
        )
        report_path.write_bytes(excel_bytes)

    return excel_bytes