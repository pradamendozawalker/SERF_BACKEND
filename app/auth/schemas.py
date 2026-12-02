from pydantic import BaseModel, EmailStr, Field


class LoginSchema(BaseModel):
    correo: EmailStr
    password: str = Field(min_length=8)

class RegistroUsuarioSchema(BaseModel):
    nombre: str = Field(min_length=2, max_length=100)
    correo: EmailStr
    password: str = Field(min_length=8)