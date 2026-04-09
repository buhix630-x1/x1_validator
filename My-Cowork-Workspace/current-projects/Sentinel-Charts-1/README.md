# Sentinel Charts 1

A personal trading analysis tool powered by **Claude AI** and the **Trading Sentinel PRO** system prompt.

Upload TradingView chart screenshots, enter your trade setup details, and receive a structured analysis including trend direction, entry zone, Stop-Loss, Take-Profit, and position size — tailored for Bybit USDT Perpetual contracts.

---

## What It Does

- Analyzes 1–2 TradingView chart screenshots using ICT / Smart Money concepts
- Identifies trend, key S/R zones, and entry formations (FVG, Liquidity Sweep, Order Block)
- Calculates Stop-Loss, Take-Profit, and position size based on your capital and leverage
- Assesses macro context (funding rate, Fear & Greed, BTC dominance)
- Issues a final verdict: ✅ SETUP ACTIVE / 🟡 WAIT / 🔴 SKIP
- Keeps a local trade journal with weekly Claude-powered performance reviews

## Supported Instruments

- Crypto (Bybit USDT Perpetual): BTC, ETH, XRP, LTC, SOL, and other altcoins
- Commodities: XAUUSD (gold), USOIL (oil)

---

## Project Status

> **Phase:** MVP complete — ready for local setup and first test

---

## Setup Instructions (Windows)

### Step 1 — Clone the repository

Open PowerShell and run:

```powershell
git clone https://github.com/buhix630-x1/x1_validator.git
cd x1_validator\My-Cowork-Workspace\current-projects\Sentinel-Charts-1
```

### Step 2 — Install dependencies

```powershell
pip install -r requirements.txt
```

### Step 3 — Set up your API key

1. Copy `.env.example` and rename the copy to `.env`
2. Open `.env` and replace `your_api_key_here` with your Anthropic API key
3. Save the file

> Your API key is available at: https://console.anthropic.com/
> The `.env` file is excluded from GitHub by `.gitignore` — it will never be uploaded.

### Step 4 — Run the app

```powershell
streamlit run app.py
```

Your browser will open automatically at `http://localhost:8501`

---

## File Structure

```
Sentinel-Charts-1/
├── app.py                ← main Streamlit application
├── requirements.txt      ← Python dependencies
├── .env.example          ← API key template (safe to commit)
├── .gitignore            ← excludes .env and cache files
├── modules/
│   ├── __init__.py       ← Python package marker
│   ├── prompts.py        ← Trading Sentinel PRO system prompt
│   ├── claude_client.py  ← Claude API integration
│   └── journal.py        ← journal read/write logic
└── data/
    └── journal.json      ← trade history (grows with each logged trade)
```

---

## Saving Your Journal to GitHub

Your journal entries are saved locally in `data/journal.json`.
To back them up to GitHub, run these commands in PowerShell from the project root:

```powershell
git add data/journal.json
git commit -m "Update trade journal"
git push
```

---

## Disclaimer

This tool is for personal educational use only. It does not constitute financial advice.
Trading with leverage on perpetual contracts carries the risk of losing your entire capital.
Always manage your risk.
