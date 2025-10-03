
import os
from datetime import datetime
from persona_dict import crear_paciente, validar_cedula_ecuador, validar_campos_obligatorios

ARCHIVO_PACIENTES = "pacientes.txt"
ARCHIVO_CITAS = "citas.txt"
DELIM = ";"


# Archivos

def asegurar_archivo(nombre):
    if not os.path.exists(nombre):
        with open(nombre, "w", encoding="utf-8"):
            pass

# Pacientes

def cargar_pacientes():
    asegurar_archivo(ARCHIVO_PACIENTES)
    pacientes = []
    with open(ARCHIVO_PACIENTES, "r", encoding="utf-8") as f:
        for linea in f:
            partes = linea.strip().split(DELIM)
            if len(partes) == 6:
                paciente = {
                    "id": partes[0],
                    "nombres": partes[1],
                    "apellidos": partes[2],
                    "dni": partes[3],
                    "telefono": partes[4],
                    "activo": partes[5] == "True"
                }
                pacientes.append(paciente)
    return pacientes

def guardar_pacientes(pacientes):
    asegurar_archivo(ARCHIVO_PACIENTES)
    with open(ARCHIVO_PACIENTES, "w", encoding="utf-8") as f:
        for p in pacientes:
            f.write(DELIM.join([p["id"], p["nombres"], p["apellidos"], p["dni"], p["telefono"], str(p["activo"])]) + "\n")


# Citas

def cargar_citas():
    asegurar_archivo(ARCHIVO_CITAS)
    citas = []
    with open(ARCHIVO_CITAS, "r", encoding="utf-8") as f:
        for linea in f:
            partes = linea.strip().split(DELIM)
            if len(partes) == 4:  # ahora 4 campos
                citas.append({
                    "dni": partes[0],
                    "fecha": partes[1],
                    "hora": partes[2],
                    "comentario": partes[3]
                })
    return citas

def guardar_citas(citas):
    asegurar_archivo(ARCHIVO_CITAS)
    with open(ARCHIVO_CITAS, "w", encoding="utf-8") as f:
        for c in citas:
            f.write(DELIM.join([c["dni"], c["fecha"], c["hora"], c.get("comentario", "")]) + "\n")


# Agendar cita

def agendar_cita(dni, fecha, hora):
    # Validaciones
    if not validar_cedula_ecuador(dni):
        print("Cédula incorrecta. No se puede agendar cita.")
        return False

    hora_partes = hora.split(":")
    if len(hora_partes) != 2 or not hora_partes[0].isdigit() or not hora_partes[1].isdigit():
        print("Hora inválida")
        return False

    h, m = int(hora_partes[0]), int(hora_partes[1])
    if h < 8 or h > 17:
        print("Horario no permitido (08:00 a 17:00)")
        return False

    try:
        hora_dt = datetime.strptime(hora, "%H:%M")
    except:
        print("Formato de hora incorrecto (HH:MM).")
        return False

    citas = cargar_citas()
    for c in citas:
        if c["fecha"] == fecha and c["hora"] == hora:
            print("Ya existe una cita en ese horario.")
            return False

    comentario = input("Ingrese el motivo de la cita: ").strip()
    citas.append({"dni": dni, "fecha": fecha, "hora": hora, "comentario": comentario})
    guardar_citas(citas)
    print("Cita agendada correctamente.")
    return True


# Cancelar cita

def cancelar_cita(dni, fecha, hora):
    citas = cargar_citas()
    nuevas = [c for c in citas if not (c["dni"] == dni and c["fecha"] == fecha and c["hora"] == hora)]
    if len(nuevas) == len(citas):
        print("No se encontró la cita indicada.")
        return False
    guardar_citas(nuevas)
    print("Cita cancelada correctamente.")
    return True


# Listar agenda por fecha

def listar_agenda(fecha):
    citas = cargar_citas()
    print(f"Citas para el {fecha}:")
    for c in citas:
        if c["fecha"] == fecha:
            print(f"DNI: {c['dni']} - Hora: {c['hora']} - Comentario: {c.get('comentario','')}")



# Historial de paciente

def historial_paciente(dni):
    citas = cargar_citas()
    print(f"Historial de citas del paciente {dni}:")
    for c in citas:
        if c["dni"] == dni:
            print(f"{c['fecha']} - {c['hora']} - Comentario: {c.get('comentario','')}")

