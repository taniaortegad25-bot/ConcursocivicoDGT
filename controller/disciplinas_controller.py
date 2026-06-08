from Models.Disciplinas_dao import DisciplinaDAO

class DisciplinaController:
    def __init__(self, vista):
        self.vista = vista
        self.dao = DisciplinaDAO()

    def registrar_disciplina(self, nombre):
        if not nombre or nombre.strip() == '':
            self.vista.mostrar_mensaje('Error: El nombre de la disciplina no puede estar vacío.', es_error=True)
            return

        try:
            self.dao.insertar(nombre.strip())
            self.vista.mostrar_mensaje(f"Disciplina '{nombre.strip()}' registrada con éxito!")
            self.vista.actualizar_lista_disciplinas()
        except Exception as e:
            self.vista.mostrar_mensaje(f'Error al guardar en la base de datos: {e}', es_error=True)

    def modificar_disciplina(self, id_disciplina, nuevo_nombre):
        if not nuevo_nombre or nuevo_nombre.strip() == '':
            self.vista.mostrar_mensaje('Error: El nuevo nombre no puede estar vacío.', es_error=True)
            return

        try:
            self.dao.modificar(id_disciplina, nuevo_nombre.strip())
            self.vista.mostrar_mensaje('Disciplina actualizada correctamente!')
            self.vista.actualizar_lista_disciplinas()
        except Exception as e:
            self.vista.mostrar_mensaje(f'Error al modificar: {e}', es_error=True)

    def eliminar_disciplina(self, id_disciplina):
        try:
            self.dao.eliminar(id_disciplina)
            self.vista.mostrar_mensaje('¡Disciplina eliminada con éxito!')
            self.vista.actualizar_lista_disciplinas()
        except Exception as e:
            self.vista.mostrar_mensaje(f'Error al eliminar: {e}', es_error=True)

    def obtener_disciplinas(self):
        return self.dao.listar_todos()
