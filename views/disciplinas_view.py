import flet as ft
from controller.disciplinas_controller import DisciplinaController

class DisciplinasView(ft.Column):
    def __init__(self, page: ft.Page):
        super().__init__(spacing=16, expand=True)
        self.page = page
        self.controller = DisciplinaController(self)
        self.lista_disciplinas = ft.Column(scroll=ft.ScrollMode.AUTO, expand=True)

        btn_agregar = ft.IconButton(
            icon=ft.Icons.ADD,
            icon_color=ft.colors.GREEN,
            tooltip='Agregar disciplina',
            on_click=self.abrir_dialogo_agregar,
        )

        self.controls = [
            ft.Row(
                [
                    ft.Text('Disciplinas registradas', size=16, weight=ft.FontWeight.W_500),
                    btn_agregar,
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            ),
            ft.Divider(),
            self.lista_disciplinas,
        ]

        self.actualizar_lista_disciplinas()

    def actualizar_lista_disciplinas(self):
        disciplinas = self.controller.obtener_disciplinas()
        self.lista_disciplinas.controls.clear()

        if not disciplinas:
            self.lista_disciplinas.controls.append(
                ft.Container(
                    content=ft.Text('No hay disciplinas registradas', italic=True, color=ft.colors.GREY),
                    alignment=ft.alignment.center,
                    padding=20,
                )
            )
        else:
            for id_disc, nombre in disciplinas:
                self.lista_disciplinas.controls.append(
                    ft.Card(
                        content=ft.Container(
                            content=ft.Row(
                                [
                                    ft.Text(nombre, size=16, expand=True),
                                    ft.IconButton(
                                        icon=ft.Icons.EDIT,
                                        icon_color=ft.colors.BLUE,
                                        tooltip='Editar',
                                        on_click=lambda e, id=id_disc, nom=nombre: self.abrir_dialogo_editar(id, nom),
                                    ),
                                    ft.IconButton(
                                        icon=ft.Icons.DELETE,
                                        icon_color=ft.colors.RED,
                                        tooltip='Eliminar',
                                        on_click=lambda e, id=id_disc, nom=nombre: self.confirmar_eliminar(id, nom),
                                    ),
                                ],
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            ),
                            padding=15,
                        ),
                        margin=ft.margin.symmetric(vertical=4),
                    )
                )

        self.update()

    def abrir_dialogo_agregar(self, e):
        txt_nombre = ft.TextField(label='Nombre de la nueva disciplina', autofocus=True)

        def guardar(_):
            self.controller.registrar_disciplina(txt_nombre.value)
            self._cerrar_dialogo(dialogo)

        dialogo = ft.AlertDialog(
            modal=True,
            title=ft.Text('Agregar disciplina'),
            content=txt_nombre,
            actions=[
                ft.TextButton('Cancelar', on_click=lambda _: self._cerrar_dialogo(dialogo)),
                ft.ElevatedButton('Guardar', icon=ft.Icons.SAVE, on_click=guardar),
            ],
            actions_alignment=ft.MainAxisAlignment.END,
        )
        self._abrir_dialogo(dialogo)

    def abrir_dialogo_editar(self, id_disciplina, nombre_actual):
        txt_nuevo_nombre = ft.TextField(label='Nuevo nombre', value=nombre_actual, autofocus=True)

        def guardar(_):
            self.controller.modificar_disciplina(id_disciplina, txt_nuevo_nombre.value)
            self._cerrar_dialogo(dialogo)

        dialogo = ft.AlertDialog(
            modal=True,
            title=ft.Text('Editar disciplina'),
            content=txt_nuevo_nombre,
            actions=[
                ft.TextButton('Cancelar', on_click=lambda _: self._cerrar_dialogo(dialogo)),
                ft.ElevatedButton('Actualizar', icon=ft.Icons.EDIT, on_click=guardar),
            ],
            actions_alignment=ft.MainAxisAlignment.END,
        )
        self._abrir_dialogo(dialogo)

    def confirmar_eliminar(self, id_disciplina, nombre):
        def eliminar(_):
            self.controller.eliminar_disciplina(id_disciplina)
            self._cerrar_dialogo(dialogo)

        dialogo = ft.AlertDialog(
            modal=True,
            title=ft.Text('Eliminar disciplina'),
            content=ft.Text(f"¿Seguro que deseas eliminar '{nombre}'?"),
            actions=[
                ft.TextButton('Cancelar', on_click=lambda _: self._cerrar_dialogo(dialogo)),
                ft.ElevatedButton('Eliminar', icon=ft.Icons.DELETE, bgcolor=ft.colors.RED, color=ft.colors.WHITE, on_click=eliminar),
            ],
            actions_alignment=ft.MainAxisAlignment.END,
        )
        self._abrir_dialogo(dialogo)

    def mostrar_mensaje(self, mensaje, es_error=False):
        color = ft.colors.RED if es_error else ft.colors.GREEN
        self.page.snack_bar = ft.SnackBar(content=ft.Text(mensaje, color=ft.colors.WHITE), bgcolor=color)
        self.page.snack_bar.open = True
        self.page.update()

    def limpiar_formulario_disciplina(self):
        pass

    def _abrir_dialogo(self, dialogo):
        self.page.dialog = dialogo
        dialogo.open = True
        self.page.update()

    def _cerrar_dialogo(self, dialogo):
        dialogo.open = False
        self.page.update()
