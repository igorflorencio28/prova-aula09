import flet as ft

def main(page: ft.Page):
    page.title = "Gerenciador de Tarefas"
    page.theme_mode = "dark"

    titulo = ft.Text("Bem-vindo ao Gerenciador de Tarefas", size=22, weight="bold")

    lista_tarefas = ft.Column(
        spacing=8,
        alignment=ft.MainAxisAlignment.START,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER
    )

    def add_task(e):
        texto = new_task.value.strip()
        if texto:
            cb = ft.Checkbox(label=texto)
            caixa = ft.Container(
                content=cb,
                width=new_task.width,
                padding=ft.padding.symmetric(vertical=4, horizontal=8),
                alignment=ft.alignment.center
            )
            lista_tarefas.controls.append(caixa)
            new_task.value = ""
            page.update()

    new_task = ft.TextField(
        hint_text="Insira uma tarefa",
        width=360,
        on_submit=add_task
    )

    new_button = ft.ElevatedButton("Adicionar", on_click=add_task)

    conteudo = ft.Column(
        controls=[
            titulo,
            ft.Column(
                controls=[
                    new_task,
                    ft.Row(controls=[new_button], alignment=ft.MainAxisAlignment.CENTER)
                ],
                spacing=10,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER
            ),
            ft.Text("", height=8),
            lista_tarefas
        ],
        spacing=16,
        alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        expand=True
    )

    page.add(conteudo)

ft.app(target=main)
