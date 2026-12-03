"""Modelo estructural de Merton (1974): aproximacion educativa.

El capital de una entidad se lee como una opcion de compra sobre sus activos con
precio de ejercicio igual a la deuda. Es una simplificacion fuerte: deuda unica
con un solo vencimiento, volatilidad constante y activos lognormales.
"""

from __future__ import annotations

from dataclasses import dataclass
from math import exp, log, sqrt
from statistics import NormalDist

_N = NormalDist()


@dataclass(frozen=True)
class Estructura:
    activos: float
    volatilidad_activos: float
    distancia: float
    probabilidad: float


def _d1_d2(v: float, deuda: float, r: float, sigma: float, t: float) -> tuple[float, float]:
    d1 = (log(v / deuda) + (r + sigma**2 / 2) * t) / (sigma * sqrt(t))
    return d1, d1 - sigma * sqrt(t)


def capital_implicito(v: float, deuda: float, r: float, sigma: float, t: float = 1.0) -> tuple[float, float]:
    """Devuelve valor y volatilidad del capital que implican V y sigma_V."""
    d1, d2 = _d1_d2(v, deuda, r, sigma, t)
    capital = v * _N.cdf(d1) - deuda * exp(-r * t) * _N.cdf(d2)
    return capital, _N.cdf(d1) * sigma * v / capital


def distancia_incumplimiento(v: float, deuda: float, mu: float, sigma: float, t: float = 1.0) -> float:
    """Numero de desviaciones entre el activo esperado y la deuda."""
    return _d1_d2(v, deuda, mu, sigma, t)[1]


def resolver(capital: float, vol_capital: float, deuda: float, r: float, t: float = 1.0,
             tolerancia: float = 1e-10, iteraciones: int = 500) -> Estructura:
    """Recupera V y sigma_V (no observables) a partir del capital observado.

    Itera las dos ecuaciones: E = V N(d1) - D e^(-rT) N(d2) y
    sigma_E E = N(d1) sigma_V V. La probabilidad es neutral al riesgo N(-d2):
    no es una frecuencia historica de quiebra.
    """
    if min(capital, vol_capital, deuda, t) <= 0:
        raise ValueError("capital, volatilidad, deuda y plazo deben ser positivos")
    descuento = deuda * exp(-r * t)
    v = capital + descuento
    sigma = vol_capital * capital / v
    for _ in range(iteraciones):
        d1, d2 = _d1_d2(v, deuda, r, sigma, t)
        nuevo_v = (capital + descuento * _N.cdf(d2)) / _N.cdf(d1)
        nueva_sigma = vol_capital * capital / (_N.cdf(d1) * nuevo_v)
        if abs(nuevo_v - v) < tolerancia * v and abs(nueva_sigma - sigma) < tolerancia:
            d2 = distancia_incumplimiento(nuevo_v, deuda, r, nueva_sigma, t)
            return Estructura(nuevo_v, nueva_sigma, d2, _N.cdf(-d2))
        v, sigma = nuevo_v, nueva_sigma
    raise RuntimeError("la iteracion de Merton no convergio")


def distancia_kmv(v: float, sigma: float, deuda_corta: float, deuda_larga: float) -> float:
    """Version simplificada de KMV: punto de incumplimiento = corta + 0,5 larga.

    No reproduce el producto comercial: la correspondencia entre distancia y
    frecuencia de incumplimiento de KMV procede de una base propietaria.
    """
    punto = deuda_corta + 0.5 * deuda_larga
    return (v - punto) / (v * sigma)
