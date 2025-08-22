from collections import deque

cola_nombres = deque()  # Cola para implementar FIFO

# Lista de 20 nombres para llenar la cola
nombres = [
    "Ana", "Carlos", "María", "José", "Carmen",
    "Pedro", "Laura", "Miguel", "Sofía", "Diego",
    "Valentina", "Andrés", "Isabella", "Fernando", "Camila",
    "Roberto", "Natalia", "Ricardo", "Alejandra", "Sebastián"
]

print("=== INGRESANDO NOMBRES A LA COLA (ENQUEUE) ===")
# Enqueue: Agregar nombres al final de la cola
for i, nombre in enumerate(nombres, 1):
    cola_nombres.append(nombre)  # Enqueue operation (agregar al final)
    print(f"{i}. Agregando: {nombre}")

print(f"\nCola completa: {list(cola_nombres)}")
print(f"Total de nombres en la cola: {len(cola_nombres)}")

print("\n=== IMPRIMIENDO NOMBRES USANDO FIFO (DEQUEUE) ===")
print("Orden de salida (First In, First Out):")

contador = 1
# Dequeue: Sacar nombres del frente de la cola siguiendo FIFO
while cola_nombres:
    nombre_sacado = cola_nombres.popleft()  # Dequeue operation (sacar del frente)
    print(f"{contador}. {nombre_sacado}")
    contador += 1

print(f"\nCola después de sacar todos los nombres: {list(cola_nombres)}")
print("La cola está vacía")

print("\n" + "="*50)
print("COMPARACIÓN PILA vs COLA:")
print("="*50)
print("PILA (LIFO - Last In, First Out):")
print("- Se agrega al TOPE")
print("- Se saca del TOPE")
print("- Último en entrar, primero en salir")
print("\nCOLA (FIFO - First In, First Out):")
print("- Se agrega al FINAL")
print("- Se saca del FRENTE")
print("- Primero en entrar, primero en salir")