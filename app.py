from flask import Flask, render_template, jsonify
from data.fetcher import fetch_data
from analysis.metrics import calcular_metricas, normalizar_base100
from charts.builder import (
    grafico_cotacao,
    grafico_performance,
    grafico_retorno_mensal,
    grafico_volatilidade,
)

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/dados")
def dados():
    data = fetch_data()
    metricas = calcular_metricas(data)
    data_norm = normalizar_base100(data)

    return jsonify({
        "metricas": metricas,
        "graficos": {
            "cotacao": grafico_cotacao(data),
            "performance": grafico_performance(data_norm),
            "retorno_mensal": grafico_retorno_mensal(metricas),
            "volatilidade": grafico_volatilidade(metricas),
        },
    })


@app.route("/api/atualizar")
def atualizar():
    data = fetch_data(force_refresh=True)
    metricas = calcular_metricas(data)
    data_norm = normalizar_base100(data)

    return jsonify({
        "metricas": metricas,
        "graficos": {
            "cotacao": grafico_cotacao(data),
            "performance": grafico_performance(data_norm),
            "retorno_mensal": grafico_retorno_mensal(metricas),
            "volatilidade": grafico_volatilidade(metricas),
        },
    })


if __name__ == "__main__":
    app.run(debug=True)
