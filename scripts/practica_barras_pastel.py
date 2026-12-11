# practica_barras_pastel.py — Práctica guiada 4a-bis (Python)
# Completa los pasos marcados con TODO. Ejecuta desde la raíz del repositorio:
#   python scripts/practica_barras_pastel.py
#
# Requiere: pandas, matplotlib.
#
# Reglas del buen gráfico que debes aplicar:
#   - título que diga qué se muestra
#   - ejes con unidades ("Días registrados", "Ventas (USD)")
#   - escala desde cero en las barras
#   - barras ordenadas por magnitud y horizontales para etiquetas largas
#   - pastel solo con 2–4 categorías y mensaje de proporción
#   - gráficos guardados como archivo en figuras/

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # permite ejecutar sin pantalla

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.ticker import FuncFormatter

AZUL, ORO = "#205080", "#8a6d1f"
BASE = Path(__file__).resolve().parent.parent
SALIDA = BASE / "figuras"
SALIDA.mkdir(exist_ok=True)


def guardar(fig, nombre):
    """Guarda la figura como PNG y libera la memoria."""
    fig.tight_layout()
    fig.savefig(SALIDA / f"{nombre}.png", dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def main():
    # ------------------------------------------------------------------
    # TODO 1: carga data/ventas_diarias.csv en `ventas`
    #         Pista: pd.read_csv("data/ventas_diarias.csv")
    # ------------------------------------------------------------------
    ventas = pd.read_csv(BASE / "data" / "ventas_diarias.csv")
    
    # ------------------------------------------------------------------
    # TODO 2: tablas de frecuencia (absoluta y relativa) por región y sucursal
    #         Pista: value_counts() y value_counts(normalize=True)
    #         Verifica que las absolutas suman 280 y las relativas 1.0.
    # ------------------------------------------------------------------
    dias_region = ventas["region"].value_counts()
    dias_suc = ventas["sucursal"].value_counts()
    dias_r = pd.DataFrame({"dias": dias_region,"proporcion": (dias_region / dias_region.sum()).round(3)})
    print(dias_r)
    print()
    print(dias_suc)
    print()
    # ------------------------------------------------------------------
    # TODO 3: barras de días por región
    #         - `plot(kind="bar")`
    #         - título, xlabel "Región", ylabel "Días registrados"
    #         - escala desde cero (set_ylim(0, 200))
    #         - guardar con guardar(fig, "barras_dias_region")
    # ------------------------------------------------------------------
    fig, ax= plt.subplots(figsize=(6,3.8))
    dias_region.plot(kind="bar", color = "#205080", edgecolor="green", ax=ax)
    ax.set_title("Dias de venta por region")
    ax.set_xlabel("Region")
    ax.set_ylabel("Dias registrados")
    ax.set_ylim(0,200)
    ax.tick_params(axis="x", rotation=45)
    fig.tight_layout()
    guardar(fig, "barras_dias_region")
    # ------------------------------------------------------------------
    # TODO 4: barras de días por sucursal
    #         - horizontales: `plot(kind="barh")`
    #         - xlabel "Días registrados", xlim 0–60
    #         - guardar con guardar(fig, "barras_dias_sucursal")
    # ------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(6,3.8))
    dias_suc.plot(kind="barh", color = "#205080", edgecolor="white", ax=ax)
    ax.set_title("Dias de venta por sucursal")
    ax.set_xlabel("Dias registrados")
    ax.set_ylabel("")
    ax.set_xlim(0, 60)
    fig.tight_layout()
    guardar(fig, "barras_dias_sucursal")
    # ------------------------------------------------------------------
    # TODO 5: volumen por región y por sucursal
    #         Pista: ventas.groupby("region")["ventas"].sum()
    #                ventas.groupby("sucursal")["ventas"].sum()
    #         Calcula también la venta media por día (volumen / días).
    # ------------------------------------------------------------------
    vol_region = ventas.groupby("region")["ventas"].sum()
    vol_suc = ventas.groupby("sucursal")["ventas"].sum()

    tabla_region = pd.DataFrame({
        "dias": dias_region,
        "volumen": vol_region,
    })
    tabla_region["media_por_dia"] = (tabla_region["volumen"] / tabla_region["dias"]).round(2)

    tabla_suc = pd.DataFrame({
        "dias": dias_suc,
        "volumen": vol_suc,
    })
    tabla_suc["media_por_dia"] = (tabla_suc["volumen"] / tabla_suc["dias"]).round(2)
    
    print(tabla_region)
    print()
    print(tabla_suc)
    print()
    # ------------------------------------------------------------------
    # TODO 6: barras de volumen
    #         - por región: barras verticales, eje Y "Ventas (USD)",
    #           escala desde cero y separador de miles.
    #         - por sucursal: barras horizontales y ordenadas por magnitud,
    #           eje X "Ventas (USD)".
    #         - guardar "barras_volumen_region" y "barras_volumen_sucursal".
    # ------------------------------------------------------------------
    miles = FuncFormatter(lambda x, _: f"{x:,.0f}")

    # Por región (verticales)
    fig, ax = plt.subplots(figsize=(6, 3.8))
    vol_region.sort_values(ascending=False).plot(kind="bar", color=AZUL, edgecolor="white", ax=ax)
    ax.set_title("Volumen de ventas por región")
    ax.set_xlabel("Región")
    ax.set_ylabel("Ventas (USD)")
    ax.set_ylim(0, vol_region.max() * 1.1)
    ax.yaxis.set_major_formatter(miles)
    ax.tick_params(axis="x", rotation=0)
    guardar(fig, "barras_volumen_region")

    # Por sucursal (horizontales, ordenadas por magnitud)
    fig, ax = plt.subplots(figsize=(6, 3.8))
    vol_suc.sort_values().plot(kind="barh", color=AZUL, edgecolor="white", ax=ax)
    ax.set_title("Volumen de ventas por sucursal")
    ax.set_xlabel("Ventas (USD)")
    ax.set_ylabel("")
    ax.set_xlim(0, vol_suc.max() * 1.1)
    ax.xaxis.set_major_formatter(miles)
    guardar(fig, "barras_volumen_sucursal")
    # ------------------------------------------------------------------
    # TODO 7: pastel de región (2 categorías)
    #         - `plot(kind="pie", autopct="%.1f%%", startangle=90)`
    #         - sin ylabel; título "Proporción de días por región"
    #         - guardar "pastel_dias_region"
    #         - En el informe: ¿aporta algo frente a las barras?
    # ------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(5, 4))
    dias_region.plot(kind="pie", autopct="%.1f%%", startangle=90,
                 counterclock=False, colors=["#0000FF", "#00FF00"], ax=ax)
    ax.set_title("Proporción de días por región")
    ax.set_ylabel("")
    guardar(fig, "pastel_dias_region")
    # ------------------------------------------------------------------
    # TODO 8: pastel de sucursal (5 categorías)
    #         - mismo esquema, con la participación por volumen
    #         - guardar "pastel_volumen_sucursal"
    #         - En el informe: ¿se distingue la porción mayor de la segunda?
    # ------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(5, 4))
    vol_suc.sort_values(ascending=False).plot(
        kind="pie", autopct="%.1f%%", startangle=90, counterclock=False, ax=ax
    )
    ax.set_title("Participación de cada sucursal en el volumen de ventas")
    ax.set_ylabel("")
    guardar(fig, "pastel_volumen_sucursal")
    # ------------------------------------------------------------------
    # TODO 9: imprime las tablas de referencia y confirma los 6 gráficos
    #         Pista: print(pd.DataFrame({...})) y un print final.
    # ------------------------------------------------------------------
    print("Por región:")
    print(tabla_region)
    print()
    print("Por sucursal:")
    print(tabla_suc)
    print()
    print("Suma de días:", dias_region.sum(), "| Suma de proporciones:", round(dias_r["proporcion"].sum(), 3))
    print("Gráficos generados: barras_dias_region, barras_dias_sucursal, "
          "barras_volumen_region, barras_volumen_sucursal, "
          "pastel_dias_region, pastel_volumen_sucursal")
    print(f"Listo: revisa los gráficos en {SALIDA}/")


if __name__ == "__main__":
    main()
