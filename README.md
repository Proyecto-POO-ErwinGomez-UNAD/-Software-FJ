# -Software-FJ
Proyecto de POO de Erwin Gomez

Este proyecto como tal esta centrado en hacer un software que administre un Sistema Integral de Gestión de Clientes, Servicios y Reservas, usando Programación Orientada a Objetos y manejo robusto de excepciones, tal como lo exige la UNAD.

En este proyecto utilice try-except-else-finally. esto nunca lo habia utilizado antes por ende voy a colocar algunas notas de programacion sobre estos bloques, y acordarme de como se usan. Ademas colocare otras notas de como se creo el proyecto paso a paso. 

Lo primero que hice fue el core.py donde estan todas las clases abstractas, sobrecargas, manejo de listas internas, validaciones estrictas.

-------------------------------------------core.py-------------------------------------------------

 1. se creo la clase abstracta Entidad. Esta clase sirve como modelo para todas las entidades del sistema. Define que cada objeto tendrá un id y un método validar() que las clases hijas deben implementar.

 2. se creo la clase cliente. esta tiene: Atributos privados: nombre, documento, email. Validaciones estrictas para cada dato.Manejo de excepciones con try–except–else–finally. Registro de eventos y errores en logs. Métodos para obtener los datos del cliente. El constructor valida todo y registra tanto errores como eventos.

 3. se creo la clase abstracta servicio. Esta Incluye:
 Nombre del servicio, Costo base, Validación del costo, Manejo de excepciones en el constructor, Registro de eventos y errores, Un método abstracto descripcion(), Sobrecarga real del método calcular_costo() usando @singledispatchmethod

La sobrecarga permite calcular el costo de tres formas:
Sin parámetros, Con impuesto (float), Con impuesto + descuento (tuple)

También se agregaron métodos de prueba para excepciones internas:
ZeroDivisionError
 4. Clases hijas de la clase servicio. Cada una hereda de Servicio y define su propia descripción:
Sala
Equipo
Asesoria
Estas clases solo agregan atributos propios y la descripción.

 5. se creo la clase reserva. esta tiene:
Cliente, Servicio, Duración, Estado de la reserva

Y métodos:
confirmar()
Con manejo de:
Validación de duración, IndexError, FileNotFoundError, Registro de errores y eventos, Uso de try–except–else–finally

cancelar()
Registra la cancelación.

procesar()
Llama a confirmar y maneja errores.

 6. se integraron excepciones personalizadas desde utils.py:
ClienteInvalidoError
ServicioInvalidoError
ReservaError
Estas se usan para validar datos incorrectos y mantener la integridad del sistema.

 7. integre el sistema de logs, Cada acción importante:
Creación de cliente, Creación de servicio, Confirmación de reserva, Cancelación, Errores internos, Validaciones
Se registra en:
eventos.log, errores.log

El core.py implementa todo el sistema de clientes, servicios y reservas, con validaciones, excepciones, logs, herencia, polimorfismo y sobrecarga, cumpliendo completamente los requisitos para realizar el proyecto.

Dentro del mismo codigo coloco comentarios, para acordarme para que sirve cada funcion o clase. ademas implemente el if not, este nunca lo habia utilizado antes, es como una excepcion que me dice que si no hago esto pasa esto.

coloque el ZeroDivisionError por si en algún cálculo del costo llegara a ocurrir una división entre cero, ya sea por error mio o de alguna otra persona, por un dato mal ingresado o por un valor inesperado. Lo puse mas que todo para demostrar que el sistema es robusto y no se cae ante errores matemáticos.

El IndexError está ahí para mostrar que el sistema puede manejar errores internos sin caerse. No sirve para obtener un valor, sino para demostrar control, robustez y manejo de excepciones. Es decir es para demostrar que mi sistema sirve a prueba de errores. 

-------------------------------------------utils.py-------------------------------------------------

 1. exepciones personalizadas del sistema. Aquí cree clases de error propias, como:
ClienteInvalidoError, ServicioInvalidoError, ReservaError

Estas excepciones sirven para:
lanzar errores específicos cuando algo está mal, diferenciar errores del sistema de errores internos de Python, hacer que el código sea más profesional y más fácil de depurar, cumplir con el requisito académico de manejar excepciones personalizadas.

utils.py define los tipos de errores que el sistema puede lanzar.

 2. sistema de logs. En utils.py también están las funciones:
registrar_evento(), registrar_error()
Estas funciones se encargan de:

Registrar acciones correctas
Ejemplo: “Cliente creado”, “Reserva confirmada”.

Registrar errores
Ejemplo: “Documento inválido”, “ZeroDivisionError detectado”.

Escribir en archivos .log
Normalmente:
eventos.log
errores.log

Mantener trazabilidad del sistema
se puede ver:
qué ocurrió,
cuándo ocurrió,
si hubo errores,
si el sistema siguió funcionando.

utils.py es el módulo que controla todo el sistema de registro y trazabilidad.

Despues de investigar por una semana entera, como funcionaban los logs en python descubri que la forma mas segura de representarlos. bueno voy a comenzar desde el principio.

Un log es simplemente un registro, Un historial, Una anotación de lo que está pasando dentro del programa.
Es como el diario del sistema.
Cada vez que el programa: hace algo importante, detecta un error, completa una acción, falla en algo, inicia o termina un proceso,
el sistema escribe una línea en un archivo para dejar constancia.
y basicamente estos logs los tengo que registrar, para que mi proyecto este terminado, por ende tengo que regstrarlos en un documento aparte o una carpeta aparte, pero primero tengo que crear una funcion.

para que los logs esten bien por asi decirlo, tengo que crear dos funciones aparte una que registre el evento y otra que registre un error por si ha ocurrido. para ello cree "def registrar_evento(mensaje):" que registra los eventos con datetime asi:
fecha = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S") es decir al momento del evento se crea el log. 
un ejemplo de como queda es esto:
2026-07-10 19:23:55

luego:
with open("eventos.log", "a", encoding="utf-8") as archivo: 
Este algoritmo abre el archivo eventos.log.
"eventos.log" → nombre del archivo donde se guardan los eventos
"a" → modo append, agrega líneas sin borrar lo anterior
encoding="utf-8" → permite escribir caracteres como tildes y ñ
with → garantiza que el archivo se cierre automáticamente

luego: 
archivo.write(f"[{fecha}] EVENTO: {mensaje}\n")
Este algoritmo escribe una línea dentro del archivo. Un ejemplo de ello es esto:
[2026-07-10 19:23:55] EVENTO: Reserva confirmada correctamente

El otro log es basicamente lo mismo solo que registra los erores en errores.log

-------------------------------------------main.py-------------------------------------------------

Es donde ocurre la ejecucion de mi programa, por fin -_-

 1. El archivo importa:
las clases del sistema (Cliente, Servicio, Reserva, ...)
las funciones de logs (registrar_evento, registrar_error)
las excepciones personalizadas
Esto permite usar todo lo que se construyo en los otros archivos.

 2. creo dos funciones una que muestra los servicios y otra que hace que diliginciemos en la terminal que servicio especializado queremos.

 3. creo la funcion principal main, donde va a ver un ciclo while que revisa que solo sean 10 clientes o menos los que se puedan ingresar.

 4. se piden los datos del cliente mediante inputs, aunque esto va de la mano con la clase ciente que esta en core.py, porque al ingresar un dato mal me va a dar error

 5. el cliente escoge su servicio todo esto ingresando un numero del 1 al 3. Cada una hereda de Servicio, así que se ejecuta:
validar()
(costo base > 0)

calcular_costo_seguro()
(prueba ZeroDivisionError)

logs de evento y error
Si la opción es inválida, se muestra error y se vuelve a pedir.
 6. se muestran los datos del servicio y del cliente, ademas de mostrar los metodos sobrecargados

 7. se crea la reserva se ejecuta reserva.confirmar():
Validación de duración
prueba_indice()
intenta acceder a lista[5]
captura IndexError
registra error
registra evento
prueba_archivo()
intenta abrir archivo inexistente
captura FileNotFoundError
registra error
registra evento
cambia estado a “Confirmada”
registra evento

 8. se ejecuta reserva.cancelar()

 9. se muestran todos los datos, para luego preguntar si se desea seguir diligenciando mas clientes, si si entoces sigue hasta que llegue a 10, si no entonces se para el programa, y se guarda en los logs
 
 10. fin del programa



