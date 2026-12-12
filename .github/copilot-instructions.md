# Project: Financial Performance Analyzer

## Overview
Applicazione web sviluppata in Python con Streamlit per l'analisi delle performance finanziarie aziendali tramite inserimento manuale dei bilanci.

## Struttura del Progetto
- `main.py`: Entry point Streamlit, gestione della navigazione e di `st.session_state`.
- `modules/company.py`: Modulo **Company Profile** (inserimento e gestione dati anagrafici dell'azienda).
- `modules/financial_data.py`: Modulo **Financial Statements** (inserimento manuale dei dati di bilancio su più anni).
- `modules/ratios.py`: Modulo **Financial Ratios** (calcolo dei 10 indici finanziari).
- `modules/performance.py`: Modulo **Performance Analysis** (analisi della redditività, liquidità, solidità e trend YoY).
- `modules/report.py`: Modulo **Financial Report** (generazione ed esportazione del report finale).
- `utils/calculations.py`: Funzioni matematiche pure e sicure (es. divisione sicura, variazioni percentuali).
- `utils/validation.py`: Controllo e validazione dei dati inseriti dall'utente.
- `data/companies.json`: Dati aziendali e di bilancio di esempio.

## Schema Dati Bilancio (Colonne Standard)
Ogni riga/anno del bilancio deve usare esattamente queste chiavi:
- `Anno` (int)
- `Ricavi` (float)
- `EBITDA` (float)
- `EBIT` (float)
- `Utile_Netto` (float)
- `Attivita_Correnti` (float)
- `Rimanenze` (float)
- `Totale_Attivo` (float)
- `Passivita_Correnti` (float)
- `Debiti_Finanziari` (float)
- `Totale_Debiti` (float)
- `Patrimonio_Netto` (float)

## Formule degli Indici Finanziari (`modules/ratios.py`)
Usa esclusivamente queste formule:
- **Profitability Ratios:**
  - `ROE` = `Utile_Netto` / `Patrimonio_Netto`
  - `ROA` = `Utile_Netto` / `Totale_Attivo`
  - `ROS` = `EBIT` / `Ricavi`
  - `Net_Profit_Margin` = `Utile_Netto` / `Ricavi`
- **Liquidity Ratios:**
  - `Current_Ratio` = `Attivita_Correnti` / `Passivita_Correnti`
  - `Quick_Ratio` = (`Attivita_Correnti` - `Rimanenze`) / `Passivita_Correnti`
- **Leverage Ratios:**
  - `Debt_to_Equity` = `Debiti_Finanziari` / `Patrimonio_Netto`
  - `Debt_Ratio` = `Totale_Debiti` / `Totale_Attivo`
- **Operating Performance:**
  - `EBITDA_Margin` = `EBITDA` / `Ricavi`
  - `EBIT_Margin` = `EBIT` / `Ricavi`

## Convenzioni di Sviluppo
- Python 3.10+ con **type hints** su tutte le funzioni.
- Gestisci sempre il rischio di `ZeroDivisionError` o `NaN` usando le funzioni di `utils/calculations.py` (restituendo `None` se non calcolabile).
- Mantieni separata la logica di calcolo (`modules/` e `utils/`) dai componenti grafici Streamlit (`main.py` e funzioni `render_*`).
- Testi dell'interfaccia, messaggi di errore e commenti principali in **italiano**.
