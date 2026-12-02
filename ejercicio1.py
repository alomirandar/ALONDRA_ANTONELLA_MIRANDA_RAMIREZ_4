def validar_Titulo(titulo):
    titulo_Limpio = titulo.strip()
    return len(titulo_Limpio) >= 2

def validar_Duracion(duracion):
    return isinstance(duracion, int) and duracion >= 2

def validar_Reproducciones(reproducciones):
    return isinstance(reproducciones, int) and reproducciones > 0

def mostrar_menu():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Agregar canción")
    print("2. Buscar canción")
    print("3. Eliminar canción")
    print("4. Actualizar favoritas")
    print("5. Mostrar canciones")
    print("6. Salir")
    print("=====================================")

def leer_opcion():
    while True:
        try:
            opcion = int(input("Seleccione una opción (1-6): "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Error: Debe ingresar un número entre 1 y 6.")
        except ValueError:
            print("Error: Entrada inválida. Por favor, ingrese un número entero.")
            
def agregar_Cancion(Playlist):
    print("\n--- AGREGAR NUEVA CANCIÓN ---")
    
    titulo = input("Titulo: ")
    if not validar_Titulo(titulo):
        print("Error: El titulo no puede estar vacío y debe tener al menos 2 caracteres.")
        return

    try:
        duracion = int(input("Duracion: "))
        if not validar_Duracion(duracion):
            print("Error: La duración debe ser un número entero mayor o igual a 2.")
            return
    except ValueError:
        print("Error: La duración debe ser un número entero válido.")
        return

    try:
        reproducciones = int(input("Reproducciones: "))
        if not validar_Reproducciones(reproducciones):
            print("Error: Las reproducciones deben ser un número entero mayor que 0.")
            return
    except ValueError:
        print("Error: Las reproducciones deben ser un número entero válido.")
        return

    nueva_Cancion = {
        "titulo": titulo.strip(),
        "duracion": duracion,
        "reproducciones": reproducciones,
        "popular": False
    }
    Playlist.append(nueva_Cancion)
    print(f"¡Canción '{nueva_Cancion['titulo']}' agregada exitosamente!")

def Buscar_Cancion(Playlist, titulo_Buscar):
    for indice in range(len(Playlist)):
        if Playlist[indice]["titulo"] == titulo_Buscar:
            return indice
    return -1    

def eliminar_Cancion(Playlist):
    if len(Playlist) == 0:
        print("\nLa Playlist está vacía. No hay canciones para eliminar.")
        return

    titulo = input("\nIngrese el titulo exacto de la canción a eliminar: ")
    indice = Buscar_Cancion(Playlist, titulo)

    if indice != -1:
        Playlist.pop(indice)
        print(f"La canción '{titulo}' ha sido eliminada exitosamente.")
    else:
        print(f"La canción '{titulo}' no se encuentra registrada..")

def actualizar_(Playlist):
    for cancion in Playlist:
        if cancion["reproducciones"] >= 100:
            cancion["popular"] = True
        else:
            cancion["popular"] = False

def mostrar_Canciones(Playlist):
    actualizar_(Playlist)
    
    if len(Playlist) == 0:
        print("\nLa playlist está vacía. No hay canciones para mostrar.")
        return

    print("\n=== LISTA DE CANCIONES ===")
    for cancion in Playlist:
        estado = "POPULAR" if cancion["popular"] else "ESTÁNDAR"
        print(f"Titulo: {cancion['titulo']}")
        print(f"Duración: {cancion['duracion']}")
        print(f"Reproducciones: {cancion['reproducciones']}")
        print(f"Estado: {estado}")
        print("--------------------------------------------")     

def main():
    Playlist = []
    
    while True:
        mostrar_menu()
        opcion = leer_opcion()

        if opcion == 1:
          agregar_Cancion(Playlist)
          
        elif opcion == 2:
           titulo_Buscar = input("\nIngrese el titulo exacto de la canción a Buscar: ")
           indice = Buscar_Cancion(Playlist, titulo_Buscar)
                    
           if indice != -1:
              cancion = Playlist[indice]
              estado = "FAVORITA" if cancion["popular"] else "NO FAVORITA"
              print(f"\nCanción encontrada en la posición {indice + 1}:")
              print(f"titulo: {cancion['titulo']}")
              print(f"Duración: {cancion['duracion']}")
              print(f"Reproducciones: {cancion['reproducciones']}")
              print(f"Estado: {estado}")
           else:
              print(f"La canción '{titulo_Buscar}' no se encuentra registrada.")

        elif opcion == 3:
                    eliminar_Cancion(Playlist)
        
        elif opcion == 4:
            actualizar_(Playlist)
            print("\nEl estado de popularidad de todas las canciones ha sido actualizado.")
        
        elif opcion == 5:
            agregar_Cancion(Playlist)
        
        elif opcion == 6:
            print("\nGracias por usar el sistema. Vuelva Pronto")
            break

if __name__ == "__main__":
    main()       