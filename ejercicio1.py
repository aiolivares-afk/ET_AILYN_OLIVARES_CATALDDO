def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese una opcion: \n"))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Debe seleccionar una opcion valida \n")
        except ValueError:
            print("Debe seleccionar una opcion valida \n")


def copias_genero(genero, libros, prestamos):
    total_copias = 0
    genero_buscar = genero.strip().lower()

    for codigo, datos_libros in libros.items():
        genero_libro = datos_libros[2].strip().lower()
        if genero_libro == genero_buscar:
            if codigo in prestamos:
                total_copias += prestamos[codigo][1]
   
    print(f"El total de copias disponibles es: {total_copias}\n") 


def busqueda_multas(multa_min, multa_max, libros, prestamos):
    resultados = []

    for codigo, datos_prestamo in prestamos.items():
        multa = datos_prestamo[0]
        copias = datos_prestamo[1]

        if multa_min <= multa <= multa_max and copias > 0:
            if codigo in libros:
                titulo = libros[codigo][0]
                resultados.append(f"{titulo}---{codigo}")
                              
    if resultados: 
        resultados.sort()
        print(f"Los libros encontrados son: {resultados} \n")
    else: 
        print("No hay libros en ese rango de multa. \n")

def buscar_codigo(codigo, diccionario):
    codigo_upper = codigo.strip().upper()
    for cod in diccionario.keys():
        if cod.upper() == codigo_upper:
            return True
    return False

def actualizar_multa(codigo, nueva_multa, prestamos):
    if buscar_codigo(codigo, prestamos):
        codigo_upper = codigo.strip().upper()

        for cod in prestamos.keys():
            if cod.upper() == codigo_upper:
                prestamos[cod][0] = nueva_multa
                return True
    return False
    
def validar_codigo_nuevo(codigo, libros, prestamos):
    if not codigo or codigo.isspace(): return False
    if buscar_codigo(codigo, libros) or buscar_codigo(codigo, prestamos): return False
    return True

def validar_texto(texto):
    return bool(texto and not texto.isspace())

def validar_anio(anio):
    try: 
        return int(anio) > 0
    except ValueError:
        return False
    
def validar_novedad(es_novedad):
    return es_novedad.strip().lower() in ['s', 'n']

def validar_numero_positivo(numero):
    try:
        return int(numero) > 0
    except ValueError:
        return False
    
def validar_numero_cero_positivo(numero):
    try:
        return int(numero) >= 0
    except ValueError:
        return False
    
def agregar_libro(codigo, titulo, autor, genero, anio, editorial, es_novedad, precio_multa, copias_disponibles, libros, prestamos):
    codigo_key = codigo.strip().upper()

    if buscar_codigo(codigo_key, libros):
        return False
    
    novedad_bool = True if es_novedad.strip().lower() == 's' else False

    libros[codigo_key] = [titulo.strip(), autor.strip(), genero.strip(), int(anio), editorial.strip(), novedad_bool]
    prestamos[codigo_key] = [int(precio_multa), int(copias_disponibles)]
    return True


def eliminar_libro(codigo, libros, prestamos):
    if buscar_codigo(codigo, libros):
        codigo_upper = codigo.strip().upper()
        llave_borrar = None
        for cod in libros.keys():
            if cod.upper() == codigo_upper:
                llave_borrar = cod
                break
        
        if llave_borrar:
            del libros[llave_borrar]
            if llave_borrar in prestamos:
                del prestamos[llave_borrar]
            return True
    return False

def main():
    libros = {
        'L001': ['Sombras del Sur', 'A. Rojas', 'novela', 2019, 'AndesPress', False],
        'L002': ['Python en Ruta', 'M. Diaz', 'tecnología', 2023, 'CodeBooks', True],
        'L003': ['Mar y Viento', 'C. Silva', 'poesía', 2017, 'Litoral', False],
        'L004': ['Historia Breve', 'J. Pérez', 'historia', 2015, 'Cronos', False],
        'L005': ['Mundos Lejanos', 'L. Torres', 'ciencia ficción', 2021, 'Orión', True],
        'L006': ['Cocina Simple', 'R. Soto', 'cocina', 2018, 'Sabores', False],
    }

    prestamos = {
        'L001': [500, 4],
        'L002': [700, 0],
        'L003': [300, 10],
        'L004': [400, 2],
        'L005': [600, 1],
        'L006': [350, 6],
    }

    while True:
        print(" ========== MENÚ PRINCIPAL ========== \n")
        print("1. Copias por género\n")
        print("2. Búsqueda de libros por rango de multa\n")
        print("3. Actualizar multa de libro\n")
        print("4. Agregar libro\n")
        print("5. Eliminar libro\n")
        print("6. Salir\n")
        print("=====================================\n")

        opcion = leer_opcion()

        if opcion == 1:
            genero = input("Ingrese genero a consultar: ")
            copias_genero(genero, libros, prestamos)

        elif opcion == 2:
            while True:
                try:
                    multa_min = int(input("Ingrese multa minima: "))
                    multa_max = int(input("Ingrese multa maxima: "))
                    if multa_min >= 0 and multa_max >= 0 and multa_min <= multa_max:
                        busqueda_multas(multa_min, multa_max, libros, prestamos)
                        break
                    else:
                        print("Valores invalidos deben ser positivos y el mínimo sea menor o igual al máximo. \n")
                except ValueError:
                    print("Debe ingresar números válidos. \n") 

        elif opcion == 3:
            continuar = 's'
            while continuar.lower() == 's':
                codigo = input("Ingrese codigo del libro: ")
                try: 
                    nueva_multa = int(input("Ingrese nueva multa: "))
                    if nueva_multa > 0:
                        if actualizar_multa(codigo, nueva_multa, prestamos):
                            print("Multa actualizada \n")
                        else: 
                            print("El codigo no existe \n")
                    else: 
                        print("La multa debe ser un entero positivo \n")
                except ValueError:
                    print("La multa debe ser un valor numerico \n")

                continuar = input("¿Desea actualizar otra multa (s/n)?: \n")

        elif opcion == 4:
            codigo = input("Ingrese codigo del libro: ")
            if not validar_codigo_nuevo(codigo, libros, prestamos):
                print("Error: El codigo es inválido o ya existe \n")
                continue

            titulo = input("Ingrese titulo: ")
            if not validar_texto(titulo):
                print("Error: El titulo no puede estar vacio: \n")
                continue

            autor = input("Ingrese autor: ")
            if not validar_texto(autor):
                print("Error: El autor no puede estar vacio: \n")
                continue

            genero = input("Ingrese genero: ")
            if not validar_texto(genero):
                print("Error: El genero no puede estar vacio. \n")
                continue

            anio = input("Ingrese anio de publicacion: ")
            if not validar_anio(anio):
                print("Error: El anio debe ser un numero entero mayor que cero. \n")
                continue

            editorial = input("Ingrese editorial: ")
            if not validar_texto(editorial):
                print("Error: La editorial no puede estar vacia. \n")
                continue

            es_novedad = input("¿Es novedad? (s/n): ")
            if not validar_novedad(es_novedad):
                print("Error: Debe ingresar 's' o 'n'. \n")
                continue

            precio_multa = input("Ingrese precio de multa: ")
            if not validar_numero_positivo(precio_multa):
                print("Error: El precio de la multa debe ser un entero mayor que cero. \n")
                continue

            copias = input("Ingrese copias disponibles: ")
            if not validar_numero_cero_positivo(copias):
                print("Error: Las copias deben ser un numero entero mayor o igual a cero \n")
                continue

            if agregar_libro(codigo, titulo, autor, genero, anio, editorial, es_novedad, precio_multa, copias, libros, prestamos):
                print("Libro agregado \n")
            else:
                print("El codigo ya existe \n")

        elif opcion == 5:
            codigo = input("Ingrese codigo del libro a eliminar: ")
            if eliminar_libro(codigo, libros, prestamos):
                print("Libro eliminado con éxito \n")
            else: 
                print("El codigo no existe \n")
        
        elif opcion == 6:
            print("Programa finalizado \n")
            break

if __name__ == "__main__":
    main()
    