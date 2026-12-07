"""Recalcula las soluciones de docs/ejercicios-finanzas-conductuales.md."""

import random
from statistics import mean, median, stdev

import pytest


def test_perspectivas():
    valor = 0.5 * 120**0.88 - 0.5 * 2.25 * 100**0.88
    assert valor == pytest.approx(-31.0, abs=0.1)
    assert 100 * 2.25 ** (1 / 0.88) == pytest.approx(251, abs=1)


def test_rendimiento_y_caida():
    precios = [100, 180, 360, 90, 135]
    retornos = [b / a - 1 for a, b in zip(precios, precios[1:])]
    assert mean(retornos) == pytest.approx(0.3875)
    assert (precios[-1] / precios[0]) ** 0.25 - 1 == pytest.approx(0.078, abs=1e-3)
    assert stdev(retornos) == pytest.approx(0.786, abs=1e-3)
    caida = max(1 - p / max(precios[: i + 1]) for i, p in enumerate(precios))
    assert caida == 0.75
    assert 1 / (1 - caida) - 1 == 3
    invertido = 100 + 10 * 360
    assert 11 * 90 / invertido - 1 == pytest.approx(-0.732, abs=1e-3)


def test_supervivencia_y_racha():
    poblacion = [2.0] * 10 + [-0.8] * 90
    assert mean(poblacion) == pytest.approx(-0.52)
    assert median(poblacion) == -0.8
    assert 1 - (1 - 1 / 1024) ** 1000 == pytest.approx(0.624, abs=1e-3)
    assert (50 - 20) / (75 - 20) == pytest.approx(0.545, abs=1e-3)


def test_cascada_exacta_y_simulada():
    q = 0.7
    exacta = (1 - q) ** 2 / (q**2 + (1 - q) ** 2)
    assert exacta == pytest.approx(0.155, abs=1e-3)

    azar = random.Random(7)

    def cascada_incorrecta() -> bool:
        while True:
            a, b = azar.random() < q, azar.random() < q
            if a == b:
                return not a

    simulada = mean(cascada_incorrecta() for _ in range(100_000))
    assert simulada == pytest.approx(exacta, abs=0.005)


def test_liquidez_y_concentracion():
    k = 1_000 * 100_000
    assert 100_000 - k / 1_500 == pytest.approx(33_333, abs=1)
    assert 40**2 + 20**2 + 10**2 + 300 * 0.1**2 == pytest.approx(2_103)
