'''
Problema: Control básico de una cuenta bancaria

Contexto
Un banco necesita un programa sencillo para representar cuentas bancarias de sus clientes. 
Cada cuenta debe almacenar información básica y permitir realizar operaciones simples.

Instrucciones
1. Crea una clase llamada CuentaBancaria.

2. La clase debe tener:
Un constructor que reciba el nombre del titular y el saldo inicial.
Un método llamado mostrar_info que imprima el nombre del titular y el saldo actual.
Un método llamado depositar que reciba una cantidad y la sume al saldo.
Un método llamado retirar que reciba una cantidad y reste el monto del saldo solo si hay saldo suficiente.

3. En el programa principal:
Crea al menos dos objetos de la clase CuentaBancaria.
Realiza depósitos y retiros en cada cuenta.
Muestra la información final de cada cuenta usando mostrar_info.
'''

class CuentaBancaria():
    #constructor 
    def __init__(self, NombreTitular,SaldoInicial): #poner en lugar de NombreTitular por nombre_titular
        self.NombreTitular= NombreTitular
        self.SaldoInicial=SaldoInicial

    ##metodo, no regresa anda solo se encarga de inmprimir lo que te dice la indicacion
    def mostrar_info(self):
        print(f"El nombre del titular es: {self.NombreTitular} y su saldo es de {self.SaldoInicial}")
    
    def depositar (self, cantidad): #no pide que regresemoa nada, por eso se anota asi, solo si dijera que el metodo tiene que regresar algo se anotaria RETURN
        self.SaldoInicial= self.SaldoInicial + cantidad
        print(f"Se ha depositado a la cuenta bancaria, el saldo es de: {self.SaldoInicial}")

    def retirar(self, cantidad):
        if self.SaldoInicial < cantidad:
            print ("No cuentas con el saldo suficiente para hacer el retiro.:(")
            
        else:
            self.SaldoInicial= self.SaldoInicial- cantidad
            print("Si puedes retirar :)")

persona1= CuentaBancaria('Mon',10000)
persona2= CuentaBancaria('Yaelo', 10000)

persona1.depositar(500)
persona1.retirar(1000)
persona1.mostrar_info


persona2.depositar(1000)
persona2.retirar(100)
persona2.mostrar_info