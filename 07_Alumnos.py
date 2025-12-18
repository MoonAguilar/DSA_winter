'''
Problema: Registro básico de alumnos y sus calificaciones

Contexto
Un docente necesita un sistema sencillo para registrar alumnos y almacenar varias calificaciones por alumno. 
Cada alumno se identifica por su nombre y tiene asociada una lista de calificaciones.

Instrucciones

1. Crea una clase llamada RegistroAlumnos.

2. La clase debe tener:
Un constructor que inicialice un diccionario vacío.
El diccionario debe usar:
Clave: nombre del alumno (string).
Valor: lista de calificaciones (lista de números).

Un método agregar_alumno que reciba el nombre del alumno y lo agregue al diccionario con una lista vacía de calificaciones. Un método agregar_calificacion que reciba el nombre del alumno y una calificación, y la agregue a su lista correspondiente.
Un método mostrar_registro que muestre cada alumno con todas sus calificaciones.
Un método promedio_alumno que reciba el nombre de un alumno y muestre su promedio de calificaciones (calculado manualmente).

3. En el programa principal:
Agrega varios alumnos.
Registra varias calificaciones para cada alumno.
Muestra el registro completo.
Consulta el promedio de al menos un alumno.'''

class RegistroAlumno:
    def __init__(self):
        self.alumnos={}

#reciba el nombre del alumno y agregue al diccionario con una lista vacía de calificaciones.
    def agregar_alumno(self, nombre):
        self.alumnos[nombre]= []

#reciba el nombre y una calificación, y la agregue a su lista correspondiente.
    def agregar_calificacion(self,nombre, cal):
        #si el alumno existe agregarav la calificacionn
        if nombre in self.alumnos:
            self.alumnos[nombre].append(cal)
        else:
            print('{nombre} no existeeee!')

#muestre cada alumno con todas sus calificaciones.
    def mostrar_registro(self):
        for alumno in self.alumnos:
            print(f"{alumno}: {self.alumnos[alumno]}.")
 
# reciba el nombre de un alumno y muestre su promedio de calificaciones (calculado manualmente).
    def promedio_alumno (self, nombre):
        #si el nombre dek alumno existe, imprime el promedio 
        if nombre in self.alumnos:
            calificaciones = self.alumnos[nombre]
            promedio = sum(calificaciones)/(len(calificaciones))
            print(f'{nombre}, promedio: {promedio} - {calificaciones}.')
        else: 
            print('{nombre} no existeeeee!')

TICs_3A = RegistroAlumno()
TICs_3A.agregar_alumno('Antonio')
TICs_3A.agregar_alumno('Mon')

TICs_3A.agregar_calificacion('Antonio',87)
TICs_3A.agregar_calificacion('Antonio',99)
TICs_3A.agregar_calificacion('Antonio',100)
TICs_3A.agregar_calificacion('Mon',57)
TICs_3A.agregar_calificacion('Mon',100)
TICs_3A.agregar_calificacion('Mon',78)
TICs_3A.agregar_calificacion('Mon',49)

print("REGISTROS")
TICs_3A.mostrar_registro()
print("")
print("Alumno: ")
TICs_3A.promedio_alumno('Antonio')
print("")
print("Alumno: ")
TICs_3A.promedio_alumno('Mon')