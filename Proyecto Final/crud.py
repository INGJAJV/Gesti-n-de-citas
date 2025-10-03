from fichero import cargar_pacientes, guardar_pacientes
from persona_dict import crear_paciente, validar_cedula_ecuador, validar_campos_obligatorios


# Listar

def listar():
    return cargar_pacientes()


# Crear

def crear(nombres, apellidos, dni, telefono):
    nuevo = crear_paciente(nombres, apellidos, dni, telefono)

    if not validar_campos_obligatorios(nuevo):
        print("Error: Complete todos los campos obligatorios.")
        return False
    if not validar_cedula_ecuador(dni):
        print("Error: Cédula incorrecta.")
        return False

    pacientes = listar()
    for p in pacientes:
        if p["dni"] == dni:
            print("Error: Ya existe un paciente con esa cédula.")
            return False

    pacientes.append(nuevo)
    guardar_pacientes(pacientes)
    print("Paciente creado correctamente.")
    return True


# Actualizar

def actualizar(dni, nombres=None, apellidos=None, telefono=None):
    pacientes = listar()
    for p in pacientes:
        if p["dni"] == dni:
            if nombres: p["nombres"] = nombres
            if apellidos: p["apellidos"] = apellidos
            if telefono: p["telefono"] = telefono
            guardar_pacientes(pacientes)
            print("Paciente actualizado correctamente.")
            return True
    print("Paciente no encontrado.")
    return False


# Eliminar

def eliminar(dni: str):
    pacientes = listar()  # ⬅️ cargamos la lista desde el fichero
    for i, p in enumerate(pacientes):
        if p["dni"] == dni:
            pacientes.pop(i)
            guardar_pacientes(pacientes)  # ⬅️ guardamos la lista actualizada
            print("Paciente eliminado.")
            return True
    print("No se encontró el paciente.")
    return False


# Buscar por cédula

def buscar_por_cedula(dni):
    pacientes = listar()
    for p in pacientes:
        if p["dni"] == dni:
            return p
    return None


# Buscar por apellido

def buscar_por_apellido(apellido):
    pacientes = listar()
    resultados = [p for p in pacientes if p["apellidos"].lower() == apellido.lower()]
    return resultados