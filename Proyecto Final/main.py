
import crud
from fichero import agendar_cita, cancelar_cita, listar_agenda, historial_paciente
from persona_dict import validar_cedula_ecuador

def pedir_campos(nombre_campo: str, obligatorio: bool = True):
    while True:
        valor = input(f"Ingresar {nombre_campo}: ").strip()
        if valor == "" and obligatorio:
            print("Este campo es obligatorio, intente nuevamente")
            continue
        return valor

def menu():
    while True:
        print("\n--- GESTIÓN DE PACIENTES Y CITAS ---")
        print("1 - Listar pacientes")
        print("2 - Crear paciente")
        print("3 - Actualizar paciente")
        print("4 - Eliminar paciente")
        print("5 - Buscar paciente por cédula")
        print("6 - Buscar paciente por apellido")
        print("7 - Agendar cita")
        print("8 - Cancelar cita")
        print("9 - Listar agenda por fecha")
        print("10 - Historial de un paciente")
        print("0 - Salir")

        opcion = input("Ingrese opción: ").strip()

        match opcion:
            case "1":
                pacientes = crud.listar(); [print(p) for p in pacientes]
            case "2":
                nombres = pedir_campos("nombre"); apellidos = pedir_campos("apellidos")
                dni = pedir_campos("cédula"); telefono = pedir_campos("teléfono")
                crud.crear(nombres, apellidos, dni, telefono)
            case "3":
                dni = pedir_campos("cédula del paciente a actualizar") ; nombres = pedir_campos("nuevo nombre", obligatorio=False)
                apellidos = pedir_campos("nuevo apellido", obligatorio=False) ; telefono = pedir_campos("nuevo teléfono", obligatorio=False)
                crud.actualizar(dni, nombres or None, apellidos or None, telefono or None)
            case "4":
                dni = pedir_campos("cédula del paciente a eliminar")
                crud.eliminar(dni)
            case "5":
                dni = pedir_campos("cédula a buscar")
                res = crud.buscar_por_cedula(dni)
                print(res if res else "No encontrado")
            case "6":
                ape = pedir_campos("apellido a buscar") ; res = crud.buscar_por_apellido(ape)
                if res: [print(p) for p in res]
                else: print("No se encontraron resultados")
            case "7":
                dni = pedir_campos("cédula del paciente") ; fecha = pedir_campos("fecha (YYYY-MM-DD)")
                hora = pedir_campos("hora (HH:MM)") ; agendar_cita(dni, fecha, hora)
            case "8":
                dni = pedir_campos("cédula del paciente") ; fecha = pedir_campos("fecha (YYYY-MM-DD)")
                hora = pedir_campos("hora (HH:MM)") ; cancelar_cita(dni, fecha, hora)
            case "9":
                fecha = pedir_campos("fecha a listar (YYYY-MM-DD)")
                listar_agenda(fecha)
            case "10":
                dni = pedir_campos("cédula del paciente")
                historial_paciente(dni)
            case "0":
                print("Saliendo...")
                break
            case _:
                print("Opción no válida, intente nuevamente")

menu()



