# =============================================================================
# analisis_ventas.py
# Análisis de ventas diarias - Escenario B
# TP: Gestión Colaborativa, Control de Versiones y Organización Empresarial
# Cátedra: Organización Empresarial — UTN TUP 2026
# =============================================================================
# Este script procesa el dataset de ventas diarias del año 2024,
# calcula indicadores clave del desempeño comercial y genera gráficos
# exportados a la carpeta /resultados.
# =============================================================================

import os
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker

# -----------------------------------------------------------------------------
# 1. RUTAS RELATIVAS
# Se usan rutas relativas al directorio raíz del repositorio para garantizar
# reproducibilidad en Google Colab y entornos locales.
# -----------------------------------------------------------------------------

# Detectar el directorio raíz del proyecto (un nivel arriba de /scripts)
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(SCRIPT_DIR)

DATOS_PATH = os.path.join(ROOT_DIR, "datos", "sales_sample_2024.csv")
RESULTADOS_DIR = os.path.join(ROOT_DIR, "resultados")

# Crear la carpeta /resultados si no existe
os.makedirs(RESULTADOS_DIR, exist_ok=True)

# -----------------------------------------------------------------------------
# 2. CARGA Y VALIDACIÓN DE DATOS
# Se valida que el archivo exista y que las columnas requeridas estén presentes.
# -----------------------------------------------------------------------------

print("=" * 60)
print("  ANÁLISIS DE VENTAS 2024")
print("=" * 60)

if not os.path.exists(DATOS_PATH):
    raise FileNotFoundError(
        f"No se encontró el dataset en: {DATOS_PATH}\n"
        "Asegurate de que el archivo sales_sample_2024.csv esté en /datos."
    )

# Cargar el CSV con pandas
df = pd.read_csv(DATOS_PATH, parse_dates=["sales_date"])

# Validar columnas mínimas requeridas
columnas_requeridas = {"id", "sales_date", "sales_amount"}
if not columnas_requeridas.issubset(df.columns):
    raise ValueError(
        f"El dataset no contiene las columnas requeridas: {columnas_requeridas}"
    )

print(f"\nDataset cargado correctamente: {len(df)} registros")
print(f"Período: {df['sales_date'].min().date()} al {df['sales_date'].max().date()}")

# -----------------------------------------------------------------------------
# 3. INDICADORES GENERALES
# Calculamos métricas de resumen para el período completo.
# -----------------------------------------------------------------------------

ventas_totales = df["sales_amount"].sum()
promedio_diario = df["sales_amount"].mean()
venta_maxima = df["sales_amount"].max()
venta_minima = df["sales_amount"].min()

# Día con mayor y menor venta
dia_max = df.loc[df["sales_amount"].idxmax(), "sales_date"].date()
dia_min = df.loc[df["sales_amount"].idxmin(), "sales_date"].date()

print("\n--- INDICADORES GENERALES ---")
print(f"  Ventas totales:        $ {ventas_totales:,.0f}")
print(f"  Promedio diario:       $ {promedio_diario:,.2f}")
print(f"  Venta máxima:          $ {venta_maxima:,} (el {dia_max})")
print(f"  Venta mínima:          $ {venta_minima:,} (el {dia_min})")

# -----------------------------------------------------------------------------
# 4. VENTAS POR MES
# Agrupamos por mes para detectar tendencias estacionales.
# Usamos Period para asegurar orden cronológico correcto.
# -----------------------------------------------------------------------------

df["mes"] = df["sales_date"].dt.to_period("M")
ventas_por_mes = df.groupby("mes")["sales_amount"].sum().reset_index()
ventas_por_mes["mes_str"] = ventas_por_mes["mes"].astype(str)

# Mes con mayor facturación
mes_max = ventas_por_mes.loc[ventas_por_mes["sales_amount"].idxmax(), "mes_str"]
monto_max = ventas_por_mes["sales_amount"].max()

print("\n--- VENTAS POR MES ---")
for _, row in ventas_por_mes.iterrows():
    print(f"  {row['mes_str']}:  $ {row['sales_amount']:,.0f}")

print(f"\n  Mes con mayor facturación: {mes_max} ($ {monto_max:,.0f})")

# -----------------------------------------------------------------------------
# 5. EXPORTAR RESUMEN DE INDICADORES
# Guardamos un archivo de texto con todos los indicadores calculados.
# -----------------------------------------------------------------------------

resumen_path = os.path.join(RESULTADOS_DIR, "resumen_indicadores.txt")
with open(resumen_path, "w", encoding="utf-8") as f:
    f.write("ANÁLISIS DE VENTAS 2024\n")
    f.write("=" * 40 + "\n\n")
    f.write(f"Registros analizados: {len(df)}\n")
    f.write(
        f"Período: {df['sales_date'].min().date()} al {df['sales_date'].max().date()}\n\n"
    )
    f.write("INDICADORES GENERALES\n")
    f.write(f"  Ventas totales:    $ {ventas_totales:,.0f}\n")
    f.write(f"  Promedio diario:   $ {promedio_diario:,.2f}\n")
    f.write(f"  Venta máxima:      $ {venta_maxima:,} ({dia_max})\n")
    f.write(f"  Venta mínima:      $ {venta_minima:,} ({dia_min})\n\n")
    f.write("VENTAS POR MES\n")
    for _, row in ventas_por_mes.iterrows():
        f.write(f"  {row['mes_str']}:  $ {row['sales_amount']:,.0f}\n")
    f.write(f"\nMes con mayor facturación: {mes_max} ($ {monto_max:,.0f})\n")

print(f"\nResumen exportado a: {resumen_path}")

# -----------------------------------------------------------------------------
# 6. GRÁFICO: EVOLUCIÓN MENSUAL DE VENTAS
# Mostramos la tendencia mensual con anotación del mes pico.
# -----------------------------------------------------------------------------

fig, ax = plt.subplots(figsize=(12, 5))

ax.bar(
    ventas_por_mes["mes_str"],
    ventas_por_mes["sales_amount"],
    color="steelblue",
    edgecolor="white",
    width=0.6,
)

# Resaltar el mes con mayor facturación
idx_max = ventas_por_mes["sales_amount"].idxmax()
ax.bar(
    ventas_por_mes.loc[idx_max, "mes_str"],
    ventas_por_mes.loc[idx_max, "sales_amount"],
    color="darkorange",
    edgecolor="white",
    width=0.6,
    label=f"Mes pico: {mes_max}",
)

# Línea de promedio mensual
promedio_mensual = ventas_por_mes["sales_amount"].mean()
ax.axhline(
    promedio_mensual,
    color="red",
    linestyle="--",
    linewidth=1.2,
    label=f"Promedio mensual: ${promedio_mensual:,.0f}",
)

ax.set_title("Evolución de Ventas Mensuales — 2024", fontsize=14, fontweight="bold")
ax.set_xlabel("Mes", fontsize=11)
ax.set_ylabel("Monto Total de Ventas ($)", fontsize=11)
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))
ax.set_xticks(range(len(ventas_por_mes)))
ax.set_xticklabels(ventas_por_mes["mes_str"], rotation=45, ha="right")
ax.legend(fontsize=10)
ax.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()

grafico_path = os.path.join(RESULTADOS_DIR, "evolucion_ventas.png")
fig.savefig(grafico_path, dpi=150, bbox_inches="tight")
plt.close(fig)

print(f"Gráfico exportado a: {grafico_path}")

# -----------------------------------------------------------------------------
# 7. GRÁFICO: DISTRIBUCIÓN DE VENTAS DIARIAS (histograma)
# Permite entender la dispersión y frecuencia de los montos diarios.
# -----------------------------------------------------------------------------

fig2, ax2 = plt.subplots(figsize=(10, 5))

ax2.hist(
    df["sales_amount"],
    bins=20,
    color="steelblue",
    edgecolor="white",
    alpha=0.85,
)
ax2.axvline(
    promedio_diario,
    color="red",
    linestyle="--",
    linewidth=1.5,
    label=f"Promedio diario: ${promedio_diario:,.0f}",
)

ax2.set_title("Distribución de Ventas Diarias — 2024", fontsize=14, fontweight="bold")
ax2.set_xlabel("Monto de Venta ($)", fontsize=11)
ax2.set_ylabel("Frecuencia (días)", fontsize=11)
ax2.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))
ax2.legend(fontsize=10)
ax2.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()

hist_path = os.path.join(RESULTADOS_DIR, "distribucion_ventas_diarias.png")
fig2.savefig(hist_path, dpi=150, bbox_inches="tight")
plt.close(fig2)

print(f"Histograma exportado a: {hist_path}")

print("\n✔ Análisis completado. Resultados en /resultados.")
