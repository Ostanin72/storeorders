from tokenize import tokenize

import requests

# # Регистрация пользователя
# response = requests.post(
#     'http://127.0.0.1:8000/api/v1/user/register',
#     json={
#         'first_name': 'Сидор',
#         'last_name': 'Сидоров',
#         'email': 'Sidorov@mail.ru',
#         'password':'SecurePass12!',
#     }
# )
# print(response.status_code)
# print(response.json())

# # Подтверждение адреса пользователя (is_active = True)
# response = requests.post(
#     'http://127.0.0.1:8000/api/v1/user/register/confirm',
#     json={
#         'email': 'Sidorov@mail.ru',
#         'token': 'be37cb2def',
#     }
# )
# print(response.status_code)
# print(response.json())


# # Авторизация пользователя
# response = requests.post(
#     'http://127.0.0.1:8000/api/v1/user/login',
#     json={
#         'email': 'Sidorov@mail.ru',
#         'password':'SecurePass12!',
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
#     headers={'Authorization': 'Token 30b06fd5024e1e6801a6c2aa5ce411984cf3bf76'},
#     json={
#         'first_name': 'Сидор',
#         'last_name': 'Сидоров',
#         'email': 'Sidorov_2@mail.ru',
#         'password': 'SecurePass123',
#         'company': 'Home 4',
#         'position': 'Главный менеджер по закупкам',
#     }
# )
# print(response.status_code)
# print(response.json())

# Получение данных пользователя
response = requests.get(
    'http://127.0.0.1:8000/api/v1/user/details',
    headers={'Authorization': 'Token 30b06fd5024e1e6801a6c2aa5ce411984cf3bf76'}
)
print(response.status_code)
print(response.json())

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
#     'http://127.0.0.1:8000/api/v1/user/password_reset',
#     json={
#         'email': 'Petrov_2@mail.ru',
#         'password': 'SecurePass123!',
#         'token': 'd2440b69cc71eccf9ac731155e6acd63ca8829',
#     }
# )
# print(response.status_code)
# print(response.json())






# # обновить прайс партнера
# response = requests.post(
#     'http://127.0.0.1:8000/api/v1/partner/update',
#     headers={'Authorization': 'Token 54df4577c12680e11b3a3819ba9f9bd377c71e6f'},
#     json={
#         'url': 'https://raw.githubusercontent.com/Ostanin72/storeorders/main/data/shop1.yaml',
#     }
# )
# print(response.status_code)
# print(response.json())
