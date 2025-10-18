#FizzBuzz
#1. Recorrer los numeros del 1 al 50
#2. Si el numero es múltiplo de 3, imprimir Fizz
#3. Si el numero es múltiplo de 5, imprimir Buzz
#4. Si el numero es múltiplo de 3 y 5, imprimir FizzBuzz

for i in range(1, 51):
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)