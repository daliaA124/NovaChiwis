import xml.etree.ElementTree as ET

arbol = ET.parse("proyecto.xml")
raiz = arbol.getroot()

print(f"PROYECTO: {raiz.attrib['nombre']}")
print(f"Version: {raiz.attrib['version']}")

info = raiz.find("informacion")
print("\nINFORMACION GENERAL")
print("Descripcion:", info.findtext("descripcion"))
print("Objetivo:", info.findtext("objetivo"))

print("\nCATEGORIAS")
for categoria in raiz.findall("./categorias/categoria"):
    print(f"- ID {categoria.get('id')}: {categoria.findtext('nombre')}")

print("\nPROVEEDORES")
for proveedor in raiz.findall("./proveedores/proveedor"):
    print(f"- ID {proveedor.get('id')}: {proveedor.findtext('nombre')}")
    print("  Correo:", proveedor.findtext("correo"))

print("\nPRODUCTOS")
for producto in raiz.findall("./productos/producto"):
    precio = producto.find("precio")
    print(f"- ID {producto.get('id')}: {producto.findtext('nombre')}")
    print(f"  Precio: ${precio.text} {precio.get('moneda')}")
    print(f"  Existencias: {producto.findtext('stock')}")
    print(f"  Categoria ID: {producto.get('categoria_id')}")
    print(f"  Proveedor ID: {producto.get('proveedor_id')}")

print("\nCLIENTES")
for cliente in raiz.findall("./clientes/cliente"):
    print(f"- ID {cliente.ge
    
    t('id')}: {cliente.findtext('nombre')}}")
    print("  Correo:", cliente.findtext("correo"))
