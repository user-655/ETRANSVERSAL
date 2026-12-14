
albumes = {
    'AL001': ['Tierra y Mar' , 'Los Porteños' , 'rock' , 2018, 'SonidoSur', True],
    'AL002': ['Noche Eterna', 'Dark Room', 'metal', 2020, 'NightLabel', False],
    'AL003': ['Pop Hits 2022', 'Varios', 'pop', 2022, 'GlobalBeats', False],
    'AL004': ['Alma Latina', 'C. Reyes', 'salsa', 2019, 'RitmoVIVO', True],
    'AL005': ['Jazz en Casa', 'The Blue Trio', 'jazz', 2021, 'BlueNote', False],
    'AL006': ['Electronica 5.0', 'DJ Phantom', 'electronica', 2023, 'waveSound', False],
}

def agregar_album():
        codigo = input("Ingrese el código del álbum: ")
        nombre = input("Ingrese el nombre del álbum: ")
        artista = input("Ingrese el nombre del artista: ")
        genero = input("Ingrese el género del álbum: ")
        anio = int(input("Ingrese el año de lanzamiento: "))
        discografica = input("Ingrese la discográfica: ")
        disponible = input("¿Está disponible? (True/False): ").strip().lower() == 'true'
        
        albumes[codigo] = [nombre, artista, genero, anio, discografica, disponible]
        
        precio = float(input("Ingrese el precio del álbum: "))
        stock = int(input("Ingrese la cantidad en stock: "))
        
        catalogo[codigo] = [precio, stock]
        
        print(f"Álbum '{nombre}' agregado exitosamente.")
catalogo = {
    'AL001': [9990, 8],
    'AL002': [11990,0],
    'AL003': [7990, 15],
    'AL004': [9990, 4],
    'AL005': [13990, 2],
    'AL006': [8990, 7]
}

def leer_opcion():

    print("=========== MENU PRINCIPAL ==========")
    print("1.- Copias por genero")
    print("2.- Busqueda de álbumes por rango de precio")
    print("3.- Actualizar precio del álbum")
    print("4.- Agregar álbum")
    print("5.- Eliminar álbum")
    print("6.- Salir")
    
    opt = int(input("Ingrese una opción: (1-6): "))
    leer_opcion(opt)

def copias_genero(albumes, catalogo, genero):
    total_copias = 0   

    for codigo, datos in albumes.items():
        if datos[2].lower() == genero.lower():
            total_copias += catalogo[codigo][1]  

def busqueda_precio(catalogo, albumes, p_min, p_max):
    resultados = []
    for codigo, datos in catalogo.items():
        precio = datos[0]
        if p_min <= precio <= p_max:
            resultados.append((codigo, albumes[codigo][0], precio))
    return resultados

def actualizar_precio(catalogo, codigo, nuevo_precio):
    if codigo in catalogo:
        catalogo[codigo][0] = nuevo_precio
        print(f"Precio del álbum '{albumes[codigo][0]}' actualizado a {nuevo_precio}.")
    else:
        print("Código de álbum no encontrado.")

def buscar_codigo(albumes, catalogo, codigo):
    if codigo in albumes:
        datos_album = albumes[codigo]
        precio, stock = catalogo[codigo]
        print(f"Código: {codigo}")
        print(f"Nombre: {datos_album[0]}")
        print(f"Artista: {datos_album[1]}")
        print(f"Género: {datos_album[2]}")
        print(f"Año: {datos_album[3]}")
        print(f"Discográfica: {datos_album[4]}")
        print(f"Disponible: {'Sí' if datos_album[5] else 'No'}")
        print(f"Precio: {precio}")
        print(f"Stock: {stock}")
    else:
        print("Código de álbum no encontrado.")

    def nuevo_precio(catalogo, codigo, nuevo_precio):
        if codigo in catalogo:
            catalogo[codigo][0] = nuevo_precio
            print(f"Precio del álbum '{albumes[codigo][0]}' actualizado a {nuevo_precio}.")
        else:
            print("Código de álbum no encontrado.")

    return actualizar_precio(catalogo, codigo, nuevo_precio)

buscar_codigo(albumes, catalogo, 'AL001')
actualizar_precio(catalogo, 'AL001', 10990)








    

                





        