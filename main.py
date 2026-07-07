import getpass  # Desafío Extra: Enmascarar contraseña de forma nativa
from usuario import Usuario

def menu_login():
    while True:
        print("\n==============================")
        print("      SISTEMA DE USUARIOS     ")
        print("==============================")
        print("1. Iniciar sesión")
        print("2. Salir")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            usuario = input("Usuario: ")
            # getpass oculta los caracteres de la contraseña en la terminal externa
            password = getpass.getpass("Contraseña: ") 
            
            usuario_autenticado = Usuario.validar_inicio_sesion(usuario, password)
            
            if usuario_autenticado:
                if usuario_autenticado.tipo == "ADMIN":
                    menu_admin(usuario_autenticado)
                elif usuario_autenticado.tipo == "USER":
                    menu_user(usuario_autenticado)
            else:
                print("❌ Usuario o contraseña incorrectos.")
        elif opcion == "2":
            print("¡Hasta luego!")
            break
        else:
            print("Opción inválida.")

def menu_admin(admin_session):
    while True:
        print(f"\n==============================")
        print(f"Bienvenido Administrador:\n{admin_session.usuario}")
        print("==============================")
        print("1. Registrar usuario")
        print("2. Listar usuarios")
        print("3. Buscar usuario")
        print("4. Modificar usuario")
        print("5. Eliminar usuario")
        print("6. Cerrar sesión")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            print("\n--- Registrar Usuario ---")
            username = input("Usuario: ")
            pwd = input("Contraseña: ")
            tipo = input("Tipo (ADMIN o USER): ").upper()
            if tipo in ["ADMIN", "USER"]:
                nuevo = Usuario(usuario=username, password=pwd, tipo=tipo)
                if nuevo.crear_usuario():
                    print("✅ Usuario registrado con éxito.")
            else:
                print("❌ Tipo de usuario inválido.")

        elif opcion == "2":
            print("\n--- Listado de Usuarios ---")
            lista = Usuario.obtener_listado_usuarios()
            print(f"{'ID':<5} {'Usuario':<20} {'Tipo':<10}")
            print("-" * 35)
            for u in lista:
                print(f"{u['id']:<5} {u['usuario']:<20} {u['tipo']:<10}")
            print(f"\nTotal usuarios: {len(lista)}") # Desafío Extra: Cantidad total

        elif opcion == "3":
            print("\n--- Buscar Usuario ---")
            uid = input("Ingrese el ID a buscar: ")
            u = Usuario.buscar_por_id(uid)
            if u:
                print(f"ID: {u.id}\nUsuario: {u.usuario}\nTipo: {u.tipo}")
            else:
                print("❌ Usuario no encontrado.")

        elif opcion == "4":
            print("\n--- Modificar Usuario ---")
            uid = input("Ingrese el ID a modificar: ")
            u = Usuario.buscar_por_id(uid)
            if u:
                u.usuario = input(f"Nuevo usuario ({u.usuario}): ") or u.usuario
                u.password = input("Nueva contraseña: ") or u.password
                nuevo_tipo = input(f"Nuevo tipo ADMIN/USER ({u.tipo}): ").upper()
                if nuevo_tipo in ["ADMIN", "USER"]:
                    u.tipo = nuevo_tipo
                
                if u.modificar_usuario():
                    print("✅ Usuario modificado con éxito.")
            else:
                print("❌ Usuario no encontrado.")

        elif opcion == "5":
            print("\n--- Eliminar Usuario ---")
            uid = input("Ingrese el ID a eliminar: ")
            u = Usuario.buscar_por_id(uid)
            if u:
                # Desafío Extra: Confirmar eliminación
                confirmar = input(f"¿Seguro que desea eliminar a {u.usuario}? (s/n): ").lower()
                if confirmar == 's':
                    if Usuario.eliminar_usuario(uid):
                        print("✅ Usuario eliminado.")
                else:
                    print("Operación cancelada.")
            else:
                print("❌ Usuario no encontrado.")

        elif opcion == "6":
            print("Cerrando sesión de administrador...")
            break

def menu_user(user_session):
    while True:
        print(f"\n==============================")
        print(f"Bienvenido\n\n{user_session.usuario}\n")
        print(f"Tipo de usuario:\n{user_session.tipo}")
        print("==============================")
        print("1. Cerrar sesión")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            print("Cerrando sesión...")
            break
        else:
            print("Opción inválida.")

if __name__ == "__main__":
    menu_login()