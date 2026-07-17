import flet as ft

def main(page: ft.Page):
    page.title= "Temas"

    theme = ft.Theme(
        color_scheme=ft.ColorScheme(
            primary=ft.Colors.BLUE,
            secondary=ft.Colors.GREEN,
            surface=ft.Colors.BLACK,
            on_primary=ft.Colors.WHITE,
            on_secondary=ft.Colors.WHITE,
            on_surface=ft.Colors.GREY,
        )
    )

    page.theme=theme

    page.add(
        ft.Text("Texto com tema"),
        ft.ElevatedButton("Botão com tema")
    )

ft.app(target=main)