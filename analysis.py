import pandas as pd


def normalizar_zscore(flujos_df: pd.DataFrame) -> pd.DataFrame:
    """Z-score por sector para comparar flujos de distintas escalas."""
    return (flujos_df - flujos_df.mean()) / flujos_df.std()


def calcular_rotacion(
    flujos_norm: pd.DataFrame,
    growth_sectors: list[str],
    value_sectors: list[str],
) -> tuple[pd.Series, pd.Series, pd.Series]:
    """
    Rotación neta = flujo_growth_promedio − flujo_value_promedio.
    Positivo → capital fluyendo a Growth | Negativo → a Value/Defensivo.
    """
    growth_valid = [s for s in growth_sectors if s in flujos_norm.columns]
    value_valid  = [s for s in value_sectors  if s in flujos_norm.columns]

    flow_growth = flujos_norm[growth_valid].mean(axis=1)
    flow_value  = flujos_norm[value_valid].mean(axis=1)
    rotacion    = flow_growth - flow_value

    return flow_growth, flow_value, rotacion
