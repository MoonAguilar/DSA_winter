'''
Contexto
Una institución desea representar personas dentro de un sistema sencillo. De cada persona se necesita almacenar su nombre y su edad, así como realizar algunas acciones básicas relacionadas con esta información.

Instrucciones
Crea una clase llamada Persona.
La clase debe contar con:
Un constructor que reciba el nombre y la edad de la persona.

Un método llamado saludar que muestre en pantalla un mensaje con el nombre y la edad de la persona.
Un método llamado es_mayor_de_edad que regrese True si la persona tiene 18 años o más, 
y False en caso contrario.

En el programa principal:
Crea al menos dos objetos de la clase Persona con diferentes valores.
Llama al método saludar para cada objeto.
'''

class Persona:

    #Constructor
    def __init__ (self, name, age):
        self.name= name
        self.age= age

    #Metodo
    def saludar(self):
        print(f"Hola, soy {self.name} y tengo {self.age} anios")

    #Metodo
    def  es_mayor_de_edad (self):
        return self.age >= 18
        
persona1 = Persona("Juan Lopez", 28)
persona2 = Persona("Luis Rizas", 15)

persona1.saludar()
persona2.saludar()

print(persona1.es_mayor_de_edad()) #true       
print(persona2.es_mayor_de_edad()) #false

print(persona2.name)

  