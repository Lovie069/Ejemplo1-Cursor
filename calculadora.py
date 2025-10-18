#Calculadora de dos numeros
while True:
    try:
        num1 = float(input("Ingrese el primer número: "))
        num2 = float(input("Ingrese el segundo número: "))
    except ValueError:
        print("Por favor, ingrese números válidos.")
        continue

    operacion = input("Ingrese la operación (+, -, *, /) o escriba 'salir' para terminar: ").strip().lower()
    if operacion == "salir":
        print("¡Hasta luego!")
        break

    if operacion == "+":
        resultado = num1 + num2
        print(f"Resultado: {resultado}")
    elif operacion == "-":
        resultado = num1 - num2
        print(f"Resultado: {resultado}")
    elif operacion == "*":
        resultado = num1 * num2
        print(f"Resultado: {resultado}")
    elif operacion == "/":
        try:
            resultado = num1 / num2
            print(f"Resultado: {resultado}")
        except ZeroDivisionError:
            print("Error: No se puede dividir entre cero.")
    else:
        print("Operación no reconocida. Intente de nuevo.")