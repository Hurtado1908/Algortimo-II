pila_nombres = []

# Lista de 20 nombres para llenar la pila
nombres = [
    "Ana", "Carlos", "María", "José", "Carmen",
    "Pedro", "Laura", "Miguel", "Sofía", "Diego",
    "Valentina", "Andrés", "Isabella", "Fernando", "Camila",
    "Roberto", "Natalia", "Ricardo", "Alejandra", "Sebastián"
]

print("=== INGRESANDO NOMBRES A LA PILA (PUSH) ===")
# Push: Agregar nombres a la pila
for i, nombre in enumerate(nombres, 1):
    pila_nombres.append(nombre)  # Push operation
    print(f"{i}. Agregando: {nombre}")

print(f"\nPila completa: {pila_nombres}")
print(f"Total de nombres en la pila: {len(pila_nombres)}")

print("\n=== IMPRIMIENDO NOMBRES USANDO LIFO (POP) ===")
print("Orden de salida (Last In, First Out):")

contador = 1
# Pop: Sacar nombres de la pila siguiendo LIFO
while pila_nombres:
    nombre_sacado = pila_nombres.pop()  # Pop operation
    print(f"{contador}. {nombre_sacado}")
    contador += 1

print(f"\nPila después de sacar todos los nombres: {pila_nombres}")
print("La pila está vacía")