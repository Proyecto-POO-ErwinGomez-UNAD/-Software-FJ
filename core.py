from abc import ABC, abstractmethod
from functools import singledispatchmethod
from utils import (
    ClienteInvalidoError,
    ServicioInvalidoError,
    ReservaError,
    registrar_evento,
    registrar_error
)

# ==========================
# CLASE ABSTRACTA ENTIDADES GENERALES DEL SISTEMA
# ==========================

class Entidad(ABC):

    def __init__(self, id): # el id es un identificador único para cada entidad, es decir 1, 2, 3, etc. y se utiliza para diferenciar entre diferentes instancias de la misma clase. Por ejemplo, si tenemos dos clientes diferentes, cada uno tendrá un id único que los identifica.
        self.id = id

    @abstractmethod # utilizo el @abtract para indicar que la clase Entidad es abstracta y no se puede instanciar directamente. Esto significa que cualquier clase que herede de Entidad debe implementar el método validar() para poder ser instanciada. En otras palabras, no se puede crear un objeto de la clase Entidad directamente, sino que se debe crear una subclase que implemente el método validar().
    def validar(self):
        pass


# ==========================
# CLASE CLIENTE 
# ==========================

class Cliente(Entidad): # creo esta clase para digilenciar la información de los clientes que van a utilizar el sistema de reservas. Esta clase hereda de la clase Entidad, lo que significa que cada cliente tendrá un id único que lo identifica. Además, la clase Cliente tiene atributos como nombre, documento y email, que son necesarios para validar la información del cliente y asegurarse de que sea válida antes de crear una reserva.

    def __init__(self, id, nombre, documento, email):
        super().__init__(id)
        self.__nombre = nombre # encapsulamiento de datos, para que no se pueda acceder directamente a los atributos de la clase Cliente desde fuera de la clase. Esto ayuda a proteger la información del cliente y asegura que solo se pueda acceder a ella a través de métodos específicos.
        self.__documento = documento # el documento es un identificador único para cada cliente, como un número de identificación o pasaporte. Se utiliza para validar la identidad del cliente y asegurarse de que sea válido antes de crear una reserva.
        self.__email = email
        
        try: 
            self.validar() # la funcion validar() se llama para asegurarse de que los datos del cliente sean válidos antes de crear el objeto Cliente. Si los datos no son válidos, se lanzará una excepción y se registrará un error en el log.
            self.validar_documento() # validar_documento() se llama para asegurarse de que el documento del cliente sea válido.
        except Exception as e: 
            registrar_error(f"Error al crear cliente: {e}") # "e" es una variable, es como la excepcion capturada, que contiene información sobre la excepción que ocurrió. 
            raise # para el programa y lanza la excepción nuevamente para que pueda ser manejada por el código que llama a la clase Cliente.
        else:
            registrar_evento(f"Cliente creado: {self.__nombre}") # registra un evento en el log indicando que el cliente fue creado correctamente.
        finally:
            registrar_evento("Finalizó intento de creación de cliente")

    def get_nombre(self): # agrego este método porque la clase Reserva lo necesita para registrar eventos
        return self.__nombre

    def validar(self): # utilizo la función validar() para asegurarme de que los datos del cliente sean válidos antes de crear el objeto Cliente. Si los datos no son válidos, se lanzará una excepción y se registrará un error en el log.
        if not self.__nombre or len(self.__nombre) < 3: # el if not self.__nombre verifica si el nombre del cliente está vacío o es None. Si es así, se lanza una excepción ClienteInvalidoError con un mensaje indicando que el nombre del cliente es inválido.
            raise ClienteInvalidoError("El nombre del cliente es inválido")

        if "@" not in self.__email: # si no lleva @ el programa lanza una excepción ClienteInvalidoError con un mensaje indicando que el email del cliente es inválido.
            raise ClienteInvalidoError("Email inválido")

    # ValueError
    def validar_documento(self): # es para validar que la documentacion de mi cliente sea numerica y no str, ni float.
        try:
            int(self.__documento)
        except ValueError:
            registrar_error("Documento inválido: no se puede convertir a entero")
            raise ClienteInvalidoError("El documento debe ser numérico")
        else:
            registrar_evento("Documento validado correctamente")
        finally:
            registrar_evento("Finalizó validación de documento")


# ==========================
# CLASE ABSTRACTA SERVICIO
# ==========================

class Servicio(ABC): 

    def __init__(self, nombre, costo_base): 
        self.nombre = nombre
        self.costo_base = costo_base

        try: 
            self.validar()
            self.calcular_costo_seguro()
        except Exception as e:
            registrar_error(f"Error al crear servicio: {e}")
            raise
        else:
            registrar_evento(f"Servicio creado: {self.nombre}")
        finally:
            registrar_evento("Finalizó intento de creación de servicio")

    def validar(self): 
        if self.costo_base <= 0:
            raise ServicioInvalidoError("El costo base debe ser mayor a 0")

    @singledispatchmethod 
    def calcular_costo(self, extra):
        return self.costo_base

    @calcular_costo.register 
    def _(self, extra: float):
        return self.costo_base + (self.costo_base * extra)

    @calcular_costo.register 
    def _(self, extra: tuple):
        impuesto, descuento = extra
        return (self.costo_base + (self.costo_base * impuesto)) - descuento

    def calcular_costo_seguro(self): 
        try:
            resultado = self.costo_base / 0
        except ZeroDivisionError:
            registrar_error("Intento de dividir entre cero en cálculo de costo")
            return self.costo_base
        else:
            registrar_evento("Cálculo de costo sin errores")
            return resultado
        finally:
            registrar_evento("Finalizó cálculo de costo con ZeroDivisionError")


# ==========================
# SERVICIO: SALA
# ==========================

class Sala(Servicio): 

    def __init__(self, nombre, costo_base, capacidad):
        self.capacidad = capacidad
        super().__init__(nombre, costo_base)

    def descripcion(self):
        return f"Sala para reuniones, capacidad: {self.capacidad}"


# ==========================
# SERVICIO: EQUIPO
# ==========================

class Equipo(Servicio):

    def __init__(self, nombre, costo_base, tipo):
        self.tipo = tipo
        super().__init__(nombre, costo_base)

    def descripcion(self):
        return f"Alquiler de equipo tipo: {self.tipo}"


# ==========================
# SERVICIO: ASESORÍA
# ==========================

class Asesoria(Servicio):

    def __init__(self, nombre, costo_base, especialidad):
        self.especialidad = especialidad
        super().__init__(nombre, costo_base)

    def descripcion(self):
        return f"Asesoría especializada en: {self.especialidad}"


# ==========================
# CLASE RESERVA
# ==========================

class Reserva: 

    def __init__(self, cliente, servicio, duracion):
        self.cliente = cliente
        self.servicio = servicio
        self.duracion = duracion
        self.estado = "Pendiente"

    def confirmar(self):
        try:
            if self.duracion <= 0:
                raise ReservaError("Duración inválida")

            self.prueba_indice()
            self.prueba_archivo()

        except Exception as e:
            registrar_error(f"Error al confirmar reserva: {e}")
            raise
        else:
            self.estado = "Confirmada"
            registrar_evento(f"Reserva confirmada para {self.cliente.get_nombre()}")
        finally:
            registrar_evento("Finalizó intento de confirmación de reserva")

    def prueba_indice(self):
        lista = ["A", "B"]
        try:
            valor = lista[5]
        except IndexError:
            registrar_error("Índice fuera de rango en prueba de reserva")
        finally:
            registrar_evento("Finalizó prueba de IndexError")

    def prueba_archivo(self):
        try:
            open("archivo_que_no_existe.txt")
        except FileNotFoundError:
            registrar_error("Archivo no encontrado en prueba de Reserva")
        finally:
            registrar_evento("Finalizó prueba de FileNotFoundError")

    def cancelar(self):
        self.estado = "Cancelada"
        registrar_evento(f"Reserva cancelada para {self.cliente.get_nombre()}")

    def procesar(self):
        registrar_evento(f"Procesando reserva para {self.cliente.get_nombre()}")
        try:
            self.confirmar()
        except Exception as e:
            registrar_error(f"Error al procesar reserva: {e}")
        finally:
            registrar_evento("Proceso de reserva finalizado")

