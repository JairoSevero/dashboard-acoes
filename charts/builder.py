import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import pandas as pd
import json

CORES = {
    "Petrobras": "#009c3b",
    "Itaú": "#003087",
    "Vale": "#0078d7",
}


def _fig_to_json(fig):
    return json.loads(fig.to_json())


def grafico_cotacao(data: pd.DataFrame) -> dict:
    fig = go.Figure()
    for col in data.columns:
        fig.add_trace(go.Scatter(
            x=data.index,
            y=data[col],
            name=col,
            line=dict(color=CORES.get(col), width=2),
            hovertemplate="%{x|%d/%m/%Y}<br>R$ %{y:.2f}<extra>" + col + "</extra>",
        ))
    fig.update_layout(
        title="Cotação Diária (R$)",
        xaxis_title="Data",
        yaxis_title="Preço (R$)",
        hovermode="x unified",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        plot_bgcolor="#f8f9fa",
        paper_bgcolor="#ffffff",
        font=dict(family="Segoe UI, sans-serif"),
        margin=dict(t=60, b=40),
    )
    return _fig_to_json(fig)


def grafico_performance(data_norm: pd.DataFrame) -> dict:
    fig = go.Figure()
    for col in data_norm.columns:
        fig.add_trace(go.Scatter(
            x=data_norm.index,
            y=data_norm[col],
            name=col,
            line=dict(color=CORES.get(col), width=2),
            hovertemplate="%{x|%d/%m/%Y}<br>%{y:.2f}<extra>" + col + "</extra>",
        ))
    fig.add_hline(y=100, line_dash="dot", line_color="gray", annotation_text="Base 100 (jan/2025)")
    fig.update_layout(
        title="Performance Acumulada (Base 100 = jan/2025)",
        xaxis_title="Data",
        yaxis_title="Índice",
        hovermode="x unified",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        plot_bgcolor="#f8f9fa",
        paper_bgcolor="#ffffff",
        font=dict(family="Segoe UI, sans-serif"),
        margin=dict(t=60, b=40),
    )
    return _fig_to_json(fig)


def grafico_retorno_mensal(metricas: dict) -> dict:
    meses = set()
    for dados in metricas.values():
        meses.update(dados["retorno_mensal"].keys())
    meses = sorted(meses)

    fig = go.Figure()
    for nome, dados in metricas.items():
        valores = [dados["retorno_mensal"].get(m, None) for m in meses]
        fig.add_trace(go.Bar(
            name=nome,
            x=meses,
            y=valores,
            marker_color=CORES.get(nome),
            hovertemplate="%{x}<br>%{y:.2f}%<extra>" + nome + "</extra>",
        ))
    fig.update_layout(
        title="Retorno Mensal (%)",
        xaxis_title="Mês",
        yaxis_title="Retorno (%)",
        barmode="group",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        plot_bgcolor="#f8f9fa",
        paper_bgcolor="#ffffff",
        font=dict(family="Segoe UI, sans-serif"),
        margin=dict(t=60, b=40),
    )
    return _fig_to_json(fig)


def grafico_volatilidade(metricas: dict) -> dict:
    nomes = list(metricas.keys())
    volatilidades = [metricas[n]["volatilidade"] for n in nomes]
    cores = [CORES.get(n, "#888") for n in nomes]

    fig = go.Figure(go.Bar(
        x=nomes,
        y=volatilidades,
        marker_color=cores,
        text=[f"{v:.1f}%" for v in volatilidades],
        textposition="outside",
        hovertemplate="%{x}<br>Volatilidade: %{y:.2f}%<extra></extra>",
    ))
    fig.update_layout(
        title="Volatilidade Anualizada (%)",
        xaxis_title="Ação",
        yaxis_title="Volatilidade (%)",
        plot_bgcolor="#f8f9fa",
        paper_bgcolor="#ffffff",
        font=dict(family="Segoe UI, sans-serif"),
        margin=dict(t=60, b=40),
    )
    return _fig_to_json(fig)
