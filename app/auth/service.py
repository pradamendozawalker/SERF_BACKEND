from sqlalchemy.orm import Session
from pwdlib import PasswordHash

from app.usuario import Usuario


password_hash = PasswordHash.recommended()


def autenticar_usuario(
    db: Session,
    correo: str,
    password: str
):
    # Buscar usuario por correo
    usuario = (
        db.query(Usuario)
        .filter(Usuario.correo == correo)
        .first()
    )

    # Verificar si existe
    if usuario is None:
        return None

    # Verificar contraseña contra el hash guardado
    contraseña_correcta = password_hash.verify(
        password,
        usuario.password
    )

    if not contraseña_correcta:
        return None

    return usuario

def registrar_usuario(
    db: Session,
    nombre: str,
    correo: str,
    password: str
):
    # Verificar si el correo ya está registrado
    usuario_existente = (
        db.query(Usuario)
        .filter(Usuario.correo == correo)
        .first()
    )

    if usuario_existente is not None:
        return None

    # Crear el hash de la contraseña
    password_cifrado = password_hash.hash(password)

    # Crear el nuevo usuario
    nuevo_usuario = Usuario(
        nombre=nombre,
        correo=correo,
        password=password_cifrado,
        rol="VENDEDOR"
    )

    # Guardar en la base de datos
    db.add(nuevo_usuario)
    db.commit()
    db.refresh(nuevo_usuario)

    return nuevo_usuario