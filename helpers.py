import string
import random
import allure
import requests
import api
from data import ORDER_TEST_DATA


@allure.step("Сгенерировать случайную строку длиной {length} символов")
def generate_random_string(length):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length))


@allure.step("Создать тестовые данные курьера (пустое поле: {empty_field})")
def generate_new_courier_personal_data(empty_field=None):
    courier_data = {
        "login": generate_random_string(10),
        "password": generate_random_string(10),
        "firstName": generate_random_string(10)
    }
    if empty_field is not None:
        courier_data[empty_field] = ''
    return courier_data


@allure.step("Сформировать данные для входа из учетных данных курьера")
def create_login_data(courier_data):
    return {
        'login': courier_data['login'],
        'password': courier_data['password']
    }


@allure.step("Выполнить вход курьера и получить идентификатор")
def login_courier(courier_data):
    login_data = create_login_data(courier_data)
    login_response = api.login_courier(login_data)
    return login_response.json().get('id')


@allure.step("Подготовить тестового курьера (зарегистрирован: {register})")
def create_courier(register=False):
    courier_data = generate_new_courier_personal_data()
    if register:
        api.create_courier(courier_data)
    return courier_data


@allure.step("Удалить тестового курьера по учетным данным")
def delete_courier(courier_data):
    courier_id = login_courier(courier_data)
    try:
        api.delete_courier(courier_id)
    except requests.exceptions.RequestException as e:
        print(f"Ошибка при удалении курьера: {e}")


@allure.step("Подготовить данные заказа (цвет: {color})")
def order_data(color=None):
    data = ORDER_TEST_DATA["base"].copy()
    
    if color is None:
        return data
    
    if isinstance(color, list):
        data["color"] = color
        return data
    
    if color == "":
        color = "EMPTY"
    
    if color in ORDER_TEST_DATA["colors"]:
        color_value = ORDER_TEST_DATA["colors"][color]
        if color_value:  
            data["color"] = [c.strip() for c in color_value.split(',')]
        else:
            data["color"] = []
    else:
        available_colors = list(ORDER_TEST_DATA["colors"].keys())
        raise ValueError(
            f"Неизвестный вариант цвета: '{color}'. "
            f"Доступные варианты: {available_colors}"
        )
    
    return data