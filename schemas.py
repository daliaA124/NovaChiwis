
from pydantic import BaseModel, ConfigDict, Field
from typing import Optional


# =========================
# CATEGORIAS
# =========================

class CategoriaBase(BaseModel):
    nombre: str
    descripcion: Optional[str] = None

class CategoriaCreate(CategoriaBase):
    pass

class CategoriaUpdate(BaseModel):
    nombre: Optional[str] = None
    descripcion: Optional[str] = None

class CategoriaResponse(CategoriaBase):
    id: int
    model_config = ConfigDict(from_attributes=True)


# =========================
# PROVEEDORES
# =========================

class ProveedorBase(BaseModel):
    nombre: str
    telefono: str
    correo: str
    direccion: str

class ProveedorCreate(ProveedorBase):
    pass

class ProveedorUpdate(BaseModel):
    nombre: Optional[str] = None
    telefono: Optional[str] = None
    correo: Optional[str] = None
    direccion: Optional[str] = None

class ProveedorResponse(ProveedorBase):
    id: int
    model_config = ConfigDict(from_attributes=True)


# =========================
# PRODUCTOS
# =========================

class ProductoBase(BaseModel):
    nombre: str
    precio: float = Field(gt=0)
    stock: int = Field(ge=0)
    categoria_id: int = Field(gt=0)
    proveedor_id: int = Field(gt=0)

class ProductoCreate(ProductoBase):
    pass

class ProductoUpdate(BaseModel):
    nombre: Optional[str] = None
    precio: Optional[float] = Field(default=None, gt=0)
    stock: Optional[int] = Field(default=None, ge=0)
    categoria_id: Optional[int] = Field(default=None, gt=0)
    proveedor_id: Optional[int] = Field(default=None, gt=0)

class ProductoResponse(ProductoBase):
    id: int
    model_config = ConfigDict(from_attributes=True)


# =========================
# CLIENTES
# =========================

class ClienteBase(BaseModel):
    nombre: str
    telefono: str
    correo: str

class ClienteCreate(ClienteBase):
    pass

class ClienteUpdate(BaseModel):
    nombre: Optional[str] = None
    telefono: Optional[str] = None
    correo: Optional[str] = None

class ClienteResponse(ClienteBase):
    id: int
    model_config = ConfigDict(from_attributes=True)


# =========================
# VENTAS Y DETALLES
# =========================

class DetalleVentaCreate(BaseModel):
    producto_id: int = Field(gt=0)
    cantidad: int = Field(gt=0)

class VentaCreate(BaseModel):
    cliente_id: int = Field(gt=0)
    detalles: list[DetalleVentaCreate] = Field(min_length=1)

class DetalleVentaResponse(BaseModel):
    id: int
    producto_id: int
    cantidad: int
    precio_unitario: float

    model_config = ConfigDict(from_attributes=True)

class VentaResponse(BaseModel):
    id: int
    cliente_id: int
    fecha: object
    total: float
    detalles: list[DetalleVentaResponse]

    model_config = ConfigDict(from_attributes=True)
