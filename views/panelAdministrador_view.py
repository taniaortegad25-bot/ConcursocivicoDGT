import flet as ft

class PanelAdministradorView(ft.Column):
    def __init__(self, page: ft.Page):
        super().__init__(
            spacing=20,
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )
        self.page = page

        self.controls = [
            ft.Text('Panel de Administración', size=24, weight=ft.FontWeight.BOLD),
            ft.Text('Bienvenido al sistema de gestión de alumnos y disciplinas', size=16),
            ft.ElevatedButton(
                'Gestionar Alumnos',
                icon=ft.Icons.PERSON,
                on_click=lambda _: page.go('/alumnos'),
                style=ft.ButtonStyle(padding=15),
            ),
            ft.ElevatedButton(
                'Gestionar Disciplinas',
                icon=ft.Icons.SCHOOL,
                on_click=lambda _: page.go('/disciplinas'),
                style=ft.ButtonStyle(padding=15),
            ),
        ]
