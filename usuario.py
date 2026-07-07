from conexion import Conexion
import pymysql

class Usuario:
    def __init__(self, id=None, usuario=None, password=None, tipo=None):
        self.id = id
        self.usuario = usuario
        self.password = password
        self.tipo = tipo  # 'ADMIN' o 'USER'

    @classmethod
    def validar_inicio_sesion(cls, username, password):
        obj_conexion = Conexion()
        db = obj_conexion.conectar()
        if not db:
            return None
        
        try:
            with db.cursor() as cursor:
                sql = """
                    SELECT u.id, u.usuario, u.password, r.nombre AS tipo 
                    FROM usuarios u
                    JOIN roles r ON u.tipo_usuario = r.id
                    WHERE u.usuario = %s AND u.password = %s
                """
                cursor.execute(sql, (username, password))
                resultado = cursor.fetchone()
                
                if resultado:
                    return cls(
                        id=resultado['id'], 
                        usuario=resultado['usuario'], 
                        password=resultado['password'], 
                        tipo=resultado['tipo']
                    )
        except pymysql.MySQLError as e:
            print(f"Error en el login: {e}")
        finally:
            obj_conexion.cerrar()
        return None

    def crear_usuario(self):
        if self._existe_usuario(self.usuario):
            print("⚠️ El nombre de usuario ya existe.")
            return False

        obj_conexion = Conexion()
        db = obj_conexion.conectar()
        try:
            with db.cursor() as cursor:
                cursor.execute("SELECT id FROM roles WHERE nombre = %s", (self.tipo,))
                rol_id = cursor.fetchone()['id']

                sql = "INSERT INTO usuarios (usuario, password, tipo_usuario) VALUES (%s, %s, %s)"
                cursor.execute(sql, (self.usuario, self.password, rol_id))
                db.commit()
                return True
        except pymysql.MySQLError as e:
            print(f"Error al registrar usuario: {e}")
            return False
        finally:
            obj_conexion.cerrar()

    @staticmethod
    def obtener_listado_usuarios():
        obj_conexion = Conexion()
        db = obj_conexion.conectar()
        usuarios = []
        try:
            with db.cursor() as cursor:
                # Modificado: Leemos directo de usuarios. Si tipo_usuario es número, mostrará el número.
                sql = "SELECT id, usuario, tipo_usuario AS tipo FROM usuarios"
                cursor.execute(sql)
                usuarios = cursor.fetchall()
        except pymysql.MySQLError as e:
            print(f"❌ Error al listar usuarios: {e}")
        finally:
            obj_conexion.cerrar()
        return usuarios
    
    @classmethod
    def buscar_por_id(cls, user_id):
        obj_conexion = Conexion()
        db = obj_conexion.conectar()
        try:
            with db.cursor() as cursor:
                # Modificado: Buscamos directo en la tabla usuarios
                sql = "SELECT id, usuario, password, tipo_usuario AS tipo FROM usuarios WHERE id = %s"
                cursor.execute(sql, (user_id,))
                res = cursor.fetchone()
                if res:
                    return cls(res['id'], res['usuario'], res['password'], str(res['tipo']))
        except pymysql.MySQLError as e:
            print(f"❌ Error al buscar usuario: {e}")
        finally:
            obj_conexion.cerrar()
        return None

    @staticmethod
    def eliminar_usuario(user_id):
        obj_conexion = Conexion()
        db = obj_conexion.conectar()
        try:
            with db.cursor() as cursor:
                sql = "DELETE FROM usuarios WHERE id = %s"
                cursor.execute(sql, (user_id,))
                db.commit()
                return True
        except pymysql.MySQLError as e:
            print(f"Error al eliminar usuario: {e}")
            return False
        finally:
            obj_conexion.cerrar()

    def _existe_usuario(self, username):
        obj_conexion = Conexion()
        db = obj_conexion.conectar()
        try:
            with db.cursor() as cursor:
                cursor.execute("SELECT id FROM usuarios WHERE usuario = %s", (username,))
                return cursor.fetchone() is not None
        finally:
            obj_conexion.cerrar()