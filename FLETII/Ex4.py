import flet as ft

def main(page: ft.Page):
    page.title = "Avançado"

    page.add(
        ft.Text("Texto personalizado", color=ft.Colors.YELLOW, weight=ft.FontWeight.BOLD),
        ft.ElevatedButton(
            "Botão personalizado",
            bgcolor=ft.Colors.ORANGE,
            color=ft.Colors.WHITE
        )
    )

ft.app(target=main)