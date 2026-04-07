import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def fig_heatmap(flujos_norm: pd.DataFrame) -> plt.Figure:
    """Heatmap de flujos normalizados. Verde = entrada | Rojo = salida."""
    fecha_inicio = flujos_norm.index.min().strftime("%d %b %Y")
    fecha_fin    = flujos_norm.index.max().strftime("%d %b %Y")

    fig, ax = plt.subplots(figsize=(14, 8))

    sns.heatmap(
        flujos_norm.T,
        cmap="RdYlGn",
        center=0,
        ax=ax,
        cbar_kws={"label": "Salida  <──  Flujo Normalizado  ──>  Entrada", "pad": 0.02},
        linewidths=0.4,
        linecolor="white",
        vmax=2,
        vmin=-2,
    )

    fechas = flujos_norm.index.to_pydatetime()
    ax.set_xticks(np.arange(len(fechas)) + 0.5)
    ax.set_xticklabels([f.strftime("%d %b") for f in fechas], rotation=45, ha="right", fontsize=9)
    ax.tick_params(axis="x", pad=10)
    ax.tick_params(axis="y", pad=8)

    ax.set_title(
        f"Rotación de Flujos entre ETFs  ({fecha_inicio} – {fecha_fin})",
        fontsize=14, fontweight="bold", pad=16,
    )
    ax.set_xlabel("Fecha", labelpad=10)
    ax.set_ylabel("Sector / Categoría", labelpad=12)

    fig.tight_layout()
    return fig


def fig_rotacion(rotacion: pd.Series) -> plt.Figure:
    """Línea de rotación Growth vs Value con áreas rellenas."""
    fig, ax = plt.subplots(figsize=(12, 4))

    ax.plot(rotacion.index, rotacion,
            label="Rotación (Growth − Value)", color="steelblue", linewidth=2)
    ax.axhline(0, color="gray", linestyle="--", linewidth=1)
    ax.fill_between(rotacion.index, rotacion, 0,
                    where=rotacion > 0, color="green", alpha=0.3, label="↑ Hacia Growth")
    ax.fill_between(rotacion.index, rotacion, 0,
                    where=rotacion < 0, color="red",   alpha=0.3, label="↓ Hacia Value / Defensivo")

    ax.set_title("Rotación Sectorial: Growth vs Value", fontsize=13, fontweight="bold")
    ax.set_xlabel("Fecha")
    ax.set_ylabel("Flujo Relativo Normalizado")
    ax.legend()
    ax.grid(alpha=0.3)

    plt.xticks(rotation=45)
    fig.tight_layout()
    return fig


def fig_top_bottom(flujos_norm: pd.DataFrame, n: int = 5) -> plt.Figure:
    """Barras horizontales con los N sectores con mayor y menor flujo promedio."""
    media = flujos_norm.mean().sort_values()
    top    = pd.concat([media.head(n), media.tail(n)])
    colors = ["#e74c3c" if v < 0 else "#2ecc71" for v in top.values]

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.barh(top.index, top.values, color=colors)
    ax.axvline(0, color="gray", linewidth=0.8)
    ax.set_title(f"Top {n} entradas y salidas de capital (promedio del período)",
                 fontsize=12, fontweight="bold")
    ax.set_xlabel("Flujo Normalizado Promedio")
    fig.tight_layout()
    return fig
