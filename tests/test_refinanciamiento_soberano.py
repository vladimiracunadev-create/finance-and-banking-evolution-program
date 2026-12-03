"""Pruebas del motor de refinanciamiento y del pronostico sintetico de spread."""

import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apps.macrofinancial_risk_lab import datos, spread  # noqa: E402
from apps.macrofinancial_risk_lab import refinanciamiento as r  # noqa: E402

CLI = ROOT / "apps" / "macrofinancial_risk_lab" / "cli.py"


def correr(supuestos=None, instrumentos=None, **kw):
    return r.simular(instrumentos or r.cartera(6000, 1.0), supuestos or r.trayectoria(),
                     10_000, **kw)


def test_cien_puntos_base_son_un_punto_porcentual():
    assert r.tasa_nueva(4, 100) == 5
    assert r.tasa_nueva(-0.5, 200) == 1.5


def test_cuatro_anios_de_referencia():
    filas = correr()
    assert [f.tasa_nueva_pct for f in filas] == [6, 8, 10, 12]
    assert [f.interes for f in filas] == pytest.approx([360, 480, 600, 720])
    assert [f.deuda_final for f in filas] == pytest.approx([6000] * 4)
    assert r.primer_anio_inviable(filas) is None


def test_interes_financiado_con_deuda_y_capitalizado():
    esperados = [360, 508.8, 686.88, 906.6816]
    for modo in ("emision", "capitalizar"):
        filas = correr(intereses=modo)
        assert [f.interes for f in filas] == pytest.approx(esperados)
        assert filas[-1].deuda_final == pytest.approx(6000 + sum(esperados))
    assert sum(f.capitalizado for f in correr()) == 0       # solo si se pide


def test_el_cupon_antiguo_no_cambia_con_el_mercado():
    filas = correr(instrumentos=r.cartera(6000, 0.2), plazo_nuevo=10)
    assert filas[0].vence == pytest.approx(1200)
    assert filas[0].interes == pytest.approx(1200 * 0.06 + 4800 * 0.04)


@pytest.mark.parametrize("fraccion", [0.2, 0.4, 0.6, 1.0])
def test_cohortes_suman_el_total(fraccion):
    cohortes = r.cartera(6000, fraccion)
    assert sum(i.principal for i in cohortes) == pytest.approx(6000)
    assert cohortes[0].principal == pytest.approx(6000 * fraccion)


def test_instrumento_variable_sigue_la_referencia():
    bono = r.Instrumento("v", 1000, 0, 10, 2.0, variable=True)
    filas = correr([r.Supuesto(referencia_pct=3), r.Supuesto(referencia_pct=7)], [bono])
    assert [f.interes for f in filas] == pytest.approx([50, 90])


@pytest.mark.parametrize("modo", r.MODOS_INTERES)
@pytest.mark.parametrize("acceso", [0.0, 0.5, 1.0])
def test_identidad_del_saldo_sin_doble_conteo(modo, acceso):
    supuestos = r.trayectoria(acceso=acceso, contingente=300, balance_primario=-200)
    for f in correr(supuestos, intereses=modo, caja_inicial=1000):
        esperada = (f.deuda_inicial - f.quita - f.principal_pagado + f.emision
                    + f.capitalizado + f.gasto_impago)
        assert f.deuda_final == pytest.approx(esperada)
        assert f.principal_pagado <= f.vence + 1e-6
        assert f.deuda_final >= -1e-6 and f.caja >= -1e-6
        assert f.interes_pagado + f.capitalizado <= f.interes + 1e-6


def test_saldo_calculado_a_mano_con_acceso_parcial():
    f = correr(r.trayectoria(acceso=0.7), caja_inicial=2000)[0]
    assert (f.emision_pedida, f.emision) == pytest.approx((4000, 2800))
    assert f.faltante == pytest.approx(1200)
    assert f.deuda_final == pytest.approx(6000 - 4800 + 2800)
    assert f.interes == pytest.approx(2800 * 0.06 + 1200 * 0.04)
    assert f.estado == "impago"


def test_mercado_cerrado_es_impago_y_la_deuda_no_desaparece():
    filas = correr(r.trayectoria(acceso=0.0))
    assert r.primer_anio_inviable(filas) == 1
    assert [f.emision for f in filas] == [0] * 4
    assert [f.deuda_final for f in filas] == pytest.approx([6000] * 4)


def test_umbral_de_spread_y_cierre_posterior_al_impago():
    filas = correr(spread_maximo_pb=500)
    assert r.primer_anio_inviable(filas) == 3
    assert filas[3].emision == 0


def test_restriccion_de_liquidez_con_intereses_en_caja():
    f = correr(r.trayectoria(balance_primario=100), intereses="caja")[0]
    assert f.interes_pagado == pytest.approx(100)
    assert f.faltante == pytest.approx(260)
    assert f.deuda_final == pytest.approx(6260)


def test_deficit_contingente_y_perdida_de_activos():
    assert correr(r.trayectoria(balance_primario=-300))[0].deuda_final == pytest.approx(6300)
    assert correr(r.trayectoria(contingente=500))[0].deuda_final == pytest.approx(6500)
    con = correr(caja_inicial=1000)[0]
    sin = correr(r.trayectoria(perdida_activos=1000), caja_inicial=1000)[0]
    assert sin.emision == pytest.approx(con.emision + 1000)


def test_reestructuracion_explicita():
    filas = correr(spread_maximo_pb=500,
                   reestructuracion=r.Reestructuracion(3, 0.30, 10, 5.0))
    assert filas[2].quita == pytest.approx(1800)
    assert filas[2].deuda_final == pytest.approx(4200)
    assert filas[2].interes == pytest.approx(210)
    assert filas[2].estado == "reestructurado"


@pytest.mark.parametrize("g", [-2, -5, -10])
def test_crecimiento_negativo_sube_la_razon_sin_mover_el_saldo(g):
    f = correr(r.trayectoria(crecimiento_real_pct=g))[0]
    assert f.deuda_final == pytest.approx(6000)
    assert f.pib == pytest.approx(10_000 * (1 + g / 100))
    assert f.deuda_pib_pct == pytest.approx(100 * 6000 / f.pib)


@pytest.mark.parametrize("g", [-100, -150])
def test_pib_nulo_es_dominio_invalido(g):
    with pytest.raises(ValueError, match="no esta definida"):
        correr(r.trayectoria(crecimiento_real_pct=g))


def test_datos_faltantes_monedas_y_fechas():
    for malo in (lambda: r.Supuesto(spread_pb=float("nan")),
                 lambda: r.Supuesto(acceso=1.2),
                 lambda: r.Instrumento("x", 10, 0, 1, 4, moneda="EUR"),
                 lambda: r.Instrumento("x", 10, 3, 3, 4),
                 lambda: r.Instrumento("x", -1, 0, 1, 4),
                 lambda: r.cartera(6000, 0),
                 lambda: correr(intereses="otro"),
                 lambda: r.simular([], r.trayectoria(), 0),
                 lambda: correr(instrumentos=[r.Instrumento("x", 1, -2, 0, 4)])):
        with pytest.raises(ValueError):
            malo()
    with pytest.raises(TypeError):
        r.Supuesto(spread_pb=None)


def test_la_regla_de_spread_solo_mira_el_cierre_anterior():
    regla = r.Retroalimentacion(pb_por_punto_deuda=10, pb_por_punto_contraccion=20)
    base = r.trayectoria(spreads=(200, 200), crecimiento_real_pct=-5)
    filas = correr(base, regla=regla)
    assert filas[0].spread_pb == pytest.approx(200)              # deuda inicial 60
    esperado = 200 + 10 * (filas[0].deuda_pib_pct - 60) + 20 * 5
    assert filas[1].spread_pb == pytest.approx(esperado)
    otro = correr([base[0], r.Supuesto(spread_pb=200, crecimiento_real_pct=9)], regla=regla)
    assert otro[1].spread_pb == pytest.approx(filas[1].spread_pb)


def test_pronostico_de_spread_sin_fuga_temporal():
    filas = datos.cargar()
    alterado = [{**f, "spread_soberano_pb": 9999.0, "deuda_publica_pib_pct": 999.0}
                if spread.periodo(f) > 24 else f for f in filas]
    assert spread.ajustar(filas, hasta=24) == spread.ajustar(alterado, hasta=24)
    assert "crecimiento_siguiente_pct" not in spread.VARIABLES
    v = spread.validar(filas)
    assert v["pronosticos"] == 128
    assert v["error_modelo_pb"] > 0 and v["error_sin_cambio_pb"] > 0


def test_cli_acepta_usd_y_rotula_el_informe(tmp_path):
    salida = tmp_path / "r.md"
    subprocess.run([sys.executable, str(CLI), "refinanciar", "--unidad", "usd",
                    "--deuda", "6000000000", "--pib", "10000000000",
                    "--spreads", "200,400,600,800", "--salida", str(salida)],
                   check=True, capture_output=True)
    texto = salida.read_text(encoding="utf-8")
    for esperado in ("escenario supuesto", "resultado contable", "prediccion calibrada",
                     "360.0", "720.0"):
        assert esperado in texto
    mal = subprocess.run([sys.executable, str(CLI), "refinanciar", "--crecimiento=-100"],
                         capture_output=True, text=True)
    assert mal.returncode == 2 and "no esta definida" in mal.stderr


def test_no_regresion_de_los_laboratorios_anteriores():
    from apps.macrofinancial_risk_lab import analisis, dar, deuda, escenarios

    evs = escenarios.evaluar(analisis.estimar(filas := datos.cargar()), 20_000)
    assert len(filas) == 320
    assert [round(e.gar5, 2) for e in evs] == [0.97, -1.27, -3.52]
    assert [round(100 * e.sistema.cuantil, 2) for e in evs] == [11.25, 27.50, 58.50]
    assert [round(q[0.95], 1) for _, q in dar.condicionales(deuda.cargar())] == [62.5, 67.0, 71.4]
