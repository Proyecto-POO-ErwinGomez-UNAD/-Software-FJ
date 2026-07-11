from core import Cliente, Sala, Equipo, Asesoria, Reserva
from utils import ClienteInvalidoError, ServicioInvalidoError, ReservaError

def mostrar_servicios():
    print("\n=== Servicios disponibles ===")
    print("1. Sala de reuniones")
    print("2. Equipo tecnológico")
    print("3. Asesoría especializada")
    print("=============================")

def crear_servicio(opcion):
    if opcion == "1":
        return Sala("Sala de reuniones", 150, capacidad=20)
    elif opcion == "2":
        return Equipo("Equipo tecnológico", 80, tipo="Proyector")
    elif opcion == "3":
        return Asesoria("Asesoría profesional", 200, especialidad="Marketing")
    else:
        raise ServicioInvalidoError("Opción de servicio inválida")

def main():

    clientes_registrados = 0

    while clientes_registrados < 10:

        print("\n=== Registro del cliente ===")
        nombre = input("Ingrese el nombre: ")
        documento = input("Ingrese la identificación: ")
        email = input("Ingrese el correo: ")

        try:
            cliente = Cliente(clientes_registrados + 1, nombre, documento, email)
            print("Cliente registrado con éxito.")
        except ClienteInvalidoError as e:
            print(f"Error: {e}")
            continue

        # Selección del servicio
        mostrar_servicios()
        opcion_servicio = input("Seleccione el servicio (1-3): ")

        try:
            servicio = crear_servicio(opcion_servicio)
            print("\nServicio seleccionado correctamente.")
        except ServicioInvalidoError as e:
            print(f"Error: {e}")
            continue

        # Mostrar datos del cliente
        print("\n=== Datos del cliente ===")
        print(f"Nombre: {cliente.get_nombre()}")
        print(f"Documento: {documento}")
        print(f"Correo: {email}")

        # Mostrar datos del servicio
        print("\n=== Datos del servicio ===")
        print(f"Nombre: {servicio.nombre}")
        print(f"Costo base: {servicio.costo_base}")
        print(f"Descripción: {servicio.descripcion()}")

        # Mostrar métodos sobrecargados
        print("\n=== Métodos sobrecargados ===")
        print("Costo base:", servicio.calcular_costo("nada"))
        print("Costo con impuesto (19%):", servicio.calcular_costo(0.19))
        print("Costo con impuesto y descuento:", servicio.calcular_costo((0.19, 10)))

        # Crear reserva
        print("\n=== Creando reserva ===")
        try:
            reserva = Reserva(cliente, servicio, duracion=2)
            reserva.confirmar()
            reserva.cancelar()

            print("\n=== Datos de la reserva ===")
            print(f"Cliente: {cliente.get_nombre()}")
            print(f"Servicio: {servicio.nombre}")
            print(f"Duración: {reserva.duracion}")
            print(f"Estado final: {reserva.estado}")

        except ReservaError as e:
            print(f"Error en la reserva: {e}")

        clientes_registrados += 1

        opcion = input("\n¿Desea digilenciar otro cliente? (s/n): ").lower()
        if opcion != "s":
            break

    print("\n=== Proceso finalizado ===")
    print(f"Total de clientes atendidos: {clientes_registrados}")

if __name__ == "__main__":
    main()




