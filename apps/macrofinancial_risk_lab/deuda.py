"""Dinamica de la deuda publica: identidad contable y panel anual sintetico.

    d_t = d_{t-1} (1 + i) / (1 + gn) - pb + sf        gn = (1 + g)(1 + pi) - 1

Todas las razones son deuda BRUTA del gobierno general sobre PIB nominal, en
puntos porcentuales del PIB. Tasas en tanto por ciento. Los paises no existen.
"""

from __future__ import annotations

import csv
import random
from math import isfinite
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
RUTA = RAIZ / "datasets" / "synthetic" / "public_debt_panel_synthetic.csv"
SEMILLA = 2026

COLUMNAS = (
    "obs_id", "pais", "anio_indice", "condiciones_financieras", "crecimiento_real_pct",
    "inflacion_pct", "tasa_implicita_pct", "balance_primario_pib_pct",
    "ajuste_stock_flujo_pib_pct", "deuda_bruta_pib_pct",
)


def crecimiento_nominal(real_pct: float, inflacion_pct: float) -> float:
    """Composicion exacta: no es la suma de las dos tasas."""
    return ((1 + real_pct / 100) * (1 + inflacion_pct / 100) - 1) * 100


def siguiente(deuda: float, tasa_pct: float, real_pct: float, inflacion_pct: float,
              balance_primario: float, ajuste: float = 0.0) -> float:
    """Razon deuda/PIB al cierre del anio. Superavit primario positivo la reduce."""
    valores = (deuda, tasa_pct, real_pct, inflacion_pct, balance_primario, ajuste)
    if any(v is None or not isfinite(v) for v in valores):
        raise ValueError("falta un valor o no es finito")
    if deuda < 0:
        raise ValueError("la deuda bruta no puede ser negativa")
    nominal = crecimiento_nominal(real_pct, inflacion_pct) / 100
    if nominal <= -1:
        raise ValueError("el PIB nominal no puede desaparecer")
    return deuda * (1 + tasa_pct / 100) / (1 + nominal) - balance_primario + ajuste


def balance_que_estabiliza(deuda: float, tasa_pct: float, real_pct: float,
                           inflacion_pct: float, ajuste: float = 0.0) -> float:
    return siguiente(deuda, tasa_pct, real_pct, inflacion_pct, 0.0, ajuste) - deuda


def deuda_neta(bruta: float, activos_financieros: float) -> float:
    """Bruta menos activos financieros computables (misma unidad)."""
    return bruta - activos_financieros


def tasa_efectiva(anterior: float, mercado: float, refinanciado: float) -> float:
    """Solo la fraccion que vence o se emite paga la tasa de mercado."""
    if not 0 <= refinanciado <= 1:
        raise ValueError("la fraccion refinanciada va de 0 a 1")
    return anterior + refinanciado * (mercado - anterior)


def generar(semilla: int = SEMILLA, paises: int = 10, anios: int = 45) -> list[dict[str, object]]:
    azar = random.Random(semilla)
    factor, estado = [], 0.0
    for _ in range(anios):
        estado = 0.5 * estado + azar.gauss(0, 0.7)
        factor.append(estado)
    filas: list[dict[str, object]] = []
    for p in range(paises):
        letra = chr(ord("A") + p)
        deuda, tasa, icf = 38.0 + 3.5 * p, 6.0, 0.0
        for t in range(anios):
            icf = round(0.4 * icf + 0.6 * factor[t] + azar.gauss(0, 0.45), 3)
            real = round(3.0 - 1.0 * icf + azar.gauss(0, 1.2 + 0.5 * max(icf, 0)), 3)
            inflacion = round(4.0 + azar.gauss(0, 0.8), 3)
            tasa = round(0.7 * tasa + 0.3 * (6.5 + 1.2 * icf) + azar.gauss(0, 0.35), 3)
            primario = round(-0.2 + 0.06 * (deuda - 55) - 0.6 * max(icf, 0)
                             + azar.gauss(0, 0.8), 3)
            # los pasivos contingentes aparecen con tension: cola superior mas larga
            contingente = abs(azar.gauss(0, 2.5)) if icf > 0.8 else 0.0
            ajuste = round(azar.gauss(0, 0.6) + contingente, 3)
            deuda = round(max(5.0, siguiente(deuda, tasa, real, inflacion, primario, ajuste)), 3)
            filas.append(dict(zip(COLUMNAS, (
                f"{letra}-{t + 1:02d}", f"PAIS_{letra}", t + 1, icf, real, inflacion,
                tasa, primario, ajuste, deuda))))
    return filas


def escribir(ruta: Path = RUTA) -> Path:
    ruta.parent.mkdir(parents=True, exist_ok=True)
    with ruta.open("w", encoding="utf-8", newline="") as fh:
        escritor = csv.DictWriter(fh, fieldnames=COLUMNAS, lineterminator="\n")
        escritor.writeheader()
        escritor.writerows(generar())
    return ruta


def cargar(ruta: Path = RUTA) -> list[dict[str, object]]:
    with ruta.open(encoding="utf-8", newline="") as fh:
        filas: list[dict[str, object]] = list(csv.DictReader(fh))
    for fila in filas:
        for columna in COLUMNAS[2:]:
            if fila[columna] in ("", None):
                raise ValueError(f"valor ausente en {fila['obs_id']}: {columna}")
            fila[columna] = float(fila[columna])
        fila["anio_indice"] = int(fila["anio_indice"])
    return filas
