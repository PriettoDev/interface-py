import flet as ft

def main(page: ft.Page):
    page.title = "Cores e fontes"

    page.add(
        ft.Text("Texto vermelho", color="red", size=20),
        ft.Text("Texto azul e negrito", color="blue", weight="bold", size=24),
        ft.Text("Texto verde e itálico", color="green", italic=True, size=18)
    )

ft.app(target=main)