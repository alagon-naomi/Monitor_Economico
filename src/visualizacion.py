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
    