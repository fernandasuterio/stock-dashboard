import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots


def _apply_dark_theme(fig: go.Figure) -> go.Figure:
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#0e1117",
        plot_bgcolor="#0e1117",
        font=dict(color="#fafafa"),
        legend=dict(bgcolor="rgba(0,0,0,0.3)", bordercolor="#333"),
        margin=dict(l=10, r=10, t=50, b=10),
    )
    return fig


def chart_normalized(data: dict[str, pd.DataFrame], colors: dict[str, str]) -> go.Figure:
    """Gráfico de linhas com preço normalizado (base 100) para comparar performance relativa."""
    fig = go.Figure()
    for ticker, df in data.items():
        close = df["Close"]
        normalized = close / close.iloc[0] * 100
        fig.add_trace(go.Scatter(
            x=df.index,
            y=normalized,
            name=ticker,
            line=dict(color=colors.get(ticker), width=2),
            hovertemplate=f"<b>{ticker}</b><br>Data: %{{x|%d/%m/%Y}}<br>Base 100: %{{y:.2f}}<extra></extra>",
        ))
    fig.add_hline(y=100, line_dash="dash", line_color="gray", opacity=0.5)
    fig.update_layout(
        title="Performance Relativa (Base 100 = início do período)",
        xaxis_title="Data",
        yaxis_title="Índice (Base 100)",
        hovermode="x unified",
    )
    return _apply_dark_theme(fig)


def chart_cumulative_return(data: dict[str, pd.DataFrame], colors: dict[str, str]) -> go.Figure:
    """Gráfico de retorno % acumulado ao longo do tempo."""
    fig = go.Figure()
    for ticker, df in data.items():
        close = df["Close"]
        ret = (close / close.iloc[0] - 1) * 100
        fig.add_trace(go.Scatter(
            x=df.index,
            y=ret,
            name=ticker,
            line=dict(color=colors.get(ticker), width=2),
            fill="tozeroy",
            fillcolor=colors.get(ticker, "#888") + "22",
            hovertemplate=f"<b>{ticker}</b><br>Data: %{{x|%d/%m/%Y}}<br>Retorno: %{{y:.2f}}%<extra></extra>",
        ))
    fig.add_hline(y=0, line_dash="dash", line_color="gray", opacity=0.5)
    fig.update_layout(
        title="Retorno Acumulado (%)",
        xaxis_title="Data",
        yaxis_title="Retorno (%)",
        hovermode="x unified",
    )
    return _apply_dark_theme(fig)


def chart_volume(data: dict[str, pd.DataFrame], colors: dict[str, str]) -> go.Figure:
    """Gráfico de barras de volume de negociação por ação."""
    fig = go.Figure()
    for ticker, df in data.items():
        if "Volume" not in df.columns:
            continue
        fig.add_trace(go.Bar(
            x=df.index,
            y=df["Volume"],
            name=ticker,
            marker_color=colors.get(ticker),
            opacity=0.75,
            hovertemplate=f"<b>{ticker}</b><br>Data: %{{x|%d/%m/%Y}}<br>Volume: %{{y:,.0f}}<extra></extra>",
        ))
    fig.update_layout(
        title="Volume de Negociação",
        xaxis_title="Data",
        yaxis_title="Volume",
        barmode="group",
        hovermode="x unified",
    )
    return _apply_dark_theme(fig)


def chart_candlestick(ticker: str, df: pd.DataFrame, color: str) -> go.Figure:
    """Gráfico candlestick OHLC individual com volume como subplot."""
    fig = make_subplots(
        rows=2, cols=1,
        shared_xaxes=True,
        vertical_spacing=0.03,
        row_heights=[0.75, 0.25],
    )

    fig.add_trace(
        go.Candlestick(
            x=df.index,
            open=df["Open"],
            high=df["High"],
            low=df["Low"],
            close=df["Close"],
            name=ticker,
            increasing_line_color="#26a69a",
            decreasing_line_color="#ef5350",
        ),
        row=1, col=1,
    )

    if "Volume" in df.columns:
        colors_vol = ["#26a69a" if c >= o else "#ef5350"
                      for c, o in zip(df["Close"], df["Open"])]
        fig.add_trace(
            go.Bar(x=df.index, y=df["Volume"], name="Volume",
                   marker_color=colors_vol, opacity=0.6),
            row=2, col=1,
        )

    fig.update_layout(
        title=f"Candlestick — {ticker}",
        xaxis_rangeslider_visible=False,
        hovermode="x unified",
    )
    fig.update_yaxes(title_text="Preço (USD)", row=1, col=1)
    fig.update_yaxes(title_text="Volume", row=2, col=1)
    return _apply_dark_theme(fig)
