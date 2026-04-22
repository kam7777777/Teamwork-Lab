class UserAuthenticator:
    """Система аутентификации"""
    
    def __init__(self):
        self.users = {}
    
    def register(self, email, password):
        """Регистрирует пользователя"""
        if len(password) < 8:
            return False, "Пароль минимум 8 символов"
        if email in self.users:
            return False, "Email уже существует"
        self.users[email] = password
        return True, "Успешно!"
    
    def login(self, email, password):
        """Проверяет данные входа"""
        if email not in self.users:
            return False, "Пользователь не найден"
        if self.users[email] != password:
            return False, "Неверный пароль"
        return True, "Добро пожаловать!"