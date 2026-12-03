"""Panel sintetico pais-trimestre: generador con semilla fija y lector.

Los paises PAIS_A..PAIS_H no existen. El proceso generador es conocido y se
documenta en datasets/schemas/macrofinancial_panel_synthetic.md; la interaccion
verdadera entre fragilidad y riesgo de cola es CERO.
"""

from __future__ import annotations

import csv
import random
from pathlib import Path
from statistics import NormalDist

RAIZ = Path(__file__).resolve().parents[2]
RUTA = RAIZ / "datasets" / "synthetic" / "macrofinancial_panel_synthetic.csv"
SEMILLA = 2026

COLUMNAS = (
    "obs_id", "pais", "trimestre", "condiciones_financieras", "fragilidad_bancaria_pct",
    "deuda_publica_pib_pct", "balance_fiscal_pib_pct", "morosidad_pct",
    "riesgo_global", "crecimiento_siguiente_pct", "spread_soberano_pb",
)

BETA_FRAGILIDAD, BETA_COLA, BETA_INTERACCION = 18.0, 22.0, 0.0


def generar(semilla: int = SEMILLA) -> list[dict[str, object]]:
    azar = random.Random(semilla)
    z05 = NormalDist().inv_cdf(0.05)
    globales, estado = [], 0.0
    for _ in range(40):
        estado = 0.7 * estado + azar.gauss(0, 0.6)
        globales.append(estado)
    filas: list[dict[str, object]] = []
    for p, letra in enumerate("ABCDEFGH"):
        efecto_pais = 90 + 25 * p
        icf, deuda = 0.0, 35.0 + 5 * p
        for t in range(40):
            icf = 0.6 * icf + 0.4 * globales[t] + azar.gauss(0, 0.45)
            media = 2.8 - 0.8 * icf
            sigma = max(0.5, 1.2 + 0.6 * icf)
            crecimiento = media + azar.gauss(0, sigma)
            cola = -(media + z05 * sigma)
            fragilidad = max(0.2, 2.0 + 0.9 * icf + azar.gauss(0, 0.6))
            balance = -2.0 - 0.5 * icf + azar.gauss(0, 0.8)
            deuda = max(10.0, deuda - 0.2 * (balance + 2.0) + azar.gauss(0, 0.6))
            spread = (efecto_pais + BETA_FRAGILIDAD * fragilidad + BETA_COLA * cola
                      + BETA_INTERACCION * fragilidad * cola + 1.5 * deuda
                      + 20 * globales[t] + azar.gauss(0, 28))
            filas.append({
                "obs_id": f"{letra}-{t + 1:02d}",
                "pais": f"PAIS_{letra}",
                "trimestre": f"T{t + 1:02d}",
                "condiciones_financieras": round(icf, 3),
                "fragilidad_bancaria_pct": round(fragilidad, 3),
                "deuda_publica_pib_pct": round(deuda, 2),
                "balance_fiscal_pib_pct": round(balance, 2),
                "morosidad_pct": round(max(0.3, 2.5 + 0.6 * icf + azar.gauss(0, 0.3)), 2),
                "riesgo_global": round(globales[t], 3),
                "crecimiento_siguiente_pct": round(crecimiento, 2),
                "spread_soberano_pb": round(max(15.0, spread), 1),
            })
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
        for columna in COLUMNAS[3:]:
            fila[columna] = float(fila[columna])
    return filas
