
# Universidad Interamericana de Panamá
# Programación III
# Estudiante: Erick Ortega
# Programa de consulta de edades

# Lista de personas
personas = ["Ana", "Carlos", "Maria", "Pedro", "Luis"]

# Diccionario de edades
edades = {
    personas[0]: 30,
    personas[1]: 25,
    personas[2]: 28,
    personas[3]: 35,
    personas[4]: 22
}

# Solicitar un nombre
nombre = input("Ingresa un nombre: ").strip().capitalize()

# Verificar si la persona existe
if nombre in edades:
    print(f"{nombre} tiene {edades[nombre]} años.")
else:
    print("La persona no fue encontrada.")
