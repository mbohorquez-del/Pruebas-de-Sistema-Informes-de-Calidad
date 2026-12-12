
import pytest
from eco_pay import procesar_pago

def test_verificacion_parametros():
    res = procesar_pago(100.0, "CTA-001-TEST", "CODIGO_ECO2026")
    assert res["cuenta"] == "CTA-001-TEST"

def test_verificacion_codigo_vacio():
    with pytest.raises(ValueError):
        procesar_pago(50.0, "CTA-001", "")
