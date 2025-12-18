'''
1. Crea una clase llamada Grupo.

2. La clase debe tener:

Un constructor que reciba el nombre del grupo.
Un atributo que almacene las calificaciones en una lista.
Un método llamado agregar_calificacion que reciba una calificación y la agregue a la lista.
Un método llamado mostrar_calificaciones que imprima todas las calificaciones junto con su posición (índice) en la lista.
Un método llamado obtener_calificacion que reciba un índice y muestre la calificación correspondiente a esa posición.

3. En el programa principal:

Crea al menos un objeto de la clase Grupo.
Agrega varias calificaciones.
Consulta calificaciones usando distintos índices.
-------------------------------------------------------------------------------------------------------------------------
'''

class Grupo:
    def __init__ (self, nombre_grupo):
        self.nombre_grupo=nombre_grupo
        self.calificaciones=[]

    def agregar_calificacion(self, calificacion):
        self.calificaciones.append(calificacion) #appendd pq se va a agregar 

    def mostrar_calificacion(self):
        num_elementos= len(self.calificaciones) #len es igual a longitud 

        for elemento in range (num_elementos):
            print (f"{elemento+1} {self.calificaciones[elemento]}") #con esto imprimiria 1 y su calif, 2 y su calif...
            
    def obtener_calificacion (self, indice):
        print(f"Indice: {indice} calificacion: {self.calificaciones[indice-1]}") #al indice que el me pase, le resto 1...el esta viendo el numero al que le habia sumado 1.
        #la lista se llama tics 3A, la persona vera

# ... (tu clase Grupo se queda igual)

grupo1 = Grupo("TIC's 3A")
grupo1.agregar_calificacion(8)
grupo1.agregar_calificacion(10)
grupo1.agregar_calificacion(7)
grupo1.agregar_calificacion(6)

grupo1.mostrar_calificacion()

indice = int(input("Dame el valor del indice: ")) 
grupo1.obtener_calificacion(indice)

#metodos por separado 
#la interfaz despues

