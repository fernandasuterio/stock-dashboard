import streamlit as st
import pandas as pd
from datetime import date

from data import TICKERS, TICKER_COLORS, get_stock_data, get_summary
from charts import (
    chart_normalized,
    chart_cumulative_return,
    chart_volume,
    chart_candlestick,
)

# ── Configuração da página ───────────────────────────────────────────────────
st.set_page_config(
    page_title="Dashboard de Ações 2025",
    page_icon="📈",
    layout="wide",
)

# ── Título ───────────────────────────────────────────────────────────────────
st.title("📈 Dashboard de Ações — E-commerce Global 2025")
st.markdown(
    "Análise comparativa de **Mercado Libre (MELI)**, **Amazon (AMZN)** e "
    "**Sea Limited / Shopee (SE)** ao longo de 2025."
)

# ── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.header("Filtros")

    # Filtro de período
    MONTHS = {
        "Janeiro": "2025-01-01",
        "Fevereiro": "2025-02-01",
        "Março": "2025-03-01",
        "Abril": "2025-04-01",
        "Maio": "2025-05-01",
        "Junho": "2025-06-01",
        "Julho": "2025-07-01",
        "Agosto": "2025-08-01",
        "Setembro": "2025-09-01",
        "Outubro": "2025-10-01",
        "Novembro": "2025-11-01",
        "Dezembro": "2025-12-01",
    }
    today_str = date.today().isoformat()

    start_month = st.selectbox(
        "Mês de início",
        options=list(MONTHS.keys()),
        index=0,
    )
    start_date = MONTHS[start_month]

    end_date = st.date_input(
        "Data de fim",
        value=date.today(),
        min_value=date(2025, 1, 1),
        max_value=date.today(),
    ).isoformat()

    if end_date < start_date:
        st.error("A data de fim deve ser posterior ao início.")
        st.stop()

    st.divider()

    # Seleção de ações
    st.subheader("Ações exibidas")
    selected_names = []
    for name in TICKERS:
        if st.checkbox(name, value=True):
            selected_names.append(name)

    if not selected_names:
        st.warning("Selecione pelo menos uma ação.")
        st.stop()

    selected_tickers = [TICKERS[n] for n in selected_names]

    st.divider()
    st.caption("Dados fornecidos por Yahoo Finance via yfinance.")

# ── Busca de dados ────────────────────────────────────────────────────────────
with st.spinner("Buscando dados do mercado..."):
    data = get_stock_data(selected_tickers, start=start_date, end=end_date)

if not data:
    st.error("Não foi possível carregar dados. Verifique sua conexão.")
    st.stop()

# Filtra apenas tickers com dados disponíveis
colors = {t: TICKER_COLORS[t] for t in data}

# ── Cards de resumo ───────────────────────────────────────────────────────────
st.subheader("Resumo do período")
cols = st.columns(len(data))
for col, (ticker, df) in zip(cols, data.items()):
    s = get_summary(df)
    delta_fmt = f"{s['variacao_pct']:+.2f}%"
    with col:
        st.metric(
            label=f"**{ticker}** — Preço atual",
            value=f"$ {s['atual']:,.2f}",
            delta=delta_fmt,
        )
        st.caption(
            f"Máx: **${s['maxima']:,.2f}** | Mín: **${s['minima']:,.2f}** | "
            f"Início: **${s['inicio']:,.2f}**"
        )

st.divider()

# ── Gráficos principais ───────────────────────────────────────────────────────
tab1, tab2, tab3 = st.tabs(["📊 Performance Relativa", "📈 Retorno Acumulado", "📉 Volume"])

with tab1:
    st.plotly_chart(chart_normalized(data, colors), use_container_width=True)
    st.caption(
        "Todos os preços normalizados para Base 100 no primeiro pregão do período. "
        "Valores acima de 100 indicam valorização em relação ao início."
    )

with tab2:
    st.plotly_chart(chart_cumulative_return(data, colors), use_container_width=True)

with tab3:
    st.plotly_chart(chart_volume(data, colors), use_container_width=True)

# ── Candlestick individual ────────────────────────────────────────────────────
st.divider()
st.subheader("Detalhes por ação — Candlestick (OHLC)")

ticker_options = list(data.keys())
selected_candle = st.radio(
    "Selecione a ação:",
    options=ticker_options,
    horizontal=True,
)

if selected_candle in data:
    st.plotly_chart(
        chart_candlestick(selected_candle, data[selected_candle], colors[selected_candle]),
        use_container_width=True,
    )

# ── Tabela de dados brutos (opcional) ────────────────────────────────────────
with st.expander("Ver dados brutos"):
    for ticker, df in data.items():
        st.markdown(f"**{ticker}**")
        display_cols = [c for c in ["Open", "High", "Low", "Close", "Volume"] if c in df.columns]
        st.dataframe(
            df[display_cols].sort_index(ascending=False).head(30),
            use_container_width=True,
        )
