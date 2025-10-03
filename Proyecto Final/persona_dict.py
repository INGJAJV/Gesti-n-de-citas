
import random

PERSONA_KEYS = ["id","nombres","apellidos","dni","telefono","activo"]

def generar_id():
    """Genera un ID único de 6 dígitos"""
    return str(random.randint(100000, 999999))

def crear_paciente(nombres, apellidos, dni, telefono):
    paciente = {
        "id": generar_id(),
        "nombres": nombres.strip(),
        "apellidos": apellidos.strip(),
        "dni": dni.strip(),
        "telefono": telefono.strip(),
        "activo": True
    }
    return paciente

def validar_cedula_ecuador(cedula: str) -> bool:
    """Valida una cédula ecuatoriana básica"""
    if len(cedula) != 10 or not cedula.isdigit():
        return False
    provincia = int(cedula[:2])
    if provincia < 1 or provincia > 24:
        return False
    coef = [2,1,2,1,2,1,2,1,2]
    total = 0
    for i in range(9):
        val = int(cedula[i]) * coef[i]
        if val >= 10:
            val -= 9
        total += val
    verificador = 10 - (total % 10)
    if verificador == 10:
        verificador = 0
    return verificador == int(cedula[9])

def validar_campos_obligatorios(paciente: dict) -> bool:
    """Valida que los campos esenciales no estén vacíos"""
    for campo in ["nombres","apellidos","dni","telefono"]:
        if not paciente.get(campo):
            return False
    return True
