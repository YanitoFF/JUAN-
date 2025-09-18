import flet as ft
import math

def main(page: ft.Page):
    page.title = "Claculadora Simple"
    page.bgcolor = ft.Colors.INDIGO_ACCENT_400

    # Titulo
    titulo = ft.Text(
        "🐱‍👤 Calculadora Basica",
        size=28,
        color=ft.Colors.PINK_ACCENT_700
        text_align="center",
        weight="bold"
    )

    # Entradas
    num1 = ft.TextField(
        label="Numero 1",
        width=200,
        text_style=ft.TextStyle(color=ft.Colors.PINK_ACCENT_700)
    )
    num2 = ft.TextField(
        label="Numero 2",
        width=200,
        text_style=ft.TextStyle(color=ft.Colors.PINK_ACCENT_700)
    )
    resultado = ft.Text(
        value="Resultado: ",
        size=20,
        color=ft.Colors.PINK_ACCENT_700,
        text_align="center"
    )

    # Label informativo mejorado
    info = ft.Container(
        content=ft.Text(
            "🐱‍🐉 Para el boton Porcentaje: el campo de arriba es el numero base y el de abajo es el porcentaje (%) que quieres calcular.",
            size=13,
            color=ft.Colors.DEEP_ORANGE_400,
            text_align="center",
            italic=True,
            max_lines=2,
            overflow="clip"
        ),
        alignment=ft.alignment.center,
        width=400,
        padding=5
    )

    # Funcion para mostrar el resultado
    def mostrar_resultaado(valor):
        resultado.value = f"Resultado: (valor)"
        page.update()

    # Funciones de opraciones
    def suma(e):
        try:
            res = float(num1.value) + float(num2.value)
            mostrar_resultado(res)
        except:
            mostrar_resultaado("Error")

    def resta(e):
        try:
            res = float(num1.value) - float(num2.value)
            mostrar_resultado(res)
        except:
            mostrar_resultaado("Error")

    def multiplicacion(e):
        try:
            res = float(num1.value) * float (num2.value)
            mostrar_resultaado(res)
        except:
            mostrar_resultaado("Error")

    def division(e):
        try:
            if float(num2.value) == 0:
                mostrar_resultaado("Division por cero")
            else:
                res = float(num1.value) / float(num2.value)
                mostrar_resultaado(res)
        except:
            mostrar_resultaado("Error")

    def porcentaje(e):
        try:
            res = (float(num1.value) * float(num2.value)) / 100
            mostrar_resultaado(res)
        except:
            mostrar_resultaado("Error")

    def raiz_cuadrada(e):
        try:
            res1 = math.sqrt(float(num1,value))
            res2 = math.sqrt(float(num2.value))
            mostrar_resultaado(f"√{num1.value}={s1:.2f} √{num2.value}={res2:.2f}")
        except:
            mostrar_resultaado("Error")

    # Layout general, todo centrado