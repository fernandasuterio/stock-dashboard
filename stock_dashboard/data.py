import yfinance as yf
import pandas as pd
import streamlit as st


TICKERS = {
    "Mercado Libre (MELI)": "MELI",
    "Amazon (AMZN)": "AMZN",
    "Sea Limited / Shopee (SE)": "SE",
}

TICKER_COLORS = {
    "MELI": "#FFE600",
    "AMZN": "#FF9900",
    "SE": "#EE1C25",
}


@st.cache_data(ttl=3600)
def get_stock_data(tickers: list[str], start: str, end: str) -> dict[str, pd.DataFrame]:
    """Baixa dados históricos de múltiplos tickers via yfinance."""
    result = {}
    for ticker in tickers:
        try:
            df = yf.download(ticker, start=start, end=end, auto_adjust=True, progress=False)
            if df.empty:
                continue
            # Flatten MultiIndex se necessário
            if isinstance(df.columns, pd.MultiIndex):
                df.columns = df.columns.get_level_values(0)
            df = df.dropna(subset=["Close"])
            result[ticker] = df
        except Exception as e:
            st.warning(f"Erro ao buscar dados de {ticker}: {e}")
    return result


def get_summary(df: pd.DataFrame) -> dict:
    """Retorna métricas resumidas de um DataFrame de ação."""
    close = df["Close"]
    return {
        "atual": float(close.iloc[-1]),
        "inicio": float(close.iloc[0]),
        "variacao_pct": float((close.iloc[-1] / close.iloc[0] - 1) * 100),
        "maxima": float(close.max()),
        "minima": float(close.min()),
    }
