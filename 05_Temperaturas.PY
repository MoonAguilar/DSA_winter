''' Problema: Análisis básico de temperaturas registradas
Contexto: Una estación meteorológica registra temperaturas a lo largo del día. El sistema debe almacenar dichas temperaturas y permitir obtener información básica a partir de la lista de valores registrados.

Instrucciones
1. Crea una clase llamada RegistroTemperaturas.
2. La clase debe tener:
Un constructor que inicialice una lista vacía de temperaturas.
Un método agregar_temperatura que reciba una temperatura (número) y la agregue a la lista.
Un método mostrar_temperaturas que muestre todas las temperaturas registradas.
Un método contar_mayores_a que reciba un valor y regrese cuántas temperaturas son mayores a ese valor.

3. En el programa principal:
Agrega varias temperaturas.
Muestra la lista completa.
Muestra cuántas temperaturas son mayores a un valor dado.

Restricciones
Usa únicamente Python básico.
No utilices librerías externas.
No está permitido usar funciones como max(), min() o sum() (deben recorrer la lista manualmente).'''

class RegistroTemperaturas:
    def __init__(self):
        self.temperaturas = []

    def agregar_tempe(self, temperatura):
        self.temperaturas.append(temperatura)

    def mostrar_tempe(self):
        no_elementos = len (self.temperaturas)
        for elemento in range(no_elementos):
            print (f"{elemento+1} {self.temperaturas[elemento]}")
    

    def contar_mayores_a(self, valor):
        temp_mayores =0 #cuenyta cuanats temperaturas mayores hay 

        for temp in self.temperaturas:
            if temp > valor_dado:
                temp_mayores+= 1
        return temp_mayores #tiene que estar dentro del metodo para que se regrese, que este dentro del for 


itsoeh_winter = RegistroTemperaturas()

print("TEMPERATURAS AGREGADAS ")
itsoeh_winter.agregar_tempe(5)
itsoeh_winter.agregar_tempe(7)
itsoeh_winter.agregar_tempe(12)
itsoeh_winter.agregar_tempe(14)
#lista completaaa

itsoeh_winter.mostrar_tempe()

valor_dado = 30
cantidad = itsoeh_winter.contar_mayores_a(valor_dado)
print(f"Temperaturas mayores a la temperatura proporcionada {valor_dado}: ")
print(itsoeh_winter.contar_mayores_a(10))