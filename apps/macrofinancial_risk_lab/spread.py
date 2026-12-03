"""Pronostico EDUCATIVO del spread del trimestre siguiente sobre el panel sintetico.

No esta calibrado con ningun pais. Sirve para ensenar a separar entrenamiento y
evaluacion en el tiempo y a comparar contra una referencia ingenua.

    spread_{t+1} = a_i + b' x_t

Solo entran variables conocidas en t. No entra `crecimiento_siguiente_pct`, que es
futuro, ni el riesgo de cola, que en este laboratorio es una funcion lineal exacta
de las condiciones financieras.
"""

from __future__ import annotations

from math import isfinite
from statistics import fmean

from .dar import _efectos_fijos

VARIABLES = ("spread_soberano_pb", "deuda_publica_pib_pct", "deuda_relativa_pib_pct",
             "balance_fiscal_pib_pct", "condiciones_financieras", "fragilidad_bancaria_pct",
             "riesgo_global")


def periodo(fila: dict) -> int:
    return int(str(fila["trimestre"])[1:])


def preparar(filas: list[dict]) -> list[dict]:
    """Agrega la deuda relativa a la mediana de los paises DEL MISMO trimestre."""
    por_t: dict[int, list[float]] = {}
    for f in filas:
        por_t.setdefault(periodo(f), []).append(f["deuda_publica_pib_pct"])
    medianas = {}
    for t, v in por_t.items():
        v = sorted(v)
        medianas[t] = (v[(len(v) - 1) // 2] + v[len(v) // 2]) / 2
    return [{**f, "deuda_relativa_pib_pct": f["deuda_publica_pib_pct"] - medianas[periodo(f)]}
            for f in filas]


def ajustar(filas: list[dict], hasta: int | None = None):
    """Usa parejas (t, t+1) con t+1 <= `hasta`."""
    datos = preparar(filas)
    siguiente = {(f["pais"], periodo(f)): f["spread_soberano_pb"] for f in datos}
    muestra = [(f, siguiente[(f["pais"], periodo(f) + 1)]) for f in datos
               if (f["pais"], periodo(f) + 1) in siguiente
               and (hasta is None or periodo(f) + 1 <= hasta)]
    if len(muestra) < 10 * len(VARIABLES):
        raise ValueError("muestra insuficiente")
    x = [[f[v] for v in VARIABLES] for f, _ in muestra]
    y = [objetivo for _, objetivo in muestra]
    if not all(isfinite(v) for fila in x for v in fila) or not all(map(isfinite, y)):
        raise ValueError("hay valores ausentes o no finitos")
    return _efectos_fijos(x, y, [f["pais"] for f, _ in muestra])


def predecir(modelo, fila: dict) -> float:
    beta, fijos = modelo
    return fijos[fila["pais"]] + sum(b * fila[v] for b, v in zip(beta, VARIABLES))


def validar(filas: list[dict], primer_origen: int = 24) -> dict[str, float]:
    """Origen movil: error absoluto medio frente a "el spread no cambia"."""
    datos = preparar(filas)
    siguiente = {(f["pais"], periodo(f)): f["spread_soberano_pb"] for f in datos}
    modelo_err, ingenuo_err = [], []
    for origen in range(primer_origen, max(map(periodo, datos))):
        modelo = ajustar(filas, hasta=origen)
        for f in datos:
            if periodo(f) == origen:
                real = siguiente[(f["pais"], origen + 1)]
                modelo_err.append(abs(real - predecir(modelo, f)))
                ingenuo_err.append(abs(real - f["spread_soberano_pb"]))
    if not modelo_err:
        raise ValueError("no hay origenes evaluables")
    return {"pronosticos": len(modelo_err), "error_modelo_pb": fmean(modelo_err),
            "error_sin_cambio_pb": fmean(ingenuo_err)}
