import sqlite3
from Models.Alumnos import Alumno

class AlumnoDAO:
    def __init__(self):
        self.db_name = 'concurso_dgeti.db'

    def _obtener_id_disciplina(self, disciplina):
        with sqlite3.connect(self.db_name) as conexion:
            cursor = conexion.cursor()
            cursor.execute('SELECT id_disciplina FROM disciplinas WHERE nombre = ?', (disciplina,))
            resultado = cursor.fetchone()
            return resultado[0] if resultado else None

    def insertar(self, alumno_objeto):
        try:
            with sqlite3.connect(self.db_name) as conexion:
                cursor = conexion.cursor()
                id_disc = self._obtener_id_disciplina(alumno_objeto.disciplina)
                cursor.execute('''
                    INSERT INTO alumnos (matricula, nombre, nss, plantel, calificacion, id_disciplina)
                    VALUES (?, ?, ?, ?, ?, ?)
                ''', (
                    alumno_objeto.matricula,
                    alumno_objeto.nombre,
                    alumno_objeto.nss,
                    alumno_objeto.plantel,
                    alumno_objeto.calificacion,
                    id_disc,
                ))
                conexion.commit()
        except sqlite3.IntegrityError:
            raise Exception('El número de matrícula ya existe, intenta con otro')

    def modificar(self, alumno_objeto):
        with sqlite3.connect(self.db_name) as conexion:
            cursor = conexion.cursor()
            cursor.execute('''
                UPDATE alumnos
                SET nombre = ?, nss = ?, plantel = ?, calificacion = ?, id_disciplina = ?
                WHERE matricula = ?
            ''', (
                alumno_objeto.nombre,
                alumno_objeto.nss,
                alumno_objeto.plantel,
                alumno_objeto.calificacion,
                self._obtener_id_disciplina(alumno_objeto.disciplina),
                alumno_objeto.matricula,
            ))
            conexion.commit()

    def eliminar(self, matricula):
        with sqlite3.connect(self.db_name) as conexion:
            cursor = conexion.cursor()
            cursor.execute('DELETE FROM alumnos WHERE matricula = ?', (matricula,))
            conexion.commit()

    def listar_todos(self):
        with sqlite3.connect(self.db_name) as conexion:
            conexion.row_factory = sqlite3.Row
            cursor = conexion.cursor()
            cursor.execute('''
                SELECT a.matricula, a.nombre, a.nss, a.plantel, a.calificacion, d.nombre as disciplina
                FROM alumnos a
                JOIN disciplinas d ON a.id_disciplina = d.id_disciplina
                ORDER BY a.nombre ASC
            ''')
            return cursor.fetchall()

    def listar_por_disciplina(self, id_disciplina):
        with sqlite3.connect(self.db_name) as conexion:
            conexion.row_factory = sqlite3.Row
            cursor = conexion.cursor()
            cursor.execute('''
                SELECT a.matricula, a.nombre, a.nss, a.plantel, a.calificacion, d.nombre as disciplina
                FROM alumnos a
                JOIN disciplinas d ON a.id_disciplina = d.id_disciplina
                WHERE a.id_disciplina = ?
                ORDER BY a.nombre ASC
            ''', (id_disciplina,))
            return cursor.fetchall()
