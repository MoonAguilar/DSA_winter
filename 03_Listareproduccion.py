'''
Problema: Gestión básica de una lista de reproducción
Contexto
Una aplicación de música necesita representar listas de reproducción sencillas. 
Cada lista debe almacenar información básica y permitir realizar acciones elementales sobre ella.

Instrucciones
1. Crea una clase llamada ListaReproduccion.
2. La clase debe tener:

Un constructor que reciba el nombre de la lista.
Un atributo que almacene las canciones (puede ser una lista).
Un método llamado agregar_cancion que reciba el nombre de una canción y la agregue a la lista.
Un método llamado mostrar_canciones que imprima todas las canciones de la lista.

3. En el programa principal:
Crea al menos dos objetos de la clase ListaReproduccion.
Agrega canciones a cada lista.
Muestra las canciones de cada lista usando mostrar_canciones
'''
class ListaReproduccion:
    def __init__(self, NameList):
        self.NameList = NameList
        self.CANCIONES = []

    def agregar_cancion(self, nombre_cancion):
        self.CANCIONES.append(nombre_cancion) 

    def mostrar_canciones(self): 
        elementos = len(self.CANCIONES)
        for elemento in range(elementos):
            print(f"{elemento + 1}. {self.CANCIONES[elemento]}")

lista1 = ListaReproduccion("Favs de las viejitas")
lista2 = ListaReproduccion("Tres tristes lobos")

lista1.agregar_cancion("Bellakita")
lista1.agregar_cancion("Diamantes")
lista1.agregar_cancion("aire")

lista2.agregar_cancion("Perdedor")
lista2.agregar_cancion("Miel")
lista2.agregar_cancion("Remember the time")

print(f"Lista: {lista1.NameList}")
lista1.mostrar_canciones()

print("") #print para q no se vea feo 
print(f"Lista: {lista2.NameList}") 
lista2.mostrar_canciones()

'''
def mostrar_canciones(self,cancion):
        elementos=  len(self.CANCIONES)
        for elemento in range(elementos):
            print(f"{elemento+1}{self.CANCIONES [elemento]}" )#elementos es el que va a ir recorriendo los valores
'''
# pone [elemento]  la instancia. atributos desde la posicion 0, entonces traera el primer nombre de canciones (que es el 0), 
        # entonces va a decir 1 La incondicional, para k no sea el primer numero que va el 1        
        # el punto es que las canciones son una lista, conjuntos de valores y dentro deesas hay k apuntar a donde

        #este metodo no regresa nada, solo imprime, no necesita un return 
        #es {elemento+1} por la logica 0 

        #print(f"Las canciones son las siguientes: {self.canciones}") 
        #poner esto esta bien, pero lo ideal seria recorrer la lista para despues recorrer las fotos, osea eso seria con un for.







