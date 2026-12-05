import flet as ft
import time
import datetime

def main(page: ft.Page):
    page.title = "ChronoPy"
    page.bgcolor = "#000000"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    lbl_hora_sombra = ft.Text("00:00:00", size=50, weight=ft.FontWeight.BOLD, color="#00A8FF")
    lbl_hora = ft.Text("00:00:00", size=50, weight=ft.FontWeight.BOLD, color="white")
    lbl_hora_con_sombra = ft.Stack(
        controls=[
            ft.Container(content=lbl_hora_sombra, left=2, top=2),
            lbl_hora,
        ],
        width=340,
        height=70,
    )
    lbl_fecha = ft.Text("", size=14, color="#88CCFF")
    lbl_resumen = ft.Text("AGENDA: Sin notas", size=12, color="#FFFF00")

    def actualizar_resumen():
        lbl_resumen.value = "AGENDA: Sin notas"

    actualizar_resumen()

    # Vista Reloj
    v_reloj = ft.Column([lbl_hora_con_sombra, lbl_fecha, lbl_resumen], alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER)

    lbl_estado = ft.Text("ALARMA: Apagada", size=14, color="white")

    def toggle_al(e):
        lbl_estado.value = "ALARMA: Encendida" if lbl_estado.value == "ALARMA: Apagada" else "ALARMA: Apagada"
        page.update()

    btn_alarma = ft.ElevatedButton("ALARMA", on_click=toggle_al)
    btn_reloj = ft.ElevatedButton("RELOJ", on_click=lambda e: mostrar("reloj"))
    btn_crono = ft.ElevatedButton("CRONOMETRO", on_click=lambda e: mostrar("crono"))
    btn_tempo = ft.ElevatedButton("TEMPORIZADOR", on_click=lambda e: mostrar("tempo"))

    v_alarma = ft.Column([lbl_estado, btn_alarma], alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER, visible=False)
    v_crono = ft.Column([ft.Text("CRONOMETRO", size=20, color="white")], alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER, visible=False)
    v_tempo = ft.Column([ft.Text("TEMPORIZADOR", size=20, color="white")], alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER, visible=False)

    def mostrar(nombre):
        v_reloj.visible = (nombre == "reloj")
        v_alarma.visible = (nombre == "alarma")
        v_crono.visible = (nombre == "crono")
        v_tempo.visible = (nombre == "tempo")
        page.update()

    menu = ft.Row([btn_reloj, btn_alarma, btn_crono, btn_tempo], alignment=ft.MainAxisAlignment.CENTER)

    page.add(v_reloj, v_alarma, v_crono, v_tempo, menu)

    def actualizar():
        while True:
            ahora = time.localtime()
            lbl_hora.value = time.strftime("%H:%M:%S", ahora)
            lbl_hora_sombra.value = lbl_hora.value
            lbl_fecha.value = time.strftime("%d / %m / %Y", ahora)
            page.update()
            time.sleep(1)

    import threading
    threading.Thread(target=actualizar, daemon=True).start()

ft.app(target=main)
