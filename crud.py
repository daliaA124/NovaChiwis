
from sqlalchemy.orm import Session
import models
import schemas

def crear_categoria(db: Session, datos: schemas.CategoriaCreate):
    nueva = models.Categoria(**datos.model_dump())
    db.add(nueva)
    db.commit()
    db.refresh(nueva)
    return nueva


def obtener_categorias(db: Session):
    return db.query(models.Categoria).all()


def obtener_categoria(db: Session, categoria_id: int):
    return db.query(models.Categoria).filter(
        models.Categoria.id == categoria_id
    ).first()


def actualizar_categoria(db: Session, categoria_id: int, datos: schemas.CategoriaUpdate):
    categoria = obtener_categoria(db, categoria_id)
    if categoria:
        for campo, valor in datos.model_dump(exclude_unset=True).items():
            setattr(categoria, campo, valor)
        db.commit()
        db.refresh(categoria)
    return categoria



def eliminar_categoria(db: Session, categoria_id: int):
    categoria = obtener_categoria(db, categoria_id)

    if categoria:
        if categoria.productos:
            raise ValueError(
                "No se puede eliminar la categoría porque tiene productos asociados."
            )

        db.delete(categoria)
        db.commit()

    return categoria


def crear_proveedor(db: Session, datos: schemas.ProveedorCreate):
    nuevo = models.Proveedor(**datos.model_dump())
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo


def obtener_proveedores(db: Session):
    return db.query(models.Proveedor).all()


def obtener_proveedor(db: Session, proveedor_id: int):
    return db.query(models.Proveedor).filter(
        models.Proveedor.id == proveedor_id
    ).first()


def actualizar_proveedor(db: Session, proveedor_id: int, datos: schemas.ProveedorUpdate):
    proveedor = obtener_proveedor(db, proveedor_id)
    if proveedor:
        for campo, valor in datos.model_dump(exclude_unset=True).items():
            setattr(proveedor, campo, valor)
        db.commit()
        db.refresh(proveedor)
    return proveedor



def eliminar_proveedor(db: Session, proveedor_id: int):
    proveedor = obtener_proveedor(db, proveedor_id)

    if proveedor:
        if proveedor.productos:
            raise ValueError(
                "No se puede eliminar el proveedor porque tiene productos asociados."
            )

        db.delete(proveedor)
        db.commit()

    return proveedor



def crear_producto(db: Session, datos: schemas.ProductoCreate):
    nuevo = models.Producto(**datos.model_dump())
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo


def obtener_productos(db: Session):
    return db.query(models.Producto).all()


def obtener_producto(db: Session, producto_id: int):
    return db.query(models.Producto).filter(
        models.Producto.id == producto_id
    ).first()


def actualizar_producto(db: Session, producto_id: int, datos: schemas.ProductoUpdate):
    producto = obtener_producto(db, producto_id)
    if producto:
        for campo, valor in datos.model_dump(exclude_unset=True).items():
            setattr(producto, campo, valor)
        db.commit()
        db.refresh(producto)
    return producto


def eliminar_producto(db: Session, producto_id: int):
    producto = obtener_producto(db, producto_id)

    if producto:
        if producto.detalles_venta:
            raise ValueError(
                "No se puede eliminar el producto porque está asociado a una o más ventas."
            )

        db.delete(producto)
        db.commit()

    return producto


def crear_cliente(db: Session, datos: schemas.ClienteCreate):
    nuevo = models.Cliente(**datos.model_dump())
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo


def obtener_clientes(db: Session):
    return db.query(models.Cliente).all()


def obtener_cliente(db: Session, cliente_id: int):
    return db.query(models.Cliente).filter(
        models.Cliente.id == cliente_id
    ).first()


def actualizar_cliente(db: Session, cliente_id: int, datos: schemas.ClienteUpdate):
    cliente = obtener_cliente(db, cliente_id)
    if cliente:
        for campo, valor in datos.model_dump(exclude_unset=True).items():
            setattr(cliente, campo, valor)
        db.commit()
        db.refresh(cliente)
    return cliente



def eliminar_cliente(db: Session, cliente_id: int):
    cliente = obtener_cliente(db, cliente_id)

    if cliente:
        if cliente.ventas:
            raise ValueError(
                "No se puede eliminar el cliente porque tiene ventas registradas."
            )

        db.delete(cliente)
        db.commit()

    return cliente



# =========================
# VENTAS
# =========================

def crear_venta(db: Session, datos: schemas.VentaCreate):
    cliente = obtener_cliente(db, datos.cliente_id)

    if not cliente:
        raise ValueError("El cliente indicado no existe.")

    total = 0
    detalles_nuevos = []

    for detalle in datos.detalles:
        producto = obtener_producto(db, detalle.producto_id)

        if not producto:
            raise ValueError(
                f"El producto con ID {detalle.producto_id} no existe."
            )

        if producto.stock < detalle.cantidad:
            raise ValueError(
                f"Existencias insuficientes para el producto {producto.nombre}."
            )

        precio = producto.precio
        subtotal = precio * detalle.cantidad
        total += subtotal

        detalles_nuevos.append({
            "producto": producto,
            "cantidad": detalle.cantidad,
            "precio": precio
        })

    nueva_venta = models.Venta(
        cliente_id=datos.cliente_id,
        total=total
    )

    db.add(nueva_venta)
    db.flush()

    for item in detalles_nuevos:
        detalle_venta = models.DetalleVenta(
            venta_id=nueva_venta.id,
            producto_id=item["producto"].id,
            cantidad=item["cantidad"],
            precio_unitario=item["precio"]
        )

        item["producto"].stock -= item["cantidad"]
        db.add(detalle_venta)

    try:
        db.commit()
        db.refresh(nueva_venta)
        return nueva_venta
    except Exception:
        db.rollback()
        raise


def obtener_ventas(db: Session):
    return db.query(models.Venta).all()


def obtener_venta(db: Session, venta_id: int):
    return db.query(models.Venta).filter(
        models.Venta.id == venta_id
    ).first()


def obtener_detalles_venta(db: Session, venta_id: int):
    return db.query(models.DetalleVenta).filter(
        models.DetalleVenta.venta_id == venta_id
    ).all()


# ACTUALIZAR VENTA
def actualizar_venta(db: Session, venta_id: int, datos: schemas.VentaCreate):
    venta = obtener_venta(db, venta_id)

    if not venta:
        return None

    try:
        cliente = obtener_cliente(db, datos.cliente_id)

        if not cliente:
            raise ValueError("El cliente indicado no existe.")

        # Devolver al inventario las unidades de la venta anterior
        for detalle in venta.detalles:
            detalle.producto.stock += detalle.cantidad

        db.flush()

        # Comprobar productos y acumular cantidades
        productos = {}
        cantidades = {}

        for detalle in datos.detalles:
            producto = obtener_producto(db, detalle.producto_id)

            if not producto:
                raise ValueError(
                    f"El producto con ID {detalle.producto_id} no existe."
                )

            productos[producto.id] = producto
            cantidades[producto.id] = (
                cantidades.get(producto.id, 0) + detalle.cantidad
            )

        # Validar existencias
        for producto_id, cantidad in cantidades.items():
            producto = productos[producto_id]

            if producto.stock < cantidad:
                raise ValueError(
                    f"Existencias insuficientes para el producto {producto.nombre}."
                )

        # Sustituir los detalles anteriores
        venta.detalles.clear()
        venta.cliente_id = datos.cliente_id

        nuevo_total = 0

        for detalle in datos.detalles:
            producto = productos[detalle.producto_id]
            subtotal = producto.precio * detalle.cantidad
            nuevo_total += subtotal

            producto.stock -= detalle.cantidad

            nuevo_detalle = models.DetalleVenta(
                producto_id=producto.id,
                cantidad=detalle.cantidad,
                precio_unitario=producto.precio
            )

            venta.detalles.append(nuevo_detalle)

        venta.total = nuevo_total

        db.commit()
        db.refresh(venta)

        return venta

    except Exception:
        db.rollback()
        raise


# ELIMINAR VENTA Y DEVOLVER EXISTENCIAS
def eliminar_venta(db: Session, venta_id: int):
    venta = obtener_venta(db, venta_id)

    if not venta:
        return None

    try:
        # Devolver al inventario las unidades vendidas
        for detalle in venta.detalles:
            detalle.producto.stock += detalle.cantidad

        db.delete(venta)
        db.commit()

        return venta

    except Exception:
        db.rollback()
        raise


