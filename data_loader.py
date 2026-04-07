import pandas as pd
import yfinance as yf


def descargar_etfs(etf_dict: dict, periodo: str, intervalo: str) -> pd.DataFrame:
    data = yf.download(
        list(etf_dict.values()),
        period=periodo,
        interval=intervalo,
        group_by="ticker",
        progress=False,
        auto_adjust=True,
    )
    return data


def calcular_flujos(data: pd.DataFrame, etf_dict: dict) -> pd.DataFrame:
    """
    Flujo de dinero = ΔPrecio × Volumen por período.
    Positivo → entrada de capital | Negativo → salida.
    """
    flujos = {}
    errores = []

    for sector, ticker in etf_dict.items():
        try:
            df = data[ticker][["Close", "Volume"]].dropna().copy()
            df["delta"] = df["Close"].diff()
            df["Flow"]  = df["delta"] * df["Volume"]
            df["Day"]   = df.index.to_period("D").start_time
            flujos[sector] = df.groupby("Day")["Flow"].sum()
        except KeyError:
            errores.append(f"{ticker} ({sector})")

    return pd.DataFrame(flujos).fillna(0), errores
