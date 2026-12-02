
from getpass import getpass
from pwdlib import PasswordHash
from app.database import SessionLocal
from app.usuario import Usuario


def restablecer_password():
    correo = input("Correo del usuario: ").strip()

    nueva_password = getpass("Nueva contraseña (mínimo 8 caracteres): ")
    confirmar_password = getpass("Confirmar contraseña: ")

    if len(nueva_password) < 8:
        print("Error: la contraseña debe tener al menos 8 caracteres.")
        return

    if nueva_password != confirmar_password:
        print("Error: las contraseñas no coinciden.")
        return

    password_hash = PasswordHash.recommended()
    db = SessionLocal()

    try:
        usuario = db.query(Usuario).filter(
            Usuario.correo == correo
        ).first()

        if usuario is None:
            print("No existe un usuario con ese correo.")
            return

        usuario.password = password_hash.hash(nueva_password)
        db.commit()

        print("Contraseña restablecida correctamente.")

    except Exception:
        db.rollback()
        print("No se pudo restablecer la contraseña.")
        raise

    finally:
        db.close()


if __name__ == "__main__":
    restablecer_password()
