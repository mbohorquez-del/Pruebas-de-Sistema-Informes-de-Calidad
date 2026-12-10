"""Módulo principal del microservicio de pagos ECO-Pay."""

import re
from typing import Any, Dict


def _validar_cuenta(cuenta: Any, nombre_campo: str) -> str:
    """Valida que una cuenta sea una cadena no vacía y con formato seguro."""
    if not isinstance(cuenta, str) or not cuenta.strip():
        raise ValueError(f"La {nombre_campo} no puede estar vacía.")

    cuenta_limpia = cuenta.strip()
    # Permite únicamente caracteres alfanuméricos, guiones y guiones bajos
    if not re.fullmatch(r"[A-Za-z0-9_-]{3,40}", cuenta_limpia):
        raise ValueError(
            f"La {nombre_campo} contiene caracteres inválidos o longitud incorrecta."
        )
    return cuenta_limpia


def procesar_pago(monto: float, cuenta_origen: str, cuenta_destino: str) -> Dict[str, Any]:
    """
    Procesa y valida una transacción de pago entre dos cuentas.

    Parámetros:
        monto (float): Valor numérico estrictamente mayor que cero.
        cuenta_origen (str): Identificador de la cuenta que envía los fondos.
        cuenta_destino (str): Identificador de la cuenta que recibe los fondos.

    Retorna:
        dict: Resumen estructurado de la transacción aprobada.

    Excepciones:
        ValueError: Si el monto es menor o igual a 0, no es numérico o las cuentas son inválidas.
    """
    if isinstance(monto, bool) or not isinstance(monto, (int, float)):
        raise ValueError("El monto debe ser un valor numérico válido.")

    if monto <= 0:
        raise ValueError("El monto debe ser mayor que cero (monto > 0).")

    origen = _validar_cuenta(cuenta_origen, "cuenta de origen")
    destino = _validar_cuenta(cuenta_destino, "cuenta de destino")

    if origen == destino:
        raise ValueError("La cuenta de origen y la cuenta de destino no pueden ser iguales.")

    monto_redondeado = round(float(monto), 2)

    return {
        "estado": "APROBADO",
        "servicio": "ECO-Pay",
        "monto": monto_redondeado,
        "cuenta_origen": origen,
        "cuenta_destino": destino,
        "mensaje": f"Pago de ${monto_redondeado:.2f} procesado de {origen} hacia {destino}.",
    }