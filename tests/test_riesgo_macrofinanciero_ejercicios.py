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


def test_deuda_en_riesgo():
    gn = 1.02 * 1.03 - 1
    assert (720 / 1200, (720 - 180) / 1200) == (0.60, 0.45)
    assert 60 * 1.06 / (1 + gn) - 0.5 == pytest.approx(60.04, abs=0.005)
    assert 60 * 1.06 / (1 + gn) - 60 == pytest.approx(0.54, abs=0.005)
    assert 62.5 - 57.8 == pytest.approx(4.7)
    assert (62.7 - 57.8, 71.4 - 62.5, 71.4 - 62.7) == pytest.approx((4.9, 8.9, 8.7))
    assert (6 + 0.2 * 3, 6.6 + 0.2 * 2.4) == pytest.approx((6.6, 7.08))
    assert 60 * 0.006 / (1 + gn) == pytest.approx(0.34, abs=0.005)
    assert 100 * 3336 / 342_107 == pytest.approx(0.98, abs=0.005)
    assert 85.0 - 71.4 == pytest.approx(13.6)
    assert (3 * 0.95, -3 * (0.95 - 1)) == pytest.approx((2.85, 0.15))
    assert (58 - 0.1 * 2, 58 + 2.1 * 2, 60 + 2.1 * 3) == pytest.approx((57.8, 62.2, 66.3))


def test_refinanciamiento():
    assert 4 + 400 / 100 == 8
    assert 6000 * 0.08 == 480
    assert 1200 * 0.06 + 4800 * 0.04 == pytest.approx(264)
    assert (6360 * 0.08, 6360 * 1.08) == pytest.approx((508.8, 6868.8))
    assert 4000 - 4000 * 0.7 == pytest.approx(1200)
    assert 6000 / 9000 == pytest.approx(0.667, abs=1e-3)
    assert 6000 * 0.30 == pytest.approx(1800)
