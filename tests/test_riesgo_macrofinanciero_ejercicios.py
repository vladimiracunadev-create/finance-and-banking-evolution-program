"""Recalcula las soluciones de docs/ejercicios-riesgo-macrofinanciero.md."""

from math import comb, exp, log
from statistics import NormalDist

import pytest

N = NormalDist()


def test_hogar_y_distancia():
    assert 850 - 360 - 600 == -110
    assert (120 - (60 + 0.5 * 40)) / (120 * 0.10) == pytest.approx(3.33, abs=0.01)


def test_mercado():
    assert 0.02 / 0.60 == pytest.approx(0.0333, abs=1e-4)
    assert 10_000_000 * 0.025 == 250_000
    assert 60_000 * 4 * 0.0139 == pytest.approx(3336)


def test_merton():
    d2 = (log(1.2) + 0.025) / 0.10
    assert d2 == pytest.approx(2.07, abs=0.01)
    assert N.cdf(-d2) == pytest.approx(0.0191, abs=2e-4)


def test_deuda():
    carga = 0.04 / 1.02 * 60
    assert carga - 0.5 == pytest.approx(1.85, abs=0.01)
    assert carga == pytest.approx(2.35, abs=0.01)
    assert carga - 0.5 + 4 == pytest.approx(5.85, abs=0.01)


def test_sistema_y_cuantiles():
    assert (500 * 0.02 + 300 * 0.04 + 200 * 0.10) * 0.45 / 1000 == pytest.approx(0.0189)
    assert 2.5 + N.inv_cdf(0.05) * 2 == pytest.approx(-0.79, abs=0.01)
    assert 0.97 - 1.50 * 1.5 == pytest.approx(-1.28)


def test_coeficientes():
    assert 1.1**0.099 - 1 == pytest.approx(0.0095, abs=1e-4)
    assert exp(0.064) - 1 == pytest.approx(0.066, abs=1e-3)
    assert 17.2 + 1.08 * 1 == pytest.approx(18.28)


def test_backtest_y_prueba_inversa():
    menos_de_cinco = sum(comb(40, k) * 0.05**k * 0.95 ** (40 - k) for k in range(5))
    assert 1 - menos_de_cinco == pytest.approx(0.048, abs=1e-3)
    assert (42_740 - 0.1134 * 264_100) / (60_000 * 4) * 10_000 == pytest.approx(533, abs=1)
