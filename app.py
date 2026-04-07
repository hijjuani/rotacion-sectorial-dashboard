import streamlit as st
import pandas as pd

from config import ETF, GROWTH_SECTORS, VALUE_SECTORS, PERIODOS, INTERVALOS
from data_loader import descargar_etfs, calcular_flujos
from analysis import normalizar_zscore, calcular_rotacion
from charts import fig_heatmap, fig_rotacion, fig_top_bottom

# Para correr: streamlit run app.py

# ─────────────────────────────────────────────
#  Configuración de página
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Rotación Sectorial",
    page_icon="📊",
    layout="wide",
)

st.title("📊 Rotación de Flujos Sectoriales")
st.caption("Flujo de dinero normalizado entre ETFs de distintos sectores y categorías.")

# ─────────────────────────────────────────────
#  Sidebar – controles
# ─────────────────────────────────────────────
with st.sidebar:
    st.header("⚙️ Parámetros")

    periodo   = st.selectbox("Período", PERIODOS, index=2)
    intervalo = st.selectbox("Intervalo", INTERVALOS, index=1)

    st.divider()
    st.subheader("Sectores a incluir")
    todos = list(ETF.keys())
    seleccionados = st.multiselect(
        "ETFs / Sectores",
        options=todos,
        default=todos,
    )

    st.divider()
    top_n = st.slider("Top N sectores (barras)", min_value=3, max_value=10, value=5)

    actualizar = st.button("🔄 Actualizar datos", use_container_width=True)

# ─────────────────────────────────────────────
#  Descarga y cálculo (con caché)
# ─────────────────────────────────────────────
@st.cache_data(ttl=1800, show_spinner=False)
def cargar_todo(periodo: str, intervalo: str):
    data = descargar_etfs(ETF, periodo, intervalo)
    flujos_df, errores = calcular_flujos(data, ETF)
    return flujos_df, errores

if actualizar:
    st.cache_data.clear()

with st.spinner("Descargando datos de Yahoo Finance..."):
    flujos_df, errores = cargar_todo(periodo, intervalo)

if errores:
    st.warning(f"Sin datos para: {', '.join(errores)}")

# Filtrar sectores seleccionados
cols_validas = [s for s in seleccionados if s in flujos_df.columns]
flujos_filtrado = flujos_df[cols_validas]
flujos_norm     = normalizar_zscore(flujos_filtrado)

# ─────────────────────────────────────────────
#  Métricas rápidas
# ─────────────────────────────────────────────
flow_growth, flow_value, rotacion = calcular_rotacion(
    flujos_norm, GROWTH_SECTORS, VALUE_SECTORS
)

ultimo_growth  = flow_growth.iloc[-1]  if not flow_growth.empty  else 0
ultimo_value   = flow_value.iloc[-1]   if not flow_value.empty   else 0
ultima_rotacion = rotacion.iloc[-1]    if not rotacion.empty     else 0

col1, col2, col3 = st.columns(3)
col1.metric("Flujo Growth (último período)",   f"{ultimo_growth:.3f}")
col2.metric("Flujo Value (último período)",    f"{ultimo_value:.3f}")
col3.metric(
    "Rotación neta",
    f"{ultima_rotacion:.3f}",
    delta="↑ Growth" if ultima_rotacion > 0 else "↓ Value / Defensivo",
    delta_color="normal",
)

st.divider()

# ─────────────────────────────────────────────
#  Gráficos
# ─────────────────────────────────────────────
st.subheader("🌡️ Heatmap de flujos normalizados")
st.pyplot(fig_heatmap(flujos_norm), width="stretch")

st.subheader("📈 Rotación Growth vs Value")
st.pyplot(fig_rotacion(rotacion), width="stretch")

st.subheader(f"🏆 Top {top_n} entradas y salidas de capital")
st.pyplot(fig_top_bottom(flujos_norm, n=top_n), width="stretch")

# ─────────────────────────────────────────────
#  Tabla de datos crudos (expandible)
# ─────────────────────────────────────────────
with st.expander("🔢 Ver datos de flujos normalizados"):
    st.dataframe(
        flujos_norm.style.background_gradient(cmap="RdYlGn", axis=None, vmin=-2, vmax=2),
        width="stretch",
    )
