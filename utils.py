import datetime

# -----------------------------
# EXCEPCIONES PERSONALIZADAS
# -----------------------------

class ClienteInvalidoError(Exception): # Se lanza cuando los datos del cliente no son válidos.
    pass

class ServicioInvalidoError(Exception): # Se lanza cuando los datos del servicio no son válidos.
    pass

class ReservaError(Exception): # Se lanza cuando hay un error al procesar la reserva.
    pass


# -----------------------------
# SISTEMA DE LOGS
# -----------------------------

def registrar_evento(mensaje):
    """Registra eventos normales del sistema."""
    fecha = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S") # hora y fecha de los eventos y errores. Se utiliza la función strftime() para formatear la fecha y hora en un formato legible.
    with open("logs/eventos.log", "a", encoding="utf-8") as archivo:
        archivo.write(f"[{fecha}] EVENTO: {mensaje}\n")


def registrar_error(mensaje):
    """Registra errores del sistema."""
    fecha = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("logs/errores.log", "a", encoding="utf-8") as archivo:
        archivo.write(f"[{fecha}] ERROR: {mensaje}\n")

