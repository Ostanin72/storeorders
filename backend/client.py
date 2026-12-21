from tokenize import tokenize

import requests

# # Регистрация пользователя - продавца
# response = requests.post(
#     'http://127.0.0.1:8000/api/v1/user/register',
#     json={
#         'first_name': 'Иван',
#         'last_name': 'Иванов',
#         'email': 'Konstantin@mail.ru',
#         'password':'SecurePass123!',
#         'company': 'Home',
#         'position': '1',
#         'is_active': True,
#         'type': 'shop'
#     }
# )
# print(response.status_code)
# print(response.json())

# # Подтверждение адреса пользователя
# response = requests.post(
#     'http://127.0.0.1:8000/api/v1/user/register/confirm',
#     json={
#         'email': 'Konstantin@mail.ru',
#         'token': '3abeab8e34a!',
#     }
# )
# print(response.status_code)
# print(response.json())


# # Авторизация пользователя
# response = requests.post(
#     'http://127.0.0.1:8000/api/v1/user/login',
#     json={
#         'email': 'Konstantin@mail.ru',
#         'password': 'SecurePass123!',
#     }
# )
# print(response.status_code)
# print(response.json())

# # Получение данных пользователя
# response = requests.get(
#     'http://127.0.0.1:8000/api/v1/user/details',
#     headers={'Authorization': 'Token 54df4577c12680e11b3a3819ba9f9bd377c71e6f'}
# )
# print(response.status_code)
# print(response.json())

# обновить прайс партнера
response = requests.post(
    'http://127.0.0.1:8000/api/v1/partner/update',
    headers={'Authorization': 'Token 54df4577c12680e11b3a3819ba9f9bd377c71e6f'},
    json={
        'url': 'https://raw.githubusercontent.com/Ostanin72/storeorders/main/data/shop1.yaml',
    }
)
print(response.status_code)
print(response.json())
