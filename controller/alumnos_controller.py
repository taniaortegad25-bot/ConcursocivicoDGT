from models.Alumno import Alumno
from models.Alumno_dao import AlumnoDAO
from models.Disciplina_dao import DisciplinaDAO

class AlumnosController:
    def __init__(self, vista):
        self.vista = vista
        self.dao = AlumnoDAO()
        self.dao_disciplina = DisciplinaDAO()

    def obtener_disciplinas(self):
        return self.dao_disciplina.listar_todos()

    def _crear_disciplina(self, nombre_disciplina):
        id_disc = self.dao.obtener_id_disciplina(nombre_disciplina)
        if not id_disc:
            self.dao_disciplina.insertar(nombre_disciplina)
            id_disc = self.dao.obtener_id_disciplina(nombre_disciplina)
        return id_disc

    def registrar_alumno(self, nombre, matricula, nss, plantel, calificacion, disciplina):
        if not nombre or not matricula or not nss or not plantel or calificacion is None or not disciplina:
            self.vista.mostrar_mensaje("Error: Todos los campos son obligatorios.", es_error=True)
            return

        try:
            calificacion_num = int(calificacion)
            disciplina_obj = self._crear_disciplina(disciplina)
        except (TypeError, ValueError):
            self.vista.mostrar_mensaje("Error: Calificación o disciplina inválidas.", es_error=True)
            return

        alumno_objeto = Alumno(
            nombre=nombre.strip(),
            matricula=matricula.strip(),
            nss=nss.strip(),
            plantel=plantel.strip(),
            calificacion=calificacion_num,
            disciplina=disciplina_obj,
        )

        try:
            self.dao.insertar(alumno_objeto)
            self.vista.mostrar_mensaje("¡Alumno registrado con éxito!")
            self.vista.limpiar_formulario_alumno()
        except Exception as e:
            self.vista.mostrar_mensaje(f"Error al guardar en la base de datos: {e}", es_error=True)

    def modificar_alumno(self, id_alumno, nombre, matricula, nss, plantel, calificacion, disciplina):
        try:
            calificacion_num = int(calificacion)
            disciplina_obj = self._crear_disciplina(disciplina)
        except (TypeError, ValueError):
            self.vista.mostrar_mensaje("Error: Calificación o disciplina inválidas.", es_error=True)
            return

        alumno_objeto = Alumno(
            nombre=nombre.strip(),
            matricula=matricula.strip(),
            nss=nss.strip(),
            plantel=plantel.strip(),
            calificacion=calificacion_num,
            disciplina=disciplina_obj,
        )

        try:
            self.dao.modificar(alumno_objeto)
            self.vista.mostrar_mensaje("¡Alumno actualizado correctamente!")
            self.vista.actualizar_lista_alumnos()
        except Exception as e:
            self.vista.mostrar_mensaje(f"Error al modificar: {e}", es_error=True)

    def eliminar_alumno(self, matricula):
        try:
            self.dao.eliminar(matricula)
            self.vista.mostrar_mensaje("¡Alumno eliminado con éxito!")
            self.vista.actualizar_lista_alumnos()
        except Exception as e:
            self.vista.mostrar_mensaje(f"Error al eliminar: {e}", es_error=True)

    def obtener_alumnos(self, filtro_disciplina=None):
        if filtro_disciplina and filtro_disciplina != "todas":
            return self.dao.listar_por_disciplina(filtro_disciplina)
        return self.dao.listar_todos()
