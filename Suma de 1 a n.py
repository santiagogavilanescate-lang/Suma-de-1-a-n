n = int(input("Ingresa un número n: "))
suma = 0

for i in range(1, n + 1):
    suma += i  # Esto es igual a: suma = suma + i

print(f"La suma de 1 a {n} es: {suma}")