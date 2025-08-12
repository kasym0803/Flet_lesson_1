import flet as ft
import datetime


def main(page: ft.Page):

    now_time = datetime.datetime.now()
    times_hour = now_time.hour

    if times_hour >= 6 and times_hour < 12:
        greeting = "Доброе утро"
    elif times_hour >=12 and times_hour < 18:
        greeting = "Добрый день"
    elif times_hour >=18 and times_hour < 24:
        greeting = "Добрый вечер"
    else:
        greeting = "Добрый ночи"

    text_hello_world = ft.Text(greeting)
    name_input_button = ft.TextField(label="Введите имя:")


    def on_click_button(_):
        name = name_input_button.value.strip()
        print(name)

        if name:
            text_hello_world.value = greeting + ", " + name
            name_input_button.value = ""
            green_button.text = "Поздороваться снова"
        else:
            text_hello_world.value = "Введите коректное значение"
        page.update()

    green_button = ft.ElevatedButton("Поздороваться снова",on_click=on_click_button)

    page.add(text_hello_world, name_input_button, green_button)


ft.app(target=main, view=ft.WEB_BROWSER)


