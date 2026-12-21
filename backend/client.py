from tokenize import tokenize

import requests

# # Регистрация пользователя
# response = requests.post(
#     'http://127.0.0.1:8000/api/v1/user/register',
#     json={
#         'first_name': 'Петр',
#         'last_name': 'Петров',
#         'email': 'Petrov@mail.ru',
#         'password':'SecurePass12345!',
#         'company': 'Home 2',
#         'position': 'менеджер по закупкам',
#     }
# )
# print(response.status_code)
# print(response.json())

# Подтверждение адреса пользователя
response = requests.post(
    'http://127.0.0.1:8000/api/v1/user/register/confirm',
    json={
        'email': 'Petrov@mail.ru',
        'token': '9ff564765d77ed0221f27689c00982b2',
    }
)
print(response.status_code)
print(response.json())


# Авторизация пользователя
response = requests.post(
    'http://127.0.0.1:8000/api/v1/user/login',
    json={
        'email': 'Petrov@mail.ru',
        'token': '9ff564765d77ed0221f27689c00982b2',
    }
)
print(response.status_code)
print(response.json())

# # Получение данных пользователя
# response = requests.get(
#     'http://127.0.0.1:8000/api/v1/user/details',
#     headers={'Authorization': 'Token 54df4577c12680e11b3a3819ba9f9bd377c71e6f'}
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
