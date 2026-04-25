import pandas as pd


def calcular_metricas(data: pd.DataFrame) -> dict:
    metricas = {}

    for col in data.columns:
        serie = data[col].dropna()
        if serie.empty:
            continue

        preco_inicial = serie.iloc[0]
        preco_atual = serie.iloc[-1]
        retorno_total = ((preco_atual - preco_inicial) / preco_inicial) * 100

        retornos_diarios = serie.pct_change().dropna()
        volatilidade = retornos_diarios.std() * (252 ** 0.5) * 100  # anualizada

        retorno_diario = retornos_diarios.iloc[-1] * 100 if not retornos_diarios.empty else 0

        retorno_mensal = (
            serie.resample("ME")
            .last()
            .pct_change()
            .dropna()
            * 100
        )

        metricas[col] = {
            "preco_atual": round(float(preco_atual), 2),
            "preco_inicial": round(float(preco_inicial), 2),
            "retorno_total": round(float(retorno_total), 2),
            "retorno_diario": round(float(retorno_diario), 2),
            "volatilidade": round(float(volatilidade), 2),
            "maxima": round(float(serie.max()), 2),
            "minima": round(float(serie.min()), 2),
            "retorno_mensal": {
                str(k.strftime("%Y-%m")): round(float(v), 2)
                for k, v in retorno_mensal.items()
            },
        }

    return metricas


def normalizar_base100(data: pd.DataFrame) -> pd.DataFrame:
    primeiro = data.iloc[0]
    return (data / primeiro * 100).round(2)
