import flet as ft
from controller.alumnos_controller import AlumnoController

class AlumnosView(ft.Column):
    def __init__(self, page: ft.Page):
        super().__init__(spacing=16, expand=True)
        self.page = page
        self.controller = AlumnoController(self)
        self.lista_alumnos = ft.Column(scroll=ft.ScrollMode.AUTO, expand=True)

        btn_agregar = ft.IconButton(
            icon=ft.Icons.ADD,
            icon_color=ft.colors.GREEN,
            tooltip='Agregar alumno',
            on_click=self.abrir_dialogo_agregar,
        )

        self.controls = [
            ft.Row(
                [
                    ft.Text('Alumnos registrados', size=16, weight=ft.FontWeight.W_500),
                    btn_agregar,
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            ),
            ft.Divider(),
            self.lista_alumnos,
        ]

        self.actualizar_lista_alumnos()

    def actualizar_lista_alumnos(self):
        alumnos = self.controller.obtener_alumnos()
        self.lista_alumnos.controls.clear()

        if not alumnos:
            self.lista_alumnos.controls.append(
                ft.Container(
                    content=ft.Text('No hay alumnos registrados', italic=True, color=ft.colors.GREY),
                    alignment=ft.alignment.center,
                    padding=20,
                )
            )
        else:
            for alumno in alumnos:
                self.lista_alumnos.controls.append(
                    ft.Card(
                        content=ft.Container(
                            content=ft.Row(
                                [
                                    ft.Column(
                                        [
                                            ft.Text(f"{alumno['nombre']}", size=16, weight=ft.FontWeight.W_500),
                                            ft.Text(f"Matrícula: {alumno['matricula']}"),
                                            ft.Text(f"Disciplina: {alumno['disciplina']}"),
                                        ],
                                        expand=True,
                                    ),
                                    ft.IconButton(
                                        icon=ft.Icons.EDIT,
                                        icon_color=ft.colors.BLUE,
                                        tooltip='Editar',
                                        on_click=lambda e, m=alumno['matricula']: self.abrir_dialogo_editar(m),
                                    ),
                                    ft.IconButton(
                                        icon=ft.Icons.DELETE,
                                        icon_color=ft.colors.RED,
                                        tooltip='Eliminar',
                                        on_click=lambda e, m=alumno['matricula'], n=alumno['nombre']: self.confirmar_eliminar(m, n),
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
        opciones = self.controller.obtener_disciplinas()
        if not opciones:
            self.mostrar_mensaje('Agrega primero al menos una disciplina.', es_error=True)
            return

        txt_matricula = ft.TextField(label='Matrícula', autofocus=True)
        txt_nombre = ft.TextField(label='Nombre completo')
        txt_nss = ft.TextField(label='NSS')
        txt_plantel = ft.TextField(label='Plantel')
        txt_calificacion = ft.TextField(label='Calificación', keyboard_type=ft.KeyboardType.NUMBER)
        dropdown_disciplina = ft.Dropdown(
            label='Disciplina',
            options=[ft.dropdown.Option(d) for d in opciones],
            width=300,
        )

        def guardar(_):
            self.controller.registrar_alumno(
                txt_matricula.value,
                txt_nombre.value,
                txt_nss.value,
                txt_plantel.value,
                txt_calificacion.value,
                dropdown_disciplina.value,
            )
            self._cerrar_dialogo(dialogo)

        dialogo = ft.AlertDialog(
            modal=True,
            title=ft.Text('Agregar alumno'),
            content=ft.Column([
                txt_matricula,
                txt_nombre,
                txt_nss,
                txt_plantel,
                txt_calificacion,
                dropdown_disciplina,
            ]),
            actions=[
                ft.TextButton('Cancelar', on_click=lambda _: self._cerrar_dialogo(dialogo)),
                ft.ElevatedButton('Guardar', icon=ft.Icons.SAVE, on_click=guardar),
            ],
            actions_alignment=ft.MainAxisAlignment.END,
        )
        self._abrir_dialogo(dialogo)

    def abrir_dialogo_editar(self, matricula):
        alumno = self.controller.obtener_alumno(matricula)
        if not alumno:
            self.mostrar_mensaje('Alumno no encontrado.', es_error=True)
            return

        txt_matricula = ft.TextField(label='Matrícula', value=alumno['matricula'], disabled=True)
        txt_nombre = ft.TextField(label='Nombre completo', value=alumno['nombre'])
        txt_nss = ft.TextField(label='NSS', value=alumno['nss'])
        txt_plantel = ft.TextField(label='Plantel', value=alumno['plantel'])
        txt_calificacion = ft.TextField(label='Calificación', value=str(alumno['calificacion']), keyboard_type=ft.KeyboardType.NUMBER)
        opciones = self.controller.obtener_disciplinas()
        dropdown_disciplina = ft.Dropdown(
            label='Disciplina',
            options=[ft.dropdown.Option(d) for d in opciones],
            value=alumno['disciplina'],
            width=300,
        )

        def guardar(_):
            self.controller.modificar_alumno(
                txt_matricula.value,
                txt_nombre.value,
                txt_nss.value,
                txt_plantel.value,
                txt_calificacion.value,
                dropdown_disciplina.value,
            )
            self._cerrar_dialogo(dialogo)

        dialogo = ft.AlertDialog(
            modal=True,
            title=ft.Text('Editar alumno'),
            content=ft.Column([
                txt_matricula,
                txt_nombre,
                txt_nss,
                txt_plantel,
                txt_calificacion,
                dropdown_disciplina,
            ]),
            actions=[
                ft.TextButton('Cancelar', on_click=lambda _: self._cerrar_dialogo(dialogo)),
                ft.ElevatedButton('Actualizar', icon=ft.Icons.EDIT, on_click=guardar),
            ],
            actions_alignment=ft.MainAxisAlignment.END,
        )
        self._abrir_dialogo(dialogo)

    def confirmar_eliminar(self, matricula, nombre):
        def eliminar(_):
            self.controller.eliminar_alumno(matricula)
            self._cerrar_dialogo(dialogo)

        dialogo = ft.AlertDialog(
            modal=True,
            title=ft.Text('Eliminar alumno'),
            content=ft.Text(f"¿Seguro que deseas eliminar a {nombre}?"),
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

    def _abrir_dialogo(self, dialogo):
        self.page.dialog = dialogo
        dialogo.open = True
        self.page.update()

    def _cerrar_dialogo(self, dialogo):
        dialogo.open = False
        self.page.update()
