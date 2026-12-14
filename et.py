albumes = {
    'AL001': ['Tierra y Mar' , 'Los Porteños' , 'rock' , 2018, 'SonidoSur', True],
    'AL002': ['Noche Eterna', 'Dark Room', 'metal', 2020, 'NightLabel', False],
    'AL003': ['Pop Hits 2022', 'Varios', 'pop', 2022, 'GlobalBeats', False],
    'AL004': ['Alma Latina', 'C. Reyes', 'salsa', 2019, 'RitmoVIVO', True],
    'AL005': ['Jazz en Casa', 'The Blue Trio', 'jazz', 2021, 'BlueNote', False],
    'AL006': ['Electronica 5.0', 'DJ Phantom', 'electronica', 2023, 'waveSound', False],
}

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



    def opcion(leer_opcion):
        int(input("ingrese una opcion: (1-6)"))
        if leer_opcion == 1:
            print("ingrese la copia de genero")
        if leer_opcion == 2:
            print("ingrese el rango de precio del album")
        if leer_opcion == 3:
            print("ingrese un nuevo precio del álbum")
        if leer_opcion == 4:
            print("agregue un álbum nuevo")
        if leer_opcion == 5:
            print("Elimine un álbum")
        if leer_opcion == 6:
            print("usted puede salir")


def copias_genero(albumes, catalogo, genero):
     print("ingrese el nombre de genero musical").strip().lower()
     
                





        