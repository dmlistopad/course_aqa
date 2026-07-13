test_logins = ['test1', 'admin', 'test3']
test_passwords = ['123', '1234', '12345']

for login, password in zip(test_logins, test_passwords):
    print(f"Логин: {login}, Пароль: {password}")
    if login == 'admin':
        print(f"Это администратор")
    else:
        print(f"Обычный пользователь")
