📊 Financial Performance Analyzer

Applicazione web interattiva sviluppata in Python e Streamlit per l'analisi della redditività, liquidità e solidità finanziaria aziendale tramite inserimento manuale dei dati di bilancio su più esercizi.

🚀 Funzionalità Principali

L'applicazione è strutturata in 5 moduli funzionali:
1. Company Profile (modules/company.py): Inserimento e gestione dei dati anagrafici dell'azienda (Ragione Sociale, Settore, Partita IVA, Valuta, Note).
2. Financial Statements (modules/financial_data.py): Inserimento e modifica manuale dei dati di Stato Patrimoniale e Conto Economico su più anni tramite tabella interattiva, con validazione automatica e dataset demo integrato.
3. Financial Ratios (modules/ratios.py): Calcolo automatico dei 10 principali indici di bilancio suddivisi in 4 aree, accompagnato da tabelle formattate e grafici interattivi Plotly.
4. Performance Analysis (modules/performance.py): Valutazione sintetica dello stato di salute aziendale (Redditività, Liquidità, Solidità) con calcolo delle variazioni percentuali anno su anno (YoY).
5. Financial Report (modules/report.py): Generazione ed esportazione di un report finale multi-foglio in formato Excel (.xlsx) contenente profilo aziendale, bilanci, indici e analisi delle performance.

📐 Indici Finanziari Calcolati

Profitability Ratios

• ROE (Return on Equity) = Utile Netto / Patrimonio Netto
• ROA (Return on Assets) = Utile Netto / Totale Attivo
• ROS (Return on Sales) = EBIT / Ricavi
• Net Profit Margin = Utile Netto / Ricavi

Liquidity Ratios

• Current Ratio = Attività Correnti / Passività Correnti
• Quick Ratio = (Attività Correnti - Rimanenze) / Passività Correnti

Leverage Ratios

• Debt-to-Equity = Debiti Finanziari / Patrimonio Netto
• Debt Ratio = Totale Debiti / Totale Attivo

Operating Performance

• EBITDA Margin = EBITDA / Ricavi
• EBIT Margin = EBIT / Ricavi

🗂️ Struttura del Progetto

financial-performance-analyzer/
│
├── main.py # Entry point dell'applicazione Streamlit
│
├── modules/
│   ├── init.py
│   ├── company.py # Gestione profilo aziendale
│   ├── financial_data.py # Input e caricamento dati di bilancio
│   ├── ratios.py # Calcolo degli indici finanziari
│   ├── performance.py # Analisi trend YoY e valutazione solidità
│   └── report.py # Generazione report Excel (.xlsx)
│
├── utils/
│   ├── init.py
│   ├── calculations.py # Funzioni matematiche sicure (safe_divide, YoY)
│   └── validation.py # Validazione input e controllo colonne
│
├── data/
│   └── companies.json # Dataset di esempio (2023-2025)
│
├── reports/ # Cartella di output per i report esportati
├── requirements.txt # Dipendenze Python
├── .gitignore
└── README.md


🧰 Tecnologie Utilizzate

• Python 3.10+
• Streamlit (Interfaccia Web e gestione stato)
• Pandas (Elaborazione dati finanziari)
• Plotly (Visualizzazione grafica interattiva)
• OpenPyXL (Esportazione report Excel multi-foglio)
