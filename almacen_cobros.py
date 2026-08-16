def menu():
    print("\n🛒🛒🛒 Almacenes LEY S.A. 🛒🛒🛒")
    print("1. Hacer un cobro\n2. Salir")
    while True:
        try:
            op = int(input("📦Seleccione una opción:  "))
            if op in [1, 2]:
                return op
            print("Opción inválida.")
        except ValueError:
            print("🔢 Ingrese un número válido.")
def cobrar():
    while True:
        try:
            n = int(input("🛍️🛍️🛍️ Cantidad de productos: "))
            if n > 0:
                break
            print("Debe ser mayor que 0.")
        except ValueError:
            print("Número inválido.")
    total = 0
    for i in range(n):
        print(f"\nProducto {i+1}")
        nombre = input("Nombre: ")
        while True:
            try:
                cant = int(input("Cantidad: "))
                if cant > 0:
                    break
                print("Debe ser mayor que cero.")
            except ValueError:
                print("Número inválido.")
        while True:
            try:
                precio = float(input("Precio unitario: "))
                if precio > 0:
                    break
                print("Debe ser mayor que cero.")
            except ValueError:
                print("Número inválido.")
        subtotal = cant * precio
        total += subtotal
        print(f"Subtotal de {nombre}: ${subtotal:.2f}")
    print(f"Total compra: ${total:.2f}")
    return total
def aplica_premio(cedula, dia):
    return sum(int(d) for d in str(cedula)) == dia
def main():
    dinero = 0
    premios = 0
    while True:
        opcion = menu()
        if opcion == 1:
            while True:
                try:
                    dia = int(input("Día del mes (1-31): "))
                    if 1 <= dia <= 31:
                        break
                    print("Día inválido.")
                except ValueError:
                    print("Número inválido.")
            total = cobrar()
            while True:
                cedula = input("Cédula del cliente: ")
                if cedula.isdigit():
                    cedula = int(cedula)
                    break
                print("Solo números.")
            if aplica_premio(cedula, dia):
                print("🤲🏻🤲🏻¡Ganó el 100% de descuento!🤲🏻🤲🏻")
                premios += total
            else:
                print(f"Total a pagar: ${total:.2f}")
                dinero += total
        else:
            print("\n🛒🛒🛒 Resumen del Día 🛒🛒🛒")
            print(f"Dinero recibido: ${dinero:.2f}")
            print(f"Total en premios: ${premios:.2f}")
            print("Fin del programa.")
            break
main()
