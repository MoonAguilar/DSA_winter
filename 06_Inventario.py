'''
Problema: Registro básico de productos en una tienda

Contexto: Una tienda pequeña necesita un sistema sencillo para registrar sus productos y consultar información básica  de cada uno. Cada producto se identifica por un código único y tiene un precio asociado.

Instrucciones-----------------------------------------------------------------------------------------------------------

1. Crea una clase llamada Inventario.
2. La clase debe tener:

Un constructor que inicialice un diccionario vacío de productos.
El diccionario debe usar:
Clave: código del producto (string).
Valor: precio del producto (número).

Un método agregar_producto que reciba el código y el precio de un producto y lo agregue al diccionario.
Un método mostrar_productos que muestre todos los productos con su código y precio.
Un método consultar_precio que reciba un código y muestre el precio del producto correspondiente.

3. En el programa principal:
Agrega varios productos. Esta dentro del metodo consultar_precio
Muestra el inventario completo.
Consulta el precio de distintos productos
'''

class Inventario:
#Constructor 
    def __init__ (self):
        self.productos={}

#reciba el código y el precio de un producto y lo agregue al diccionario.
#primero hay que  ver si ya esta el  dproducto dentro de  
    def agregar_producto(self,codigo, precio):
        if codigo not in self.productos: #si  no esta, lo agregose
            self.productos[codigo] = precio

#muestre todos los productos con su código y precio.
    def mostrar_productos(self):
       for codigo in self.productos:
           print(f'{codigo} $ {self.productos[codigo]}.00')

    def consultar_precio(self, codigo ): #se anota codig por que tiene que recibir el codigo 
       if codigo in self.productos: #saber si el producto existe...
           print(f'{codigo} $ {self.productos[codigo]}.00') #lo va a inprimir, si no existe pues non 


kfe = Inventario()
kfe.agregar_producto('coca', 15) #codigo y el precio 
kfe.agregar_producto('cheetos', 18)
kfe.agregar_producto('caguama',47)

print("PRODUCTOS Y PRECIO")
kfe.mostrar_productos() #lleva parentesis por que es un metodo

print("") #print patra que se vea bien 
print("Producto y precio a consultar: ")
kfe.consultar_precio('cheetos')
            


















    
    
   
   
#---------------------------------------------------------------------------------------------------------------------------
'''

d ={}
d['coca'] =15
print (d) 
#imprimiria {'coca':15}



'''