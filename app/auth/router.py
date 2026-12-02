from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal

from app.auth.schemas import LoginSchema, RegistroUsuarioSchema
from app.auth.service import autenticar_usuario, registrar_usuario

from app.auth.jwt import crear_token_acceso


router = APIRouter(
    prefix="/api/auth",
    tags=["Autenticación"]
)


def obtener_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/login")

def login(
    datos: LoginSchema,
    db: Session = Depends(obtener_db)
 ):
    usuario = autenticar_usuario(
        db,
        datos.correo,
        datos.password
    )

    if usuario is None:
        raise HTTPException(
            status_code=401,
            detail="Correo o contraseña incorrectos"
        )

    token = crear_token_acceso({
        "sub": str(usuario.id),
        "rol": usuario.rol
    })

    return {
        "access_token": token,
        "token_type": "bearer",
        "usuario": {
            "id": usuario.id,
            "nombre": usuario.nombre,
            "correo": usuario.correo,
            "rol": usuario.rol
        }
    }

@router.post("/registro", status_code=201)
def registro(
    datos: RegistroUsuarioSchema,
    db: Session = Depends(obtener_db)
):
    usuario = registrar_usuario(
        db,
        datos.nombre,
        datos.correo,
        datos.password
    )

    if usuario is None:
        raise HTTPException(
            status_code=409,
            detail="El correo ya está registrado"
        )

    return {
        "mensaje": "Usuario registrado correctamente",
        "usuario": {
            "id": usuario.id,
            "nombre": usuario.nombre,
            "correo": usuario.correo,
            "rol": usuario.rol
        }
    }