import usuarios.conexion as conexion

connect = conexion.conectar()
database = connect[0]
crusor = connect[1]

class Nota:
    def __init__(self, usuario_id, titulo= "", descripcion=""):
        self.usuario_id = usuario_id
        self.titulo = titulo
        self.descripcion = descripcion

    def guardar(self):
        sql = "INSERT INTO notas VALUES(null, %s, %s, %s, NOW())"
        nota = (self.usuario_id, self.titulo, self.descripcion)


        crusor.execute(sql, nota)
        database.commit()


        return [crusor.rowcount, self]

    
    def listar(self):

        sql = f"SELECT * FROM notas WHERE usuario_id ={self.usuario_id}"

        crusor.execute(sql)
        result = crusor.fetchall()

        return result
    
    def eliminar(self):
        sql = f"DELETE FROM notas WHERE usuario_id = {self.usuario_id} AND titulo LIKE '%{self.titulo}%'"

        crusor.execute(sql)
        database.commit()

        return [crusor.rowcount, self]

