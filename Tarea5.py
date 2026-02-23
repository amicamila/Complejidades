print(f"1. Tiempo constante")
def obtener_primero(lista):
    return lista[0]

numeros = [10, 20, 30, 40]
print(obtener_primero(numeros))

print(f"2. Tiempo logarítmo")
def busqueda_binaria(lista, objetivo):
    izquierda = 0
    derecha = len(lista) - 1

    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2

        if lista[medio] == objetivo:
            return True
        elif lista[medio] < objetivo:
            izquierda = medio + 1
        else:
            derecha = medio - 1
    return False

print(f"3. Tiempo lineal")
def busqueda_lineal(lista, objetivo):
    for elemento in lista:
        if elemento == objetivo:
            return True
    return False

print(f"4. Tiempo como linealítmico")
def merge_sort(lista):
    if len(lista) <= 1:
        return lista
    medio = len(lista) // 2
    izquierda = merge_sort(lista[:medio])
    derecha = merge_sort(lista[medio:])
    return merge(izquierda, derecha)
def merge(izq, der):
    resultado = []
    i = j = 0
    while i < len(izq) and j < len(der):
        if izq[i] < der[j]:
            resultado.append(izq[i])
            i += 1
        else:
            resultado.append(der[j])
            j += 1
    resultado.extend(izq[i:])
    resultado.extend(der[j:])
    return resultado

print(f"5. Tiempo cuadrático")
def comparar_todos(lista):
    for i in lista:
        for j in lista:
            print(i, j)

print(f"6. Tiempo exponencial")
def combinaciones(n):
    if n == 0:
        return 1
    return 2 * combinaciones(n - 1)
print(f"7. Tiempo factorial")
import math
def factorial(n):
    return math.factorial(n)