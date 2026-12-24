import json
from pprint import pprint
from tokenize import tokenize

import requests

# # Регистрация пользователя
# response = requests.post(
#     'http://127.0.0.1:8000/api/v1/user/register',
#     json={
#         'first_name': 'Юрий',
#         'last_name': 'Юрьев',
#         'email': 'Yuriev@mail.ru',
#         'password':'SecurePass126!',
#         'phone': '+779037778899'
#     }
# )
# print(response.status_code)
# print(response.json())

# # Подтверждение адреса пользователя (is_active = True)
# response = requests.post(
#     'http://127.0.0.1:8000/api/v1/user/register/confirm',
#     json={
#         'email': 'Yuriev@mail.ru',
#         'token': '0f7ffc8bbee55b8f597',
#     }
# )
# print(response.status_code)
# print(response.json())


# # Авторизация пользователя
# response = requests.post(
#     'http://127.0.0.1:8000/api/v1/user/login',
#     json={
#         'email': 'Yuriev@mail.ru',
#         'password':'SecurePass126!',
#     }
# )
# print(response.status_code)
# print(response.json())

# # Получение данных пользователя
# response = requests.get(
#     'http://127.0.0.1:8000/api/v1/user/details',
#     headers={'Authorization': 'Token 30b06fd5024e1e6801a6c2aa5ce411984cf3bf76'}
# )
# print(response.status_code)
# print(response.json())

# # Изменение данных пользователя
# response = requests.post(
#     'http://127.0.0.1:8000/api/v1/user/details',
#     headers={'Authorization': 'Token fe8726359721b96e790412091c69ce07c36771d7'},
#     json={
#         'middle_name': 'Юрьевич',
#         'company': 'Home 5',
#         'position': 'Помощник главного менеджера по закупкам',
#     }
# )
# print(response.status_code)
# print(response.json())

# # Получение данных пользователя
# response = requests.get(
#     'http://127.0.0.1:8000/api/v1/user/details',
#     headers={'Authorization': 'Token fe8726359721b96e790412091c69ce07c36771d7'}
# )
# print(response.status_code)
# print(response.json())

# # Сброс пароля пользователя
# response = requests.post(
#     'http://127.0.0.1:8000/api/v1/user/password_reset',
#     json={
#         'email': 'Petrov_2@mail.ru',
#     }
# )
# print(response.status_code)
# print(response.json())

# # Восстановление пароля пользователя
# response = requests.post(
#     'http://127.0.0.1:8000/api/v1/user/password_reset/confirm',
#     json={
#         'email': 'Petrov_2@mail.ru',
#         'password': 'SecurePass123!',
#         'token': 'd2440b69cc71eccf9ac731155e6acd63ca8829',
#     }
# )
# print(response.status_code)
# print(response.json())

# # Создать новый контакт
# response = requests.post(
#     'http://127.0.0.1:8000/api/v1/user/contact',
#     headers={'Authorization': 'Token fe8726359721b96e790412091c69ce07c36771d7'},
#     json={
#         'city': 'Москва',
#         'street': 'Щелковское шоссе',
#         'house': 1,
#         'apartment': 5,
#     }
# )
# print(response.status_code)
# print(response.json())

# # Редактировать контакт
# response = requests.put(
#     'http://127.0.0.1:8000/api/v1/user/contact',
#     headers={'Authorization': 'Token 9b042befdf48e5b601985c8bd325c366eb9a5413'},
#     json={
#         'id': '7',
#         'city': 'Москва',
#         'street': 'Щелковское шоссе',
#         'house': '1',
#         'structure': '1',
#         'building': '1',
#         'apartment': '8',
#     }
# )
# print(response.status_code)
# print(response.json())

# # Удалить контакт
# response = requests.delete(
#     'http://127.0.0.1:8000/api/v1/user/contact',
#     headers={'Authorization': 'Token fe8726359721b96e790412091c69ce07c36771d7'},
#     json={
#         'items': '1,2'
#     }
# )
# print(response.status_code)
# print(response.json())


# # Получить контакт
# response = requests.get(
#     'http://127.0.0.1:8000/api/v1/user/contact',
#     headers={'Authorization': 'Token fe8726359721b96e790412091c69ce07c36771d7'},
# )
# print(response.status_code)
# print(response.json())

# # Получить список магазинов
# response = requests.get(
#     'http://127.0.0.1:8000/api/v1/shops',
# )
# print(response.status_code)
# print(response.json())

# # Получить список категорий
# response = requests.get(
#     'http://127.0.0.1:8000/api/v1/categories',
# )
# print(response.status_code)
# pprint(response.json())

# # Поиск товаров
# response = requests.get(
#     'http://127.0.0.1:8000/api/v1/products',
#     params={
#         'shop_id': 1,
#         'category_id': 1
#     }
# )
# print(response.status_code)
# pprint(response.json())

# # Добавить товары в корзину
# response = requests.post(
#     'http://127.0.0.1:8000/api/v1/basket',
#     headers={
#         'Content-Type': 'application/x-www-form-urlencoded',
#         'Authorization': 'Token fe8726359721b96e790412091c69ce07c36771d7'
#     },
#     data={
#         'items': json.dumps([
#             # { "product_info": 2, "quantity": 2 },
#             { "product_info": 14, "quantity": 5 },
#             { "product_info": 1, "quantity": 12, }
#         ])
#     }
# )
# print(response.status_code)
# print(response.json())

# # Получить содержимое корзины
# response = requests.get(
#     'http://127.0.0.1:8000/api/v1/basket',
#     headers={
#         'Content-Type': 'application/x-www-form-urlencoded',
#         'Authorization': 'Token fe8726359721b96e790412091c69ce07c36771d7'
#     },
# )
# print(response.status_code)
# pprint(response.json())

# # Редактировать количество товаров в корзине
# response = requests.put(
#     'http://127.0.0.1:8000/api/v1/basket',
#     headers={
#         'Content-Type': 'application/x-www-form-urlencoded',
#         'Authorization': 'Token fe8726359721b96e790412091c69ce07c36771d7'
#     },
#     data={
#         'items': json.dumps([
#             { "id": 6, "quantity": 4 },
#             { "id": 7, "quantity": 10, }
#         ])
#     }
# )
# print(response.status_code)
# pprint(response.json())

# # Удалить товары из корзины
# response = requests.delete(
#     'http://127.0.0.1:8000/api/v1/basket',
#     headers={'Authorization': 'Token fe8726359721b96e790412091c69ce07c36771d7'},
#     data={'items': '3,4'}
# )

# # Получить заказы пользователя
# response = requests.get(
#     'http://127.0.0.1:8000/api/v1/order',
#     headers={
#         'Content-Type': 'application/x-www-form-urlencoded',
#         'Authorization': 'Token fe8726359721b96e790412091c69ce07c36771d7'
#     },
# )
# print(response.status_code)
# pprint(response.json())

# # Разместить заказы пользователя
# response = requests.post(
#     'http://127.0.0.1:8000/api/v1/order',
#     headers={
#         'Content-Type': 'application/x-www-form-urlencoded',
#         'Authorization': 'Token fe8726359721b96e790412091c69ce07c36771d7'
#     },
#
#     data={
#         'id': '2',
#         'contact': '3'
#     }
# )
# print(response.status_code)
# pprint(response.json())


# # Получить з заказы пользователя
# response = requests.get(
#     'http://127.0.0.1:8000/api/v1/order',
#     headers={
#         'Content-Type': 'application/x-www-form-urlencoded',
#         'Authorization': 'Token fe8726359721b96e790412091c69ce07c36771d7'
#     },
# )
# print(response.status_code)
# pprint(response.json())

# # Регистрация пользователя - партнера
# response = requests.post(
#     'http://127.0.0.1:8000/api/v1/user/register',
#     json={
#         'first_name': 'Олег',
#         'last_name': 'Олегов',
#         'middle_name': 'Олегович',
#         'email': 'olegov@mail.ru',
#         'password':'SecurePass888!',
#         'phone': '+779037778888',
#         'type': 'shop',
#     }
# )
# print(response.status_code)
# print(response.json())

# # Подтверждение адреса пользователя (is_active = True)
# response = requests.post(
#     'http://127.0.0.1:8000/api/v1/user/register/confirm',
#     json={
#         'email': 'olegov@mail.ru',
#         'token': '5509d79277f661c0b1dc4d24333',
#     }
# )
# print(response.status_code)
# print(response.json())

# # Авторизация пользователя
# response = requests.post(
#     'http://127.0.0.1:8000/api/v1/user/login',
#     json={
#         'email': 'olegov@mail.ru',
#         'password':'SecurePass888!',
#     }
# )
# print(response.status_code)
# print(response.json())

# # Получить статус партнера
# response = requests.get(
#     'http://127.0.0.1:8000/api/v1/partner/state',
#     headers={
#         'Content-Type': 'application/x-www-form-urlencoded',
#         'Authorization': 'Token 5cb42cb66a7d3f6efbd159d4b172f98f06439f66'
#     },
# )
# print(response.status_code)
# pprint(response.json())

# # Обновить статус партнера
# response = requests.post(
#     'http://127.0.0.1:8000/api/v1/partner/state',
#     headers={
#         'Content-Type': 'application/x-www-form-urlencoded',
#         'Authorization': 'Token 5cb42cb66a7d3f6efbd159d4b172f98f06439f66'
#     },
#     data={'state': 'off'}
# )
# print(response.status_code)
# pprint(response.json())

# # обновить прайс партнера
# response = requests.post(
#     'http://127.0.0.1:8000/api/v1/partner/update',
#     headers={'Authorization': 'Token 5cb42cb66a7d3f6efbd159d4b172f98f06439f66'},
#     json={
#         'url': 'https://raw.githubusercontent.com/Ostanin72/storeorders/main/data/shop1.yaml',
#     }
# )
# print(response.status_code)
# print(response.json())

# # Получить сформированные заказы
# response = requests.get(
#     'http://127.0.0.1:8000/api/v1/partner/orders',
#     headers={
#         'Content-Type': 'application/x-www-form-urlencoded',
#         'Authorization': 'Token 5cb42cb66a7d3f6efbd159d4b172f98f06439f66'
#     },
# )
# print(response.status_code)
# pprint(response.json())
