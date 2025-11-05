import unittest
from autenticación import USUARIO
from models import Usuario
from autenticación import registrar_usuario, login_usuario

class TestAuthModule(unittest.TestCase):

    def setUp(self):
        """Se ejecuta antes de cada test"""
        USUARIO.clear()

    def test_registro_exitoso(self):
        resultado = registrar_usuario("medico@example.com", "password123", "medico")
        self.assertIn("registrado exitosamente", resultado)
        self.assertIn("medico@example.com", USUARIO)

    def test_registro_email_invalido(self):
        resultado = registrar_usuario("email_invalido", "password123", "medico")
        self.assertEqual(resultado, "Formato de email inválido.")

    def test_registro_password_corta(self):
        resultado = registrar_usuario("test@example.com", "12345", "medico")
        self.assertEqual(resultado, "La contraseña debe tener al menos 8 caracteres.")

    def test_registro_rol_invalido(self):
        resultado = registrar_usuario("test@example.com", "password123", "paciente")
        self.assertEqual(resultado, "Rol inválido. Debe ser 'medico' o 'enfermero'.")

    def test_registro_usuario_existente(self):
        registrar_usuario("test@example.com", "password123", "medico")
        resultado = registrar_usuario("test@example.com", "password123", "medico")
        self.assertEqual(resultado, "El usuario ya existe.")

    def test_login_exitoso(self):
        registrar_usuario("enfermero@example.com", "abc12345", "enfermero")
        resultado = login_usuario("enfermero@example.com", "abc12345")
        self.assertIn("Inicio de sesión exitoso", resultado)

    def test_login_invalido(self):
        registrar_usuario("user@example.com", "password123", "medico")
        resultado = login_usuario("user@example.com", "wrongpass")
        self.assertEqual(resultado, "Usuario o contraseña inválidos.")

    def test_login_usuario_no_existente(self):
        resultado = login_usuario("noexiste@example.com", "password123")
        self.assertEqual(resultado, "Usuario o contraseña inválidos.")

if __name__ == "__main__":
    unittest.main()
