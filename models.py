from dataclasses import dataclass

@dataclass

class Usuario:
    email: str
    password: str
    rol: str  # para que se identifique si es médico o enfermero
