
# Programa que genera contraseñas seguras y las guarda en un archivo de texto
import random
import string

# Nombre del archivo donde se van a guardar las contraseñas
archivo = "mis_contrasenas.txt"
# Se define la funcion que va a generar la contraseña
# Recibe el largo que el usuario quiere y devuelve una contraseña aleatoria
def generar_contrasena(largo):
    
    todos = string.ascii_letters + string.digits + string.punctuation # string.ascii_letters tiene todas las letras mayusculas y minusculas,string.digits tiene los numeros del 0 al 9 y string.punctuation tiene simbolos
    contrasena = ""
    # Se va armando la contraseña letra por letra hasta llegar al largo pedido por el usuario
    for i in range(largo):
        contrasena = contrasena + random.choice(todos)
    return contrasena

# Se define la funcion que va a guardar la contraseña en el archivo
def guardar_contrasena(sitio, contrasena):
    # Se abre el archivo en modo 'a' para no borrar lo que ya estaba guardado
    with open(archivo, "a", encoding="utf-8") as f:
        f.write(sitio + ": " + contrasena + "\n")
    print("Contraseña guardada con exito!")

# Se define la funcion que va a mostrar todas las contraseñas guardadas
def ver_contrasenas():
    print("\n--- Contraseñas guardadas ---")
    try:
        with open(archivo, "r", encoding="utf-8") as f:
            lineas = f.readlines()

        # Si el archivo esta vacio no hay nada que mostrar
        if len(lineas) == 0:
            print("Todavia no hay contraseñas guardadas.")
        else:
            # Se recorre la lista e imprime cada linea
            for i in range(len(lineas)):
                print(lineas[i].strip())

    except FileNotFoundError:
        # Esto se muestra si el usuario nunca ha guardado ninguna contraseña
        print("No se encontro el archivo, guarda una contraseña primero.")
    print("----------------------------")
