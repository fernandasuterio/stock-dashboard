# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Comandos

```bash
# Instalar dependências
pip install -r stock_dashboard/requirements.txt

# Executar o dashboard
cd stock_dashboard
streamlit run app.py
```

## Arquitetura

O projeto é um dashboard Streamlit em `stock_dashboard/` com três módulos:

- **`data.py`** — fonte de dados: define os tickers (`MELI`, `AMZN`, `SE`), suas cores, e as funções `get_stock_data()` (baixa dados via `yfinance`, com cache de 1h via `@st.cache_data`) e `get_summary()` (métricas do período).
- **`charts.py`** — visualizações: funções que retornam `plotly.graph_objects.Figure` — `chart_normalized`, `chart_cumulative_return`, `chart_volume` e `chart_candlestick`. Todas aplicam tema escuro via `_apply_dark_theme()`.
- **`app.py`** — entrypoint Streamlit: sidebar com filtros de período e seleção de ações, cards de resumo, três tabs de gráficos comparativos e um candlestick individual por ticker.

O fluxo de dados é unidirecional: `app.py` chama `data.py` para buscar dados, depois passa os DataFrames para `charts.py` para renderização.

## Integração com GitHub

O projeto está sincronizado com um repositório GitHub via auto-push automático.

### Repositório GitHub
https://github.com/fernandasuterio/stock-dashboard

### Configuração do remote (já configurado)
```bash
# Remote já configurado em: https://github.com/fernandasuterio/stock-dashboard.git
git remote -v  # para verificar
```

### Auto-push automático
O arquivo `auto_push.sh` é executado automaticamente ao final de cada sessão do Claude Code (via hook `Stop` em `.claude/settings.local.json`). Ele:
1. Verifica se há mudanças no projeto
2. Faz `git add -A` e `git commit` com timestamp
3. Faz `git push` para o repositório remoto

### Push manual
```bash
bash auto_push.sh
# ou
git add -A && git commit -m "mensagem" && git push
```
