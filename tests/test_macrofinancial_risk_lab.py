"""Pruebas del laboratorio de riesgo macrofinanciero.

Las pruebas `documenta_el_problema` fijan una trampa conceptual y deben pasar.
"""

import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apps.macrofinancial_risk_lab import (  # noqa: E402
    algebra, analisis, conjunta, cuantiles, datos, escenarios, informe, merton, panel,
)


@pytest.fixture(scope="module")
def filas():
    return datos.cargar()


@pytest.fixture(scope="module")
def resultado(filas):
    return analisis.estimar(filas)


def test_merton_recupera_la_estructura_conocida():
    capital, vol = merton.capital_implicito(120, 100, 0.03, 0.10)
    e = merton.resolver(capital, vol, 100, 0.03)
    assert e.activos == pytest.approx(120, rel=1e-6)
    assert e.volatilidad_activos == pytest.approx(0.10, rel=1e-6)


def test_merton_mas_deuda_mas_probabilidad():
    assert merton.resolver(12, 0.4, 150, 0.04).probabilidad > 0
    assert merton.distancia_incumplimiento(120, 110, 0.03, 0.1) < \
        merton.distancia_incumplimiento(120, 90, 0.03, 0.1)


def test_merton_rechaza_entradas_no_positivas():
    with pytest.raises(ValueError):
        merton.resolver(0, 0.4, 100, 0.04)


def test_distancia_kmv_del_ejercicio():
    assert merton.distancia_kmv(120, 0.10, 60, 40) == pytest.approx(3.3333, abs=1e-4)


def _bancos():
    return [conjunta.Banco(str(i), 100, 0.02, 0.5) for i in range(5)]


def test_documenta_el_problema_la_media_no_ve_la_correlacion():
    sin = conjunta.simular(_bancos(), 0.0)
    con = conjunta.simular(_bancos(), 0.6)
    assert sin.esperada == pytest.approx(con.esperada, abs=0.001)
    assert con.prob_dos_o_mas > 3 * sin.prob_dos_o_mas
    assert conjunta.perdida_esperada(_bancos()) == pytest.approx(0.01)


def test_regresion_cuantilica_contra_busqueda_exhaustiva():
    x = [[1.0, i / 10] for i in range(30)]
    y = [1 + 2 * f[1] + ((i * 7) % 11 - 5) / 3 for i, f in enumerate(x)]
    mejor = float("inf")
    for i in range(30):
        for j in range(i + 1, 30):
            beta = algebra.resolver_sistema([x[i], x[j]], [y[i], y[j]])
            mejor = min(mejor, cuantiles.perdida_total(x, y, beta, 0.1))
    obtenido = cuantiles.perdida_total(x, y, cuantiles.regresion_cuantilica(x, y, 0.1), 0.1)
    assert obtenido <= mejor * 1.01


def test_matriz_singular_se_rechaza():
    with pytest.raises(ValueError):
        algebra.invertir([[1.0, 2.0], [2.0, 4.0]])


def test_dataset_es_reproducible(filas, tmp_path):
    nuevo = datos.escribir(tmp_path / "panel.csv")
    assert nuevo.read_bytes() == datos.RUTA.read_bytes().replace(b"\r\n", b"\n")
    assert len(filas) == 320


def test_gar_empeora_con_condiciones_financieras(resultado):
    assert resultado.beta_gar[1] < 0
    assert 0.02 < resultado.excedencia < 0.08


def test_panel_recupera_los_signos_del_generador(resultado):
    a = resultado.ajuste
    assert a.coef("fragilidad") == pytest.approx(datos.BETA_FRAGILIDAD, abs=3 * a.error("fragilidad"))
    assert a.coef("cola") > 0


def test_documenta_el_problema_interaccion_no_concluyente(filas, resultado):
    """El efecto marginal es positivo y la interaccion no se distingue de cero."""
    inferior, superior = analisis.bootstrap_paises(filas, repeticiones=60)
    assert inferior < datos.BETA_INTERACCION < superior
    efecto, bajo, alto = panel.efecto_marginal(resultado.ajuste, 1.0)
    assert bajo < efecto < alto


def test_escenarios_ordenados_y_coherentes(resultado):
    normal, adverso, extremo = escenarios.evaluar(resultado, simulaciones=4000)
    assert normal.gar5 > adverso.gar5 > extremo.gar5
    assert normal.spread_cambio_pb == 0 < adverso.spread_cambio_pb < extremo.spread_cambio_pb
    assert normal.cet1 > adverso.cet1 > extremo.cet1
    assert normal.sistema.cuantil <= adverso.sistema.cuantil <= extremo.sistema.cuantil


def test_banco_austral_respeta_la_clase_original():
    capital, apr = escenarios.AUSTRAL["adverso"]
    assert capital / apr == pytest.approx(0.0899, abs=0.0001)
    capital, apr = escenarios.CON_ACCIONES
    assert capital / apr == pytest.approx(0.1618, abs=0.0001)
    assert escenarios.spread_de_quiebre(capital, apr) == pytest.approx(533, abs=1)


def test_informe_declara_sus_limites(filas):
    texto = informe.generar(filas, simulaciones=2000, repeticiones=20)
    assert "SINTETICOS" in texto and "no causalidad" in texto
    assert texto == informe.generar(filas, simulaciones=2000, repeticiones=20)


def test_cli(tmp_path):
    cli = ROOT / "apps" / "macrofinancial_risk_lab" / "cli.py"
    salida = subprocess.run([sys.executable, str(cli), "merton", "--capital", "12", "--vol", "0.4",
                             "--deuda", "100"], capture_output=True, text=True, check=True).stdout
    assert "PD neutral al riesgo" in salida
