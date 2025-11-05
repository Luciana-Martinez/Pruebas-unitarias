import bcrypt
from email_validator import validate_email, EmailNotValidError
from models import Usuario

USUARIO = {}

def validar_email(email: str) -> bool:
    try:
        validate_email(email)
        return True
    except EmailNotValidError:
        return False

def validar_password(password: str) -> bool:
    return len(password) >= 8

def hashear_password(password: str) -> str:
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(password.encode('utf-8'), salt).decode('utf-8')

def verificar_password(password: str, hashed: str) -> bool:
    return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))

def registrar_usuario(email: str, password: str, rol: str) -> str:
    if not validar_email(email):
        return "Formato de email inválido."
    if not validar_password(password):
        return "La contraseña debe tener al menos 8 caracteres."
    if rol.lower() not in ["medico", "enfermero"]:
        return "Rol inválido. Debe ser 'medico' o 'enfermero'."
    if email in USUARIO:
        return "El usuario ya existe."
    
    password_hash = hashear_password(password)
    USUARIO[email] = User(email, password_hash, rol.lower())
    return f"Usuario {email} registrado exitosamente como {rol}."

def login_usuario(email: str, password: str) -> str:
    user = USUARIO.get(email)
    if not user or not verificar_password(password, user.password_hash):
        return "Usuario o contraseña inválidos."
    return f"Inicio de sesión exitoso. Bienvenido {user.rol.capitalize()}."


