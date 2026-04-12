# 📊 Rotación Sectorial – Dashboard con Streamlit

Dashboard interactivo para analizar la **rotación de flujos de dinero** entre distintos sectores del mercado usando ETFs representativos. Permite cambiar el período, el intervalo y los sectores desde la interfaz sin tocar el código.

---

## 🖥️ Vista previa

El dashboard incluye:
- **Sidebar** con controles de período, intervalo y selección de sectores
- **Métricas rápidas** de flujo Growth, Value y rotación neta del último período
- **Heatmap** de flujos normalizados por sector y fecha
- **Gráfico de rotación** Growth vs Value con áreas rellenas
- **Barras Top N** de sectores con mayor y menor entrada de capital
- **Tabla expandible** con los datos normalizados completos

![image alt](https://github.com/hijjuani/rotacion-sectorial-dashboard/blob/cee552a725b1c529101c0673b13e3ca94a66ce00/Dashboard%20Preview.jpg)

---

## 🧠 Teoría

### Flujo de dinero

El flujo de dinero por período se calcula como:

```
Flujo = ΔPrecio × Volumen
```

- **Flujo positivo**: el precio subió con alto volumen → entrada de capital.
- **Flujo negativo**: el precio bajó con alto volumen → salida de capital.

Esta métrica captura tanto la dirección del movimiento como su magnitud (cuánto dinero participó).

### Normalización Z-score

Para comparar sectores con precios y volúmenes de escalas completamente distintas (ej. Gold vs Cloud Computing), se aplica Z-score por columna:

```
Z = (x − μ) / σ
```

Esto transforma cada serie a una escala común centrada en 0, donde valores extremos (±2) indican flujos inusualmente altos o bajos respecto al promedio histórico del período.

### Rotación sectorial: Growth vs Value

La **rotación sectorial** es el fenómeno por el cual el capital se desplaza entre categorías de activos según el contexto macroeconómico:

- En entornos de **tasas bajas y crecimiento**: el capital fluye hacia sectores *growth* (tecnología, cripto, disruptivos).
- En entornos de **tasas altas, inflación o incertidumbre**: el capital rota hacia sectores *value/defensivos* (utilities, consumer staples, commodities, oro).

La métrica de rotación neta se calcula como:

```
Rotación = flujo_growth_promedio − flujo_value_promedio
```

Un valor positivo sostenido indica apetito por riesgo (*risk-on*); uno negativo, aversión al riesgo (*risk-off*).

---

## 🗂️ Estructura del proyecto

```
sector-rotation/
│
├── app.py              # Dashboard Streamlit (punto de entrada)
├── config.py           # ETFs, clasificación Growth/Value, opciones de UI
├── data_loader.py      # Descarga de datos y cálculo de flujos
├── analysis.py         # Normalización Z-score y cálculo de rotación
├── charts.py           # Figuras matplotlib (heatmap, rotación, barras)
│
├── requirements.txt
└── README.md
```

---

## ⚙️ Instalación

```bash
pip install -r requirements.txt
```

---

## ▶️ Uso

```bash
streamlit run app.py
```

El dashboard se abre automáticamente en el navegador en `http://localhost:8501`.

### Controles disponibles en el sidebar

| Control | Opciones | Descripción |
|---|---|---|
| Período | `1mo` `3mo` `6mo` `1y` `2y` | Ventana histórica de los datos |
| Intervalo | `1d` `1wk` `1mo` | Granularidad de cada barra |
| Sectores | multiselect | Qué ETFs incluir en el análisis |
| Top N | 3 – 10 | Cantidad de sectores en el gráfico de barras |
| Actualizar datos | botón | Fuerza una nueva descarga (limpia el caché) |

> Los datos se cachean por **30 minutos** para evitar requests innecesarios a Yahoo Finance.

---

## 📚 Referencias

- Damodaran, A. (2012). *Investment Valuation.* Wiley Finance.
- [Sector SPDRs – ETF Reference](https://www.sectorspdr.com)
- [yfinance Documentation](https://github.com/ranaroussi/yfinance)

---

## 📝 Licencia

MIT License. Libre para usar, modificar y distribuir.
