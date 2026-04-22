import unittest
from auth import UserAuthenticator

class TestAuth(unittest.TestCase):
    
    def setUp(self):
        self.auth = UserAuthenticator()
    
    def test_register_success(self):
        success, msg = self.auth.register("user@test.com", "SecurePass123")
        self.assertTrue(success)
    
    def test_register_weak_password(self):
        success, msg = self.auth.register("user@test.com", "weak")
        self.assertFalse(success)
    
    def test_login_success(self):
        self.auth.register("user@test.com", "SecurePass123")
        success, msg = self.auth.login("user@test.com", "SecurePass123")
        self.assertTrue(success)
    
    def test_login_wrong_password(self):
        self.auth.register("user@test.com", "SecurePass123")
        success, msg = self.auth.login("user@test.com", "WrongPassword")
        self.assertFalse(success)

if __name__ == '__main__':
    unittest.main()