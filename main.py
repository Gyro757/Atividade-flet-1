import flet as ft


def main(page: ft.Page):
    page.title = "Lista de Tarefas"
    page.padding = 20

    task_input = ft.TextField(
        label="Digite o nome da tarefa",
        hint_text="Ex.: Estudar Python",
        autofocus=True,
        expand=True,
    )

    tasks_list = ft.Column(spacing=8)

    def toggle_done(tile: ft.ListTile):
        done = getattr(tile, "done", False)
        tile.done = not done

        # Pega o texto atual do título
        text_value = tile.title.value if isinstance(tile.title, ft.Text) else str(tile.title)

        if tile.done:
            tile.leading = ft.Icon(ft.Icons.CHECK_BOX)
            tile.title = ft.Text(
                text_value,
                style=ft.TextStyle(decoration=ft.TextDecoration.LINE_THROUGH),
            )
        else:
            tile.leading = ft.Icon(ft.Icons.CHECK_BOX_OUTLINE_BLANK)
            tile.title = ft.Text(text_value)

        page.update()

    def add_task(e):
        text = (task_input.value or "").strip()
        if not text:
            return

        tile = ft.ListTile(
            title=ft.Text(text),
            leading=ft.Icon(ft.Icons.CHECK_BOX_OUTLINE_BLANK),
        )
        tile.done = False
        tile.on_click = lambda e, t=tile: toggle_done(t)

        tasks_list.controls.append(tile)

        task_input.value = ""
        task_input.focus()
        page.update()

    add_button = ft.ElevatedButton("Adicionar", on_click=add_task)
    task_input.on_submit = add_task

    page.add(
        ft.Text("Minha lista de tarefas", size=20, weight=ft.FontWeight.BOLD),
        ft.Row([task_input, add_button], spacing=10),
        ft.Divider(),
        ft.Text("Tarefas adicionadas:", weight=ft.FontWeight.BOLD),
        tasks_list,
    )


ft.app(target=main)