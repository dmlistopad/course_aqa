# login_url = "https://example.com/login"
# test_user = "testuser"
# test_password = "Qwerty123"
# is_login_button_enabled = True
# page_load_time = 2.3
#
# print(type(login_url))
# print(type(test_user))
# print(type(test_password))
# print(type(is_login_button_enabled))
# print(type(page_load_time))

# response_status = "200"
# expected_status = 200
# response_status_int = int(response_status)
# status_match = response_status_int == expected_status
# print(type(status_match))
# print(status_match)

# Запрашиваем данные у пользователя
expected_input = input("Введите ожидаемый статус-код (например, 200): ")
response_input = input("Введите фактический статус-код (например, 404): ")

# Проверяем, что введены числа
if expected_input.isdigit() and response_input.isdigit():
    # Преобразуем строки в числа
    expected_status = int(expected_input)
    response_status = int(response_input)

    # Сравниваем коды
    status_match = expected_status == response_status

    # Выводим результат
    print(f"Ожидаемый результат: {expected_status}")
    print(f"Фактический результат: {response_status}")
    print(f"Результат: {'✅ Тест пройден: код совпадает!' if status_match else '❌ Тест не пройден: коды не совпадают!'}")

    # Дополнительное сообщение при ошибке
    if expected_status != response_status:
        print("Проверьте настройки сервера или URL-адрес")
else:
    # Если хотя бы один ввод содержит не цифры
    print("Ошибка: введите числовое значение")
