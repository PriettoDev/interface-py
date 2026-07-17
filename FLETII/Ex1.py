import flet as ft

def main(page: ft.Page):
    page.title = "Estilização"
    page.add(
        ft.Text("Texto com cor", color="blue"),
        ft.ElevatedButton("Botão com cor", bgcolor="green", color="white")
    )
ft.app(target=main)