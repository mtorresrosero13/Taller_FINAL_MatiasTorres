import random
class Billetera:
    def __init__(self, propietario, saldo):
        self.propietario = propietario
        self.tipo = "Normal"
        self.saldo = saldo
        self.historial = []

    def agregar_ingreso(self, monto):
        if monto <= 0:
            print("El. monto debe ser positivo")
        else:
            self.saldo = self.saldo + monto
            print(f"Ingreso de ${monto} agregado. Saldo: ${self.saldo}")


    def registrar_gasto(self, monto):
        if monto <= 0:
            print("El monto debe ser positivo")
        elif monto > self.saldo:
            print("Saldo insuficiente")
        else:
            codigo = random.randint(1000, 9999)
            self.saldo = self.saldo - monto
            self.historial.append(monto)
            print(f"Transaccion #{codigo} exitosa. Saldo: ${self.saldo}")

    def ver_historial(self):
        if len(self.historial) == 0:
            print("No hay gastos")
        else:
            print("HISTORIAL")
            for x in range(len(self.historial)):
                print(f"Gasto {x}: ${self.historial[x]}")
            

    def ver_estado(self, completo=True):
        if completo:
            print("ESTADO")
            print(f"Propietario: {self.propietario}")
            print(f"Tipo: {self.tipo}")
            print(f"Saldo: ${self.saldo}")
            print(f"Gastos: {len(self.historial)}")
        else:
            print(f"Propietario: {self.propietario}")
            print(f"Saldo: ${self.saldo:.2f}")

    def ver_promedio(self):
        if len(self.historial) == 0:
            print("No hay gastos para calcular el promedio")
        else:
            promedio = sum(self.historial) / len(self.historial)

            print(f"Promedio: ${promedio}")

#clase hija (billetera estudiante) 
class BilleteraEstudiante(Billetera):
    def __init__(self, propietario, saldo):
        super().__init__(propietario, saldo)
        self.tipo = "Estudiante"
 
    
    def registrar_gasto(self, monto):
        if monto > 50:
          print("El limite de estudiante es $50 por gasto")

        else:
            super().registrar_gasto(monto)
            
        
def main():
    user = input("Propietario: ")
    tipo = input("Tipo: 1=Normal, 2=Estudiante: ")
    saldo_inicial = float(input("Saldo inicial: "))
 
    if tipo == "1":
        billetera = Billetera(user, saldo_inicial)
    else:
        billetera = BilleteraEstudiante(user, saldo_inicial)
 
    opcion = ""
    while opcion != "6":
        print("MENU")
        print("1. Agregar ingreso")
        print("2. Registrar gasto")
        print("3. Ver historial")
        print("4. Ver estado")
        print("5. Ver promedio")
        print("6. Salir")
        opcion = input("Ingrese opcion: ")
 
        if opcion == "1":
            monto = float(input("Monto: "))
            billetera.agregar_ingreso(monto)
        elif opcion == "2":
            monto = float(input("Monto: "))
            billetera.registrar_gasto(monto)
        elif opcion == "3":
            billetera.ver_historial()
        elif opcion == "4":
            billetera.ver_estado()
        elif opcion == "5":
            billetera.ver_promedio()
        elif opcion == "6":
            print("Hasta luego!")
        else:
            print("Opcion invalida")
 
main()
