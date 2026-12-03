"""Panel con efectos fijos, interaccion y errores agrupados por pais.

    spread_it = a_i + b1 F_it + b2 C_it + b3 (F_it x C_it) + g' z_it + e_it

F es la fragilidad bancaria y C el riesgo de cola (positivo = peor). El efecto
marginal de F depende de C: b1 + b3 C. Un coeficiente estimado en un panel
observacional es una asociacion condicional, no un efecto causal.
"""

from __future__ import annotations

from dataclasses import dataclass
from math import sqrt

from .algebra import invertir, producto


@dataclass(frozen=True)
class Ajuste:
    nombres: list[str]
    beta: list[float]
    varianza: list[list[float]]
    n: int
    grupos: int

    def coef(self, nombre: str) -> float:
        return self.beta[self.nombres.index(nombre)]

    def error(self, nombre: str) -> float:
        i = self.nombres.index(nombre)
        return sqrt(self.varianza[i][i])


def t_critico(grados: int) -> float:
    """t bilateral al 95 % para pocos grupos (tabla estandar)."""
    tabla = {5: 2.571, 6: 2.447, 7: 2.365, 8: 2.306, 9: 2.262, 10: 2.228, 11: 2.201,
             12: 2.179, 13: 2.160, 14: 2.145, 15: 2.131, 19: 2.093, 24: 2.064, 29: 2.045}
    validos = [g for g in tabla if g <= grados]
    return tabla[max(validos)] if validos else 4.303


def _centrar(valores: list[float], grupos: list[str]) -> list[float]:
    suma: dict[str, float] = {}
    cuenta: dict[str, int] = {}
    for v, g in zip(valores, grupos):
        suma[g] = suma.get(g, 0.0) + v
        cuenta[g] = cuenta.get(g, 0) + 1
    return [v - suma[g] / cuenta[g] for v, g in zip(valores, grupos)]


def ajustar(y: list[float], columnas: dict[str, list[float]], grupos: list[str]) -> Ajuste:
    nombres = list(columnas)
    yc = _centrar(y, grupos)
    x = [list(f) for f in zip(*(_centrar(columnas[n], grupos) for n in nombres))]
    k = len(nombres)
    xtx = [[sum(f[i] * f[j] for f in x) for j in range(k)] for i in range(k)]
    inversa = invertir(xtx)
    xty = [sum(f[i] * v for f, v in zip(x, yc)) for i in range(k)]
    beta = [sum(inversa[i][j] * xty[j] for j in range(k)) for i in range(k)]

    puntajes: dict[str, list[float]] = {}
    for fila, v, g in zip(x, yc, grupos):
        residuo = v - sum(a * b for a, b in zip(fila, beta))
        acumulado = puntajes.setdefault(g, [0.0] * k)
        for i in range(k):
            acumulado[i] += fila[i] * residuo
    carne = [[sum(s[i] * s[j] for s in puntajes.values()) for j in range(k)] for i in range(k)]
    g, n = len(puntajes), len(y)
    correccion = g / (g - 1) * (n - 1) / (n - k)
    varianza = producto(producto(inversa, carne), inversa)
    varianza = [[correccion * v for v in f] for f in varianza]
    return Ajuste(nombres, beta, varianza, n, g)


def efecto_marginal(ajuste: Ajuste, cola: float, fragil: str = "fragilidad",
                    interaccion: str = "interaccion") -> tuple[float, float, float]:
    """(efecto, limite inferior, limite superior) de la fragilidad dado el riesgo de cola.

    Var(b1 + b3 C) = V11 + C^2 V33 + 2 C V13.
    """
    i, j = ajuste.nombres.index(fragil), ajuste.nombres.index(interaccion)
    v = ajuste.varianza
    efecto = ajuste.beta[i] + ajuste.beta[j] * cola
    error = sqrt(v[i][i] + cola**2 * v[j][j] + 2 * cola * v[i][j])
    margen = t_critico(ajuste.grupos - 1) * error
    return efecto, efecto - margen, efecto + margen
