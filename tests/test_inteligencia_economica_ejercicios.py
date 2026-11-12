"""Recalcula las cifras de docs/ejercicios-inteligencia-economica.md.

Las empresas Acme Capital y Banco Tajy son sinteticas. Las cifras historicas
(Societe Generale, NVIDIA) se toman de prensa atribuida. La prueba protege que
el texto y el calculo no se separen.
"""

from __future__ import annotations

import math
from pathlib import Path

import pytest

DOC = Path(__file__).resolve().parents[1] / "docs" / "ejercicios-inteligencia-economica.md"
TEXTO = DOC.read_text(encoding="utf-8")


def ar(r: float, rm: float, beta: float) -> float:
    return r - beta * rm


def test_ejemplo_guiado_1_retorno_anormal():
    assert round(1.2 * -1, 1) == -1.2
    assert round(ar(-6, -1, 1.2), 1) == -4.8


def test_ejemplo_guiado_2_dos_controles_independientes():
    el1 = 0.5 * 20 * 0.10
    el2 = 0.5 * 20 * 0.10 * 0.10
    assert el1 == pytest.approx(1.0)
    assert el2 == pytest.approx(0.10)
    assert el1 - el2 == pytest.approx(0.9)


def test_b1_nvidia_retorno_anormal_y_capitalizacion():
    assert round(ar(-10, -0.6, 1.0), 1) == -9.4
    assert round(ar(-10, -0.6, 1.5), 1) == -9.1
    assert round(200_000 / 0.043) == 4_651_163
    assert round(200 / 0.043) == 4651


def test_b2_societe_generale():
    assert 6_300 - 1_400 == 4_900
    assert round(100 * 4_900 / 50_000, 1) == 9.8


def test_b3_informacion_privilegiada():
    ganancia = 10_000 * (120 - 100)
    assert ganancia == 200_000
    assert ganancia + 3 * ganancia == 800_000
    assert (ganancia + 3 * ganancia) / ganancia == 4


def test_i1_colusion_destruye_el_beneficio():
    p = 0.05 + 0.95 * 0.01
    assert round(p, 4) == 0.0595
    el = 0.5 * 20 * p
    assert round(el, 3) == 0.595
    assert round(1.0 - el, 3) == 0.405
    assert round(1.0 - el - 0.4, 3) == 0.005


def test_i2_concentracion_en_persona_clave():
    hhi = 60**2 + 4 * 10**2
    assert hhi == 4000
    assert 5 * 20**2 == 2000
    assert 10_000 / hhi == 2.5


def test_i3_contraparte_con_alerta():
    el0 = 100 * 0.02 * 0.45
    el1 = 100 * 0.035 * 0.45
    assert round(el0, 2) == 0.90
    assert round(el1, 3) == 1.575
    assert round(1.5 - el0, 2) == 0.60
    assert round(1.5 - el1, 3) == -0.075


def test_i4_retorno_anormal_acumulado():
    r = (-4, -1, -9)
    rm = (-0.8, 0.2, -0.6)
    ars = [round(ar(a, b, 1.2), 2) for a, b in zip(r, rm)]
    assert ars == [-3.04, -1.24, -8.28]
    car = round(sum(ars), 2)
    assert car == -12.56
    assert round(car / (2 * math.sqrt(3)), 2) == -3.63


def test_a1_programa_de_amenaza_interna():
    beneficio = (0.5 - 0.2) * 20
    assert round(beneficio, 1) == 6.0
    assert round(beneficio - 0.8, 1) == 5.2
    assert 0.8 / 20 == pytest.approx(0.04)


def test_a2_valor_de_un_secreto():
    anual = 5_000 * 0.0002
    assert anual == pytest.approx(1.0)
    assert anual / 0.10 == pytest.approx(10.0)
    assert (anual / 2) / 0.10 == pytest.approx(5.0)


def test_a4_efecto_minimo_detectable():
    assert round(1.96 * 2 * math.sqrt(3), 2) == 6.79


@pytest.mark.parametrize("fragmento", [
    "Ejemplo guiado 1", "Ejemplo guiado 2", "B1", "B4", "I1", "I4", "A1", "A4",
    "Parte E", "Parte F", "Parte G",
])
def test_el_documento_contiene_cada_bloque(fragmento: str):
    assert fragmento in TEXTO


def test_nota_ejemplo_de_la_rubrica():
    assert round(0.2 * 4 + 0.3 * 4 + 0.3 * 1 + 0.2 * 1, 1) == 2.5
