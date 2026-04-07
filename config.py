# ─────────────────────────────────────────────────────────────
#  Configuración del análisis de rotación sectorial
# ─────────────────────────────────────────────────────────────

ETF = {
    # Índices amplios
    "S&P 500":                "SPY",
    "Nasdaq 100":             "QQQ",
    "Dow Jones":              "DIA",
    "Russell 2000":           "IWM",

    # Metales y Materias Primas
    "Gold":                   "GLD",
    "Silver":                 "SLV",
    "Copper":                 "CPER",
    "Platinum":               "PPLT",
    "Lithium & Battery Tech": "LIT",
    "Rare Earth Metals":      "REMX",
    "Petroleum":              "WTI",

    # Sectores SPDR
    "Technology":             "XLK",
    "Energy":                 "XLE",
    "Financials":             "XLF",
    "Consumer Staples":       "XLP",
    "Consumer Discretionary": "XLY",
    "Healthcare":             "XLV",
    "Industrials":            "XLI",
    "Materials":              "XLB",
    "Utilities":              "XLU",
    "Real Estate":            "XLRE",

    # Temáticos
    "Aerospace & Defense":    "ITA",
    "Semiconductors":         "SOXX",
    "Biotechnology":          "IBB",
    "Cybersecurity":          "HACK",
    "Cloud Computing":        "CLOU",
    "Commodities":            "DBC",
    "Real Assets":            "RLY",
    "Infrastructure":         "TOLZ",
    "Agriculture":            "MOO",

    # Cripto
    "Bitcoin":                "IBIT",
    "Ethereum":               "ETHA",
}

GROWTH_SECTORS = [
    "Technology", "Semiconductors", "Biotechnology",
    "Cybersecurity", "Cloud Computing",
    "Consumer Discretionary",
    "Industrials", "Financials", "Real Estate",
    "Aerospace & Defense", "Infrastructure",
    "Lithium & Battery Tech", "Rare Earth Metals",
    "Bitcoin", "Ethereum",
]

VALUE_SECTORS = [
    "Consumer Staples", "Utilities", "Healthcare",
    "Energy", "Materials", "Agriculture",
    "Gold", "Silver", "Copper", "Platinum",
    "Commodities", "Real Assets",
]

PERIODOS   = ["1mo", "3mo", "6mo", "1y", "2y"]
INTERVALOS = ["1d", "1wk", "1mo"]
