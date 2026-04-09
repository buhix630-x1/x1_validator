import os
import streamlit as st
from dotenv import load_dotenv
from modules.claude_client import analyze_charts, weekly_review
from modules.journal import load_journal, save_journal_entry

# Load the API key from the .env file
load_dotenv()

# ── Page configuration ─────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Sentinel Charts 1",
    page_icon="📊",
    layout="wide",
)

# ── API key check ──────────────────────────────────────────────────────────────
if not os.environ.get("ANTHROPIC_API_KEY"):
    st.error(
        "⚠️ Anthropic API key not found. "
        "Please create a .env file with your ANTHROPIC_API_KEY. "
        "See .env.example for the format."
    )
    st.stop()

# ── App header ─────────────────────────────────────────────────────────────────
st.title("📊 Sentinel Charts 1")
st.caption("Powered by Trading Sentinel PRO · Claude AI")

# ── Tabs ───────────────────────────────────────────────────────────────────────
tab_analysis, tab_journal = st.tabs(["📈 Chart Analysis", "📓 Trade Journal"])


# ══════════════════════════════════════════════════════════════════════════════
# TAB 1 — CHART ANALYSIS
# ══════════════════════════════════════════════════════════════════════════════
with tab_analysis:
    col_inputs, col_results = st.columns([1, 1], gap="large")

    # ── Left column: all inputs ────────────────────────────────────────────────
    with col_inputs:
        st.subheader("1. Upload Chart Screenshots")
        st.caption("Take screenshots from TradingView and upload them here.")
        chart1 = st.file_uploader(
            "Main chart — higher timeframe (e.g. H4 or D1) *required*",
            type=["png", "jpg", "jpeg"],
            key="chart1",
        )
        chart2 = st.file_uploader(
            "Confirmation chart — lower timeframe (e.g. H1 or M30) · optional",
            type=["png", "jpg", "jpeg"],
            key="chart2",
        )

        st.divider()
        st.subheader("2. Trade Setup Info")
        instrument = st.text_input(
            "Instrument name",
            placeholder="e.g. BTCUSDT, ETHUSDT, XAUUSD",
        )
        capital = st.number_input(
            "Account capital (USDT / USD)",
            min_value=1.0,
            value=1000.0,
            step=50.0,
        )
        leverage = st.number_input(
            "Leverage (e.g. enter 5 for 1:5)",
            min_value=1,
            max_value=100,
            value=5,
        )

        st.divider()
        st.subheader("3. Macro Data")
        st.caption(
            "Optional but improves analysis. "
            "Check Bybit / CoinGlass / alternative.me before analyzing."
        )
        funding_rate = st.text_input(
            "Funding Rate",
            placeholder="e.g. 0.01% — check on Bybit or CoinGlass",
        )
        fear_greed = st.text_input(
            "Fear & Greed Index (0–100)",
            placeholder="e.g. 62 — check on alternative.me",
        )
        btc_dominance = st.text_input(
            "BTC Dominance %",
            placeholder="e.g. 54.3 — check on CoinMarketCap",
        )

        st.divider()
        analyze_btn = st.button("🔍 Analyze", type="primary", use_container_width=True)

    # ── Right column: results ──────────────────────────────────────────────────
    with col_results:
        st.subheader("Analysis Result")

        if analyze_btn:
            if not chart1:
                st.error("Please upload at least the main chart screenshot.")
            elif not instrument:
                st.error("Please enter the instrument name (e.g. BTCUSDT).")
            else:
                with st.spinner("Trading Sentinel PRO is analyzing your charts..."):
                    result = analyze_charts(
                        chart1=chart1,
                        chart2=chart2,
                        instrument=instrument,
                        capital=capital,
                        leverage=leverage,
                        funding_rate=funding_rate,
                        fear_greed=fear_greed,
                        btc_dominance=btc_dominance,
                    )
                st.markdown(result)
        else:
            st.info("Upload your chart(s), fill in the details, and click **Analyze**.")


# ══════════════════════════════════════════════════════════════════════════════
# TAB 2 — TRADE JOURNAL
# ══════════════════════════════════════════════════════════════════════════════
with tab_journal:

    journal = load_journal()

    # ── Past trades section ────────────────────────────────────────────────────
    st.subheader("Past Trades")

    if journal:
        # Show the most recent trade first
        for entry in reversed(journal):
            label = (
                f"{entry.get('date', '—')}  ·  "
                f"{entry.get('instrument', '—')}  ·  "
                f"{entry.get('direction', '—')}  ·  "
                f"{'+' if float(entry.get('result_usdt', 0)) >= 0 else ''}"
                f"{entry.get('result_usdt', '—')} USDT"
            )
            with st.expander(label):
                st.json(entry)

        st.divider()
        if st.button("📊 Weekly Review (Claude Analysis)", use_container_width=True):
            recent_entries = journal[-7:]  # analyze last 7 trades
            with st.spinner("Generating your weekly review..."):
                review = weekly_review(recent_entries)
            st.markdown(review)
    else:
        st.info("No trades logged yet. Use the form below to log your first result.")

    st.divider()

    # ── Log new trade form ─────────────────────────────────────────────────────
    st.subheader("Log a Trade Result")
    st.caption('Fill this in after closing a trade. Triggered in the original system by typing "TRADE RESULT:"')

    with st.form("journal_form", clear_on_submit=True):
        col_a, col_b = st.columns(2)

        with col_a:
            j_date = st.text_input("Date and time", placeholder="e.g. 2026-04-09 14:30")
            j_instrument = st.text_input("Instrument", placeholder="e.g. BTCUSDT")
            j_direction = st.selectbox("Direction", ["LONG", "SHORT"])
            j_tf = st.text_input("Analysis timeframes", placeholder="e.g. H4 + H1")
            j_entry_price = st.text_input("Entry price", placeholder="e.g. 83500")
            j_exit_price = st.text_input("Exit price", placeholder="e.g. 85200")
            j_sl = st.text_input("Stop-Loss was", placeholder="e.g. 82900")

        with col_b:
            j_tp_reached = st.selectbox("TP reached", ["TP1", "TP2", "SL hit", "Manual close"])
            j_result_usdt = st.text_input("Result (USDT)", placeholder="e.g. +18.50 or -10.00")
            j_result_pct = st.text_input("Result (% of capital)", placeholder="e.g. +1.85 or -1.00")
            j_rr = st.text_input("Realized RR", placeholder="e.g. 1:2.3")
            j_leverage = st.text_input("Leverage used", placeholder="e.g. 1:5")
            j_funding = st.text_input("Funding rate paid", placeholder="e.g. 0.01% or not applicable")
            j_formation = st.text_input("Main formation", placeholder="e.g. Liquidity Sweep + FVG")

        j_notes = st.text_area(
            "Reflections / Notes",
            placeholder="What worked? What would you do differently? Did you follow the plan?",
            height=100,
        )

        submitted = st.form_submit_button("💾 Save Entry", use_container_width=True)

        if submitted:
            if not j_date or not j_instrument:
                st.error("Please fill in at least the date and instrument.")
            else:
                entry = {
                    "date": j_date,
                    "instrument": j_instrument,
                    "direction": j_direction,
                    "timeframes": j_tf,
                    "entry_price": j_entry_price,
                    "exit_price": j_exit_price,
                    "sl": j_sl,
                    "tp_reached": j_tp_reached,
                    "result_usdt": j_result_usdt,
                    "result_pct": j_result_pct,
                    "rr": j_rr,
                    "leverage": j_leverage,
                    "funding_rate": j_funding,
                    "formation": j_formation,
                    "notes": j_notes,
                }
                save_journal_entry(entry)
                st.success("✅ Trade logged successfully!")
                st.rerun()
