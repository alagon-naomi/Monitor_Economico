"""Módulo de visualización con al menos tres tipos de gráficos distintos."""

import matplotlib.pyplot as plt


def graficar_evolucion_inflacion(df, ruta_salida=None):
    """Gráfico 1 (Líneas): Evolución temporal de la inflación anual por país."""
    fig, ax = plt.subplots(figsize=(9, 4.5))
    for pais, grupo in df.groupby("pais"):
        g = grupo.sort_values("anio")
        ax.plot(g["anio"], g["inflacion_pct"], marker="o", label=pais)
    ax.set_title("Evolución anual de la inflación (2014–2025)")
    ax.set_xlabel("Año")
    ax.set_ylabel("Inflación anual (%)")
    ax.legend()
    ax.grid(alpha=0.3)
    fig.tight_layout()
    if ruta_salida:
        fig.savefig(ruta_salida, dpi=150, bbox_inches="tight")
    plt.show()


def graficar_comparacion_exportaciones(resumen, ruta_salida=None):
    """Gráfico 2 (Barras): Comparación promedio de exportaciones (% del PBI)."""
    fig, ax = plt.subplots(figsize=(8, 4.5))
    datos = resumen.sort_values("exportaciones_prom", ascending=False)
    colores = ["#1b5a82", "#2b8cbe", "#7bccc4", "#bae4bc"][: len(datos)]
    ax.bar(datos["pais"], datos["exportaciones_prom"], color=colores)
    ax.set_title("Peso promedio de las exportaciones en el PBI por país")
    ax.set_xlabel("País")
    ax.set_ylabel("Exportaciones (% del PBI)")
    ax.grid(axis="y", alpha=0.3)
    fig.tight_layout()
    if ruta_salida:
        fig.savefig(ruta_salida, dpi=150, bbox_inches="tight")
    plt.show()


def graficar_relacion_pbi_inflacion(df, ruta_salida=None):
    """Gráfico 3 (Dispersión): Relación entre inflación y crecimiento del PBI."""
    fig, ax = plt.subplots(figsize=(8, 4.5))
    for pais, grupo in df.groupby("pais"):
        ax.scatter(grupo["inflacion_pct"], grupo["crecimiento_pbi_pct"], label=pais, alpha=0.75)
    ax.axhline(0, color="gray", linestyle="--", linewidth=0.8)
    ax.set_title("Relación entre inflación y crecimiento del PBI")
    ax.set_xlabel("Inflación anual (%)")
    ax.set_ylabel("Crecimiento del PBI (%)")
    ax.legend()
    ax.grid(alpha=0.3)
    fig.tight_layout()
    if ruta_salida:
        fig.savefig(ruta_salida, dpi=150, bbox_inches="tight")
    plt.show()
