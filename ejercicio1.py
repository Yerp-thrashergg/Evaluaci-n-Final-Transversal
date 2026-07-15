863428
peliculas = {
'P101': ['Luz de Otoño', 'DRAMA', 110, 'B', 'Español', False],
'P102': ['Noche Neón', 'ACCIÓN', 125, 'C', 'Ingles', True],
'P103': ['Planeta Agua', 'DOCUMENTAL', 90, 'A', 'Español', False],
'P104': ['Risa Total', 'COMEDIA', 105, 'A', 'Español', True],
'P105': ['Código Zero', 'THRILLER', 118, 'C', 'Ingles', True],
'P106': ['Viaje Lunar', 'CIENCIA FICCION', 132, 'B', 'Ingles', False],
}
cartelera = {
'P101': [5990, 40],
'P102': [7990, 0],
'P103': [4990, 25],
'P104': [6990, 12],
'P105': [8990, 8],
'P106': [7490, 3],
}
#Definimos el menú.
def menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Cupos por género")
    print("2. Búsqueda de películas por rango de precio")
    print("3. Actualizar precio de película")
    print("4. Agregar película")
    print("5. Eliminar película")
    print("6. Salir")
    print("=====================================")
#validamos la opcion
def leer_opcion():
    while True:
        try:
            opcion = int(input("Por favor ingrese una opción:\n>"))
            if 1 <= opcion <= 6:
                return opcion
            print("\nDebe seleccionar una opción válida.")
        except:
            print("\n¡Error! debes ingresar un número entero para las opciones.")
#Funcion de busqueda por el diccionaro.
def busqueda_de_pelicula(peliculas,valor):
    for k in peliculas:
        if k == valor:
            return True
    return False
def busqueda_de_cartelera(cartelera, valor):
    for k in cartelera:
        if k == valor:
            print(k)
            return k[2]
#Funcion para mostrar los cupos por genero.
def cupos_genero(peliculas,cartelera,genero):
    if busqueda_de_pelicula(peliculas,genero):
        busqueda_de_cartelera(cartelera,genero)
        print(f"El total de cupos disponibles es:{busqueda_de_cartelera(cartelera,genero)}")
    else:
        print("Genero no encontrado.")
#Funcion busqueda de precio.
def busqueda_precio(p_min,p_max):
    pass
#validaciones.
def validar_codigo(valor, peliculas):
    if valor == " ":
        return False
    if valor in peliculas:
        return False
    return True
def validar_titulo(valor):
    if valor == " ":
        return False
    return True
def validar_genero(valor):
    if valor == " ":
        return False
    return True
def validar_duracion(valor:int):
    try:
        if valor > 0:
            return True
        return False
    except:
        return False
def validar_clasificacion(valor):
    if valor.upper() in ("A","B","C"):
        return True
    return False
def validar_precio (valor):
    try:
        if valor > 0:
            return True
        return False
    except:
        return False
def validar_cupos(valor):
    try:
        if valor >= 0:
            return True
        return False
    except:
        return False
def validar_es_3d(valor):
    if valor in ("S", "N" ):
        if valor == "S":
            return True
        else:
            return False
    return -1
def validar_idioma(valor):
    if valor == " ":
        return False
    return True
#Funcion de agregar pelicula.
def agregar_pelicula(peliculas,codigo, titulo, genero, duracion, clasificacion, idioma, es_3d, precio, cupos):
    peliculas[codigo] = [titulo,genero,duracion,clasificacion,idioma, es_3d, precio, cupos]
#Estructura del menu.
while True:
    menu()
    opcion = leer_opcion()
    if opcion == 1:
        while True:
            genero = input("Por favor ingrese el genero de la película:\n>").upper().strip()
            if genero != " ":
                cupos_genero(peliculas, cartelera, genero)
                break
            else:
                print("\nDato inválido, debe insertar un género")
    elif opcion == 2:
        pass
    elif opcion == 3:
        pass
    elif opcion == 4:
        while True:
            codigo = input("\nPor favor ingrese el código de la pelicula.\n>")
            if validar_codigo(codigo):
                break
            else:
                print("Código inválido, inentelo nuevamente.")
        while True:
            titulo = input("Por favor ingrese el título de la pelicula:\n>")
            if validar_titulo(titulo):
                break
            else:
                print("\nPor favor ingrese un título válido.")
        while True:
            genero = input("\nPor favor ingrese el genero de la pelicula:\n>")
            if validar_genero(genero):
                break
            else:
                print("Por favor ingrese un genero válido")
        while True:
            duracion = int(input("\nPor favor ingrese la duración de la pelicula:\n>"))
            if validar_duracion(duracion):
                break
            else:
                print("\nDebes ingresar una cántidad válida (Número entero positivo mayor a 0).")
        while True:
            clasificacion = input("\nIngrese clasificación de la pelicula (A, B, C):\n>").upper()
            if validar_clasificacion(clasificacion):
                break
            else:
                print("Debes ingresar una clasificación válida por favor (A, B, C).")
        while True:
            idioma = input("\nIngrese el idioma de la pelicula:\n>")
            if validar_idioma(idioma):
                break
            else:
                print("Ingrese un idioma válido.")
        while True:
            es_3d = input("\n¿Es 3D? (s, n):\n>")
            if validar_es_3d(es_3d) == -1:
                print("Por favor ingresa una de las alternativas")
            if validar_es_3d(es_3d):
                break
            else:
                break
        while True:
            precio = int(input("\nIngrese el precio de la pelicula:\n>"))
            if validar_precio(precio):
                break
            else:
                print("Ingrese un número entero mayor que cero.")
        while True:
            cupos = int(input("\nIngrese la cantidad de cupos:\n>"))
            if validar_cupos(cupos):
                break
            else:
                print("Debes ingresar un número entero mayor o igual a cero.")
        agregar_pelicula(codigo, titulo, genero, duracion, clasificacion, idioma, es_3d, precio, cupos)
        print("Guardado con éxito!")
    elif opcion == 5:
        pass
    else:
        print( "Programa finalizado.")
        break