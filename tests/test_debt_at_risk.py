"""Pruebas de software del laboratorio de deuda en riesgo.

Aprobarlas no valida empiricamente el modelo del FMI ni este sobre datos reales.
"""

import subprocess
import sys
from math import isfinite
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apps.macrofinancial_risk_lab import dar, deuda  # noqa: E402

CLI = ROOT / "apps" / "macrofinancial_risk_lab" / "cli.py"


@pytest.fixture(scope="module")
def filas():
    return deuda.cargar()


def test_identidad_calculada_a_mano():
    nominal = 1.02 * 1.03 - 1
    assert deuda.crecimiento_nominal(2, 3) == pytest.approx(100 * nominal)
    assert deuda.siguiente(60, 6, 2, 3, 0.5) == pytest.approx(60 * 1.06 / (1 + nominal) - 0.5)


def test_signos_de_la_identidad():
    base = deuda.siguiente(60, 6, 2, 3, 0)
    assert deuda.siguiente(60, 8, 2, 3, 0) > base
    assert deuda.siguiente(60, 6, 4, 3, 0) < base
    assert deuda.siguiente(60, 6, 2, 3, 1) == pytest.approx(base - 1)
    assert deuda.siguiente(60, 6, 2, 3, 0, 4) == pytest.approx(base + 4)


def test_primario_estabilizador():
    pb = deuda.balance_que_estabiliza(60, 6, 2, 3)
    assert deuda.siguiente(60, 6, 2, 3, pb) == pytest.approx(60)


def test_casos_limite():
    assert deuda.siguiente(60, -1, 2, 3, 0) < 60          # tasa negativa
    assert deuda.siguiente(60, 6, -5, 1, 0) > 60          # contraccion
    assert deuda.siguiente(250, 6, 2, 3, 0) > 250         # deuda elevada
    assert deuda.deuda_neta(60, 75) == -15                # acreedor neto
    for mala in ((None, 6, 2, 3, 0), (60, float("nan"), 2, 3, 0), (-1, 6, 2, 3, 0),
                 (60, 6, -100, 0, 0)):
        with pytest.raises(ValueError):
            deuda.siguiente(*mala)
    with pytest.raises(ValueError):
        deuda.tasa_efectiva(6, 8, 1.5)


def test_valor_ausente_en_el_archivo(tmp_path):
    ruta = tmp_path / "d.csv"
    ruta.write_text(",".join(deuda.COLUMNAS) + "\nA-01,PAIS_A,1,0,3,4,6,0,0,\n", encoding="utf-8")
    with pytest.raises(ValueError, match="ausente"):
        deuda.cargar(ruta)


def test_panel_reproducible_y_versionado(tmp_path):
    assert deuda.generar() == deuda.generar()
    assert deuda.generar(1) != deuda.generar()
    nuevo = deuda.escribir(tmp_path / "d.csv")
    assert nuevo.read_bytes() == deuda.RUTA.read_bytes().replace(b"\r\n", b"\n")


def test_el_panel_cumple_la_identidad(filas):
    previa = {}
    for f in filas:
        if f["pais"] in previa:
            esperada = deuda.siguiente(
                previa[f["pais"]], f["tasa_implicita_pct"], f["crecimiento_real_pct"],
                f["inflacion_pct"], f["balance_primario_pib_pct"],
                f["ajuste_stock_flujo_pib_pct"])
            assert f["deuda_bruta_pib_pct"] == pytest.approx(esperada, abs=0.001)
        previa[f["pais"]] = f["deuda_bruta_pib_pct"]


@pytest.mark.parametrize("horizonte", [1, 2, 3, 4, 5])
def test_cuantiles_monotonos_en_todos_los_estados(filas, horizonte):
    modelo = dar.ajustar(filas, horizonte)
    for f in filas:
        valores = list(modelo.predecir(f, f["pais"]).values())
        assert valores == sorted(valores)
        assert all(map(isfinite, valores))


def test_dar_y_brecha_son_cosas_distintas(filas):
    for _, q in dar.condicionales(filas):
        assert dar.riesgo_al_alza(q) == pytest.approx(q[0.95] - q[0.50])
        assert dar.riesgo_a_la_baja(q) == pytest.approx(q[0.50] - q[0.05])
        assert q[0.95] > dar.riesgo_al_alza(q)


def test_no_usa_datos_futuros(filas):
    alterado = [{**f, "deuda_bruta_pib_pct": f["deuda_bruta_pib_pct"] + 500}
                if f["anio_indice"] > 25 else f for f in filas]
    assert dar.ajustar(filas, 3, hasta=25) == dar.ajustar(alterado, 3, hasta=25)
    assert all(f["anio_indice"] + 3 <= 25 for f, _ in dar.pares(filas, 3, hasta=25))
    assert dar.ajustar(filas, 3) != dar.ajustar(alterado, 3)


def test_errores_de_estimacion(filas):
    with pytest.raises(ValueError):
        dar.ajustar(filas, 0)
    with pytest.raises(ValueError):
        dar.ajustar(filas, 3, hasta=4)
    roto = [{**f, "condiciones_financieras": float("nan")} for f in filas]
    with pytest.raises(ValueError):
        dar.ajustar(roto)


def test_validacion_fuera_de_muestra(filas):
    r = dar.validar(filas)
    assert r["pronosticos"] == 180
    assert 0 <= r["excedencia_p95"] <= 1


def test_escenarios_ordenados_y_sensibilidad():
    finales = [dar.trayectoria(e)[-1] for e in dar.ESCENARIOS]
    assert finales == sorted(finales)
    assert all(diferencia > 0 for _, _, diferencia in dar.sensibilidad())


def test_informe_y_cli(tmp_path):
    salida = tmp_path / "dar.md"
    subprocess.run([sys.executable, str(CLI), "dar", "--salida", str(salida)], check=True,
                   capture_output=True)
    texto = salida.read_text(encoding="utf-8")
    for esperado in ("SINTETICOS", "DaR (P95)", "Riesgo al alza", "Banco Austral", "Limitaciones"):
        assert esperado in texto
    r = subprocess.run([sys.executable, str(CLI), "deuda", "--deuda", "60", "--tasa", "6",
                        "--crecimiento", "2", "--inflacion", "3", "--primario", "0.5"],
                       check=True, capture_output=True, text=True)
    assert "60.04" in r.stdout
