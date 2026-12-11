
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

import crud
import schemas
from database import get_db

router = APIRouter(
    prefix="/ventas",
    tags=["Ventas"]
)


# REGISTRAR VENTA
@router.post("/", response_model=schemas.VentaResponse)
def registrar_venta(
    datos: schemas.VentaCreate,
    db: Session = Depends(get_db)
):
    try:
        return crud.crear_venta(db, datos)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))


# CONSULTAR TODAS LAS VENTAS
@router.get("/", response_model=list[schemas.VentaResponse])
def listar_ventas(db: Session = Depends(get_db)):
    return crud.obtener_ventas(db)


# CONSULTAR UNA VENTA
@router.get("/{venta_id}", response_model=schemas.VentaResponse)
def consultar_venta(
    venta_id: int,
    db: Session = Depends(get_db)
):
    venta = crud.obtener_venta(db, venta_id)

    if not venta:
        raise HTTPException(
            status_code=404,
            detail="Venta no encontrada"
        )

    return venta


# ACTUALIZAR VENTA
@router.put("/{venta_id}", response_model=schemas.VentaResponse)
def modificar_venta(
    venta_id: int,
    datos: schemas.VentaCreate,
    db: Session = Depends(get_db)
):
    try:
        venta = crud.actualizar_venta(db, venta_id, datos)

        if not venta:
            raise HTTPException(
                status_code=404,
                detail="Venta no encontrada"
            )

        return venta

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))


# ELIMINAR VENTA
@router.delete("/{venta_id}")
def eliminar_venta(
    venta_id: int,
    db: Session = Depends(get_db)
):
    venta = crud.eliminar_venta(db, venta_id)

    if not venta:
        raise HTTPException(
            status_code=404,
            detail="Venta no encontrada"
        )

    return {
        "mensaje": "Venta eliminada correctamente. Las existencias fueron devueltas al inventario."
    }
