
from getpass import getpass
from pwdlib import PasswordHash
from sqlalchemy.exc import IntegrityError

from app.database import SessionLocal
from app.usuario import Usuario

# Preparar el cifrado seguro de contraseñas
password_hash = PasswordHash.recommended()

# Solicitar los datos
nombre = input("Nombre: ")
correo = input("Correo: ")
password = getpass("Contraseña: ")
rol = "administrador"

# Generar el hash de la contraseña
password_seguro = password_hash.hash(password)

# Crear sesión con MySQL
db = SessionLocal()

try:
    # Crear objeto Usuario
    nuevo_usuario = Usuario(
        nombre=nombre,
        correo=correo,
        password=password_seguro,
        rol=rol
    )

    # Agregar usuario a la sesión
    db.add(nuevo_usuario)

    # Guardar en MySQL
    db.commit()

    # Recuperar el ID generado
    db.refresh(nuevo_usuario)

    print("USUARIO REGISTRADO CORRECTAMENTE")
    print("ID:", nuevo_usuario.id)
    print("Nombre:", nuevo_usuario.nombre)
    print("Correo:", nuevo_usuario.correo)
    print("Rol:", nuevo_usuario.rol)

except IntegrityError:
    db.rollback()
    print("ERROR: El correo ya está registrado.")

except Exception as error:
    db.rollback()
    print("ERROR:", error)

finally:
    db.close()
