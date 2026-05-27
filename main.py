from conexion import create_connection

#Función para crear la tabla si no existe
def crear_tabla(conexion):

    cursor = conexion.cursor()

    query = """
    CREATE TABLE IF NOT EXISTS alumnos (
        id SERIAL PRIMARY KEY,
        carnet VARCHAR(15) UNIQUE NOT NULL,
        nombre VARCHAR(100) NOT NULL,
        apellido VARCHAR(100) NOT NULL,
        carrera VARCHAR(150),
        email VARCHAR(150),
        telefono VARCHAR(20),
        fecha_registro DATE DEFAULT CURRENT_DATE
    );
    """
    cursor.execute(query)
    conexion.commit()

    cursor.close()

def menu():
    #Configuración de credenciales
    HOST = "localhost"
    DATABASE = "tarea1"
    USER = "postgres"
    PASSWORD = "su_contraseña"
    PORT = 5432
    
    #Se abre la conexión una sola vez
    conexion = create_connection(HOST, DATABASE, USER, PASSWORD, PORT)
    
    if conexion is None:
        print("No se pudo iniciar el sistema. Revisa tu base de datos.")
        return

    #Construimos la tabla antes de abrir el menú
    crear_tabla(conexion)

    #El menú interactivo
    while True:

        print("\n========== MENÚ ==========")
        print("1. Agregar alumno")
        print("2. Modificar datos de un alumno por carnet")
        print("3. Listar todos los alumnos")
        print("4. Eliminar alumno por carnet")
        print("5. Salir")
        
        opcion = input("Seleccione una opción: ")
        cursor = conexion.cursor()

        #======== OPCIÓN 1: AGREGAR ALUMNO ===========
        if opcion == "1":
            print("\n=== AGREGAR NUEVO ALUMNO ===")

            carnet = input("Carnet: ")
            nombre = input("Nombre: ")
            apellido = input("Apellido: ")
            carrera = input("Carrera: ")
            email = input("Email: ")
            telefono = input("Teléfono: ") 
            
            query = """
                INSERT INTO alumnos (carnet, nombre, apellido, carrera, email, telefono) 
                VALUES (%s, %s, %s, %s, %s, %s);
            """
            valores = (carnet, nombre, apellido, carrera, email, telefono)
            cursor.execute(query, valores)

            conexion.commit()
            print("ALUMNO AGREGADO")

        #=========== OPCIÓN 2: MODIFICAR ALUMNO ==============
        elif opcion == "2":
            print("\n=== MODIFICAR ALUMNO ===")
            carnet = input("Ingrese el CARNET del alumno a modificar: ")
            
            #Se piden los nuevos datos
            print("Ingrese los nuevos datos (presione Enter si no desea cambiar algún campo):")
            nuevo_nombre = input("Nuevo Nombre: ")
            nuevo_apellido = input("Nuevo Apellido: ")
            nueva_carrera = input("Nueva Carrera: ")
            nuevo_email = input("Nuevo Email: ")
            nuevo_telefono = input("Nuevo Teléfono: ")
            
            #Se usa COALESCE y NULLIF para mantener el dato original si se envía vacío
            query = """
                UPDATE alumnos 
                SET 
                    nombre = COALESCE(NULLIF(%s, ''), nombre),
                    apellido = COALESCE(NULLIF(%s, ''), apellido),
                    carrera = COALESCE(NULLIF(%s, ''), carrera),
                    email = COALESCE(NULLIF(%s, ''), email),
                    telefono = COALESCE(NULLIF(%s, ''), telefono)
                WHERE carnet = %s;
            """
            valores = (nuevo_nombre, nuevo_apellido, nueva_carrera, nuevo_email, nuevo_telefono, carnet)
            cursor.execute(query, valores)

            conexion.commit()

            print("ALUMNO ACTUALIZADO")
            
        #============== OPCIÓN 3: LISTAR ALUMNOS ================
        elif opcion == "3":
            print("\n=== LISTADO DE ALUMNOS ===")
            query = "SELECT * FROM alumnos;"
            cursor.execute(query)
            filas = cursor.fetchall()
            
            if filas:
                for fila in filas:
                    #Se separa en variables individuales
                    id_al, carnet, nombre, apellido, carrera, email, tel, fecha = fila
                    
                    #Se imprimen los datos
                    print(f"Carnet: {carnet} | Nombre: {nombre} {apellido} | Carrera: {carrera} | Email: {email} | Teléfono: {tel} | Registro: {fecha}")
            else:
                print("No hay alumnos registrados en la base de datos.")

        #=============== OPCIÓN 4: ELIMINAR ALUMNO ===================
        elif opcion == "4":
            print("\n=== ELIMINAR ALUMNO ===")
            carnet_eliminar = input("Carnet del alumno que desea eliminar: ")
            
            query = "DELETE FROM alumnos WHERE carnet = %s;"
            cursor.execute(query, (carnet_eliminar,))

            conexion.commit()
            print("ALUMNO ELIMINADO")

        #===================== OPCIÓN 5: SALIR =========================
        elif opcion == "5":
            print("\nSaliendo del sistema...")
            break # Esto rompe el ciclo while y salta a la línea de cerrar conexión

        #===================== OPCIÓN INVÁLIDA ==========================
        else:
            print("\nOpción inválida. Por favor, ingrese un número del 1 al 5.")
        cursor.close()

    #Se cierra la conexión de forma segura solo cuando el bucle termine (al elegir 5)
    conexion.close()
    print("Conexión a la base de datos cerrada correctamente.")

# Ejecutamos la función
if __name__ == "__main__":
    menu()