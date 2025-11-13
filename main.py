import asyncio
import flet as ft

class TimerState:
    def __init__(self):
        self.initial = 0
        self.remaining = 0
        self.running = False
        self.task = None

async def run_timer(page, timer_state, time_text, progress_bar):
    timer_state.running = True
    while timer_state.remaining > 0 and timer_state.running:
        await asyncio.sleep(1)
        timer_state.remaining -= 1
        time_text.value = f"{timer_state.remaining} sec"
        progress_bar.value = timer_state.remaining / timer_state.initial
        page.update()
    timer_state.running = False

def timer_view(page, timer_state, title):
    time_input = ft.TextField(label="Start time (seconds)", width=200)
    time_text = ft.Text("0 sec", size=30)
    progress_bar = ft.ProgressBar(width=300, value=0)

    def start_click(e):
        if not time_input.value.isnumeric():
            return
        if not timer_state.running:
            timer_state.initial = int(time_input.value)
            timer_state.remaining = timer_state.initial
            time_text.value = f"{timer_state.remaining} sec"
            progress_bar.value = 1
            page.update()
            timer_state.task = page.run_task(
                run_timer, page, timer_state, time_text, progress_bar
            )

    def pause_click(e):
        timer_state.running = False

    def reset_click(e):
        timer_state.running = False
        timer_state.remaining = timer_state.initial
        if timer_state.initial > 0:
            time_text.value = f"{timer_state.initial} sec"
            progress_bar.value = 1
        else:
            time_text.value = "0 sec"
            progress_bar.value = 0
        page.update()

    return ft.Column(
        alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.Text(title, size=40, weight="bold"),
            time_input,
            ft.Row(
                controls=[
                    ft.ElevatedButton("Start", on_click=start_click),
                    ft.ElevatedButton("Pause", on_click=pause_click),
                    ft.ElevatedButton("Reset", on_click=reset_click),
                ]
            ),
            time_text,
            progress_bar,
        ],
    )

def main(page: ft.Page):

    timers = {
        "timer1": TimerState(),
        "timer2": TimerState(),
        "timer3": TimerState(),
    }

    body = ft.Container()

    drawer = ft.Container(
        bgcolor="#eeeeee",
        width=200,
        padding=20,
        visible=False,
        content=ft.Column(
            controls=[
                ft.Text("Timers", size=20, weight="bold"),
                ft.ElevatedButton("Timer 1", on_click=lambda e: open_timer("timer1", "Timer 1")),
                ft.ElevatedButton("Timer 2", on_click=lambda e: open_timer("timer2", "Timer 2")),
                ft.ElevatedButton("Timer 3", on_click=lambda e: open_timer("timer3", "Timer 3")),
            ]
        )
    )

    def toggle_drawer(e):
        drawer.visible = not drawer.visible
        page.update()

    def open_timer(key, title):
        body.content = timer_view(page, timers[key], title)
        drawer.visible = False
        page.update()

    page.appbar = ft.AppBar(
        title=ft.Text("Multi Countdown Timer"),
        leading=ft.TextButton("Menu", on_click=toggle_drawer)
    )

    main_layout = ft.Row(
        controls=[drawer, body],
        expand=True
    )

    page.add(main_layout)
    open_timer("timer1", "Timer 1")

ft.app(target=main)
