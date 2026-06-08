import flet as ft
from views.panelAdministrador_view import PanelAdministradorView
from views.alumnos_view import AlumnosView
from views.disciplinas_view import DisciplinasView
from Models.database import crear_tablas

def main(page: ft.Page):
    page.title = 'App Concurso Cívico - DGETI'
    page.window_width = 900
    page.window_height = 680
    page.theme_mode = ft.ThemeMode.LIGHT
    page.theme = ft.Theme(color_scheme_seed='#6E1132')

    crear_tablas()

    def route_change(e):
        ruta = page.route
        page.views.clear()

        if ruta == '/':
            page.views.append(
                ft.View(
                    route='/',
                    controls=[PanelAdministradorView(page)],
                    scroll=ft.ScrollMode.AUTO,
                )
            )
        elif ruta == '/alumnos':
            page.views.append(
                ft.View(
                    route='/alumnos',
                    controls=[AlumnosView(page)],
                    scroll=ft.ScrollMode.AUTO,
                )
            )
        elif ruta == '/disciplinas':
            page.views.append(
                ft.View(
                    route='/disciplinas',
                    controls=[DisciplinasView(page)],
                    scroll=ft.ScrollMode.AUTO,
                )
            )

        page.update()

    page.on_route_change = route_change
    page.go('/')

ft.app(target=main)
