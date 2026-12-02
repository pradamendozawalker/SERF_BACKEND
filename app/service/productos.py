
from sqlalchemy.orm import Session

from app.models.producto import Producto
from app.schemas.producto import ProductoCrear, ProductoActualizar



def registrar_producto(
    db: Session,
    datos: ProductoCrear
):
    # Comprobar si el código ya existe
    producto_existente = (
        db.query(Producto)
        .filter(Producto.codigo == datos.codigo)
        .first()
    )

    if producto_existente:
        raise ValueError("El código del producto ya existe")

    # Crear el producto
    nuevo_producto = Producto(
        codigo=datos.codigo,
        nombre=datos.nombre,
        descripcion=datos.descripcion,
        categoria=datos.categoria,
        costo_importacion=datos.costo_importacion,
        moneda_origen=datos.moneda_origen,

        precio_venta_sugerido=datos.precio_venta_sugerido,
        moneda_local=datos.moneda_local,
        proveedor=datos.proveedor,
        fecha_importacion=datos.fecha_importacion,
        stock_inicial=datos.stock_inicial,
        cantidad_stock=datos.stock_inicial
    )

    # Guardar en la base de datos
    db.add(nuevo_producto)
    db.commit()
    db.refresh(nuevo_producto)

    return nuevo_producto


def listar_productos(db: Session):
    return (
    db.query(Producto)
    .filter(Producto.activo == True)
    .all()
)

from sqlalchemy import or_


def buscar_productos(db: Session, termino: str):
    productos = (
        db.query(Producto)
        .filter(
            or_(
                Producto.codigo.ilike(f"%{termino}%"),
                Producto.nombre.ilike(f"%{termino}%")
            )
        )
        .all()
    )

    return productos


def actualizar_producto(
    db: Session,
    producto_id: int,
    datos: ProductoActualizar
):
    producto = (
        db.query(Producto)
        .filter(Producto.id == producto_id)
        .first()
    )

    if not producto:
        return None

    if not producto.activo:
        raise ValueError("No se puede modificar un producto desactivado")
    
    cambios = datos.model_dump(exclude_unset=True)

    if "stock_inicial" in cambios:
        raise ValueError(
        "El stock inicial no se puede modificar desde la actualización del producto"
    )

    # Evitar valores nulos en campos obligatorios
    for campo, valor in cambios.items():
        if valor is None and campo != "descripcion":
            raise ValueError(f"El campo {campo} no puede ser nulo")

    # Comprobar que el código no pertenezca a otro producto
    if "codigo" in cambios:
        existente = (
            db.query(Producto)
            .filter(
                Producto.codigo == cambios["codigo"],
                Producto.id != producto_id
            )
            .first()
        )

        if existente:
            raise ValueError("El código del producto ya existe")

    # Aplicar los cambios
    for campo, valor in cambios.items():
        setattr(producto, campo, valor)

    db.commit()
    db.refresh(producto)

    return producto



def desactivar_producto(db: Session, producto_id: int):
    producto = (
        db.query(Producto)
        .filter(Producto.id == producto_id)
        .first()
    )

    if not producto:
        return None

    if not producto.activo:
        raise ValueError("El producto ya está desactivado")
    
    producto.activo = False

    db.commit()
    db.refresh(producto)

    return producto

