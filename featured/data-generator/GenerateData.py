
import random
from datetime import date
import calendar
from Catalogo import productos
from openpyxl import Workbook

#random.seed(2025)

# ==========================================
# CONFIGURACIÓN
# ==========================================

respuesta = input("¿Activar modo DEBUG? (S/N): ").strip().lower()
DEBUG = respuesta == "s"

NumDatos = int(input("Número de datos: "))

TablaDatos = []

Venta = 0
Detalle = 0

categorias = ["Videojuego", "Accesorio", "Coleccionable", "Consola"]
pesos = [50, 25, 20, 5]

sucursales = ["Norte", "Centro", "Sur"]
opc = ["Tarjeta de débito", "Tarjeta de crédito", "Efectivo"]

# ==========================================
# GENERACIÓN DE VENTAS
# ==========================================

while Detalle < NumDatos:

    # --------------------------------------
    # NUEVA VENTA
    # --------------------------------------

    Venta += 1
    ID_Venta = f"V{Venta:05d}"

    # Generar fecha de la venta
    anio = 2025
    mes = random.randint(1, 12)
    ultimo_dia = calendar.monthrange(anio, mes)[1]
    dia = random.randint(1, ultimo_dia)

    fecha = date(anio, mes, dia)

    # Sucursal y método de pago de la venta
    sucursal = random.choice(sucursales)
    metodo_pago = random.choice(opc)

    # --------------------------------------
    # COMPROBAR TEMPORADA PROMOCIONAL
    # --------------------------------------

    promocion = (
        date(2025, 5, 26) <= fecha <= date(2025, 6, 3)
        or date(2025, 11, 13) <= fecha <= date(2025, 11, 17)
        or date(2025, 12, 15) <= fecha <= date(2025, 12, 24)
    )

    # --------------------------------------
    # PRODUCTOS POR VENTA
    # --------------------------------------

    if promocion:
        pesos_compra = [70, 20, 8, 2]
    else:
        pesos_compra = [85, 11, 3, 1]

    productos_en_venta = random.choices(
        [1, 2, 3, 4],
        weights=pesos_compra,
        k=1
    )[0]

    # Evitar superar el número de registros
    restantes = NumDatos - Detalle
    productos_en_venta = min(productos_en_venta, restantes)

    # Guardar IDs de productos comprados en esta venta
    productos_comprados = set()

    if DEBUG:
        print(f"\n========== VENTA {ID_Venta} ==========")
        print(f"Fecha: {fecha}")
        print(f"Sucursal: {sucursal}")
        print(f"Promoción: {'SÍ' if promocion else 'NO'}")
        print(f"Productos diferentes: {productos_en_venta}")
        print(f"Método de pago: {metodo_pago}")

    # ======================================
    # DETALLES DE LA VENTA
    # ======================================

    for j in range(productos_en_venta):

        Detalle += 1
        ID_Detalle = f"D{Detalle:05d}"

        # ----------------------------------
        # CATEGORÍA
        # ----------------------------------

        # Copiar los pesos originales
        pesos_actuales = pesos.copy()

        # Si ya se compró un producto en esta venta
        if j > 0:

            # Buscar la posición de la categoría anterior
            indice = categorias.index(categoria_anterior)

            # Reducir su peso a la mitad
            pesos_actuales[indice] *= 0.5

        # Seleccionar categoría
        categoria = random.choices(
            categorias,
            weights=pesos_actuales,
            k=1
        )[0]

        # Recordar la categoría para la siguiente vuelta
        categoria_anterior = categoria

        # Filtrar por categoría y evitar repetidos
        opciones = [
            p for p in productos
            if p["categoria"] == categoria
            and p["id"] not in productos_comprados
        ]

        # ----------------------------------
        # FILTRAR POR FECHA DE LANZAMIENTO
        # ----------------------------------

        opciones_disponibles = []

        for producto in opciones:

            lanzamiento = producto["fecha_lanzamiento"]

            if lanzamiento is None:
                opciones_disponibles.append(producto)

            else:
                fecha_lanzamiento = date.fromisoformat(lanzamiento)

                if fecha_lanzamiento <= fecha:
                    opciones_disponibles.append(producto)

        if not opciones_disponibles:
            raise ValueError(
                f"No hay productos disponibles de {categoria} en {fecha}"
            )

        # ----------------------------------
        # PESOS DE PRODUCTOS
        # ----------------------------------

        pesos_productos = []

        for p in opciones_disponibles:

            peso = p["popularidad"]

            if categoria == "Videojuego":

                lanzamiento = p["fecha_lanzamiento"]

                if lanzamiento is not None:

                    fecha_lanzamiento = date.fromisoformat(lanzamiento)
                    dias = (fecha - fecha_lanzamiento).days

                    if dias <= 30:
                        factor = 6 #3
                    elif dias <= 90:
                        factor = 3 #2
                    elif dias <= 365:
                        factor = 1.5
                    else:
                        factor = 1

                    peso = peso * factor

            pesos_productos.append(peso)

        # Seleccionar producto
        producto_elegido = random.choices(
            opciones_disponibles,
            weights=pesos_productos,
            k=1
        )[0]

        # Registrar producto para evitar repetirlo
        productos_comprados.add(producto_elegido["id"])

        # ----------------------------------
        # DATOS DEL PRODUCTO
        # ----------------------------------

        ID_Producto = producto_elegido["id"]
        nombre = producto_elegido["nombre"]
        categoria = producto_elegido["categoria"]
        plataforma = producto_elegido["plataforma"]

        precio_unitario = producto_elegido["precio"]
        costo_unitario = producto_elegido["costo"]

        # Cantidad de unidades del mismo producto
        cantidad = random.choices(
            [1, 2, 3, 4],
            weights=[85, 11, 3, 1],
            k=1
        )[0]

        # ----------------------------------
        # DESCUENTO
        # ----------------------------------

        descuentos = [0, 5, 10, 15, 20]

        if promocion:
            pesos_descuentos = [25, 20, 30, 20, 5]
        else:
            pesos_descuentos = [85, 10, 4, 1, 0]

        descuento = random.choices(
            descuentos,
            weights=pesos_descuentos,
            k=1
        )[0]

        # ----------------------------------
        # DEBUG
        # ----------------------------------

        if DEBUG:

            print(f"\n--- DETALLE {ID_Detalle} ---")

            prob_categoria = (
                pesos_actuales[categorias.index(categoria)]
                / sum(pesos_actuales) * 100
            )
            
            print("\nProbabilidades de categorías:")

            total = sum(pesos_actuales)

            for nombre_cat, peso_cat in zip(categorias, pesos_actuales):
                prob = peso_cat / total * 100

                print(f"  {nombre_cat}: {prob:.2f}%")

            print(
                f"Categoría: {categoria} "
                f"({prob_categoria:.2f}%)"
            )

            print(f"Productos disponibles: {len(opciones_disponibles)}")

            total_pesos = sum(pesos_productos)

            if categoria == "Videojuego":

                ranking = sorted(
                    zip(opciones_disponibles, pesos_productos),
                    key=lambda x: x[1],
                    reverse=True
                )

                print("TOP 5 VIDEOJUEGOS:")

                for p, peso in ranking[:5]:

                    probabilidad = peso / total_pesos * 100

                    print(
                        f"  {p['id']} | {p['nombre']} "
                        f"({p['plataforma']}) | "
                        f"Peso: {peso} | "
                        f"Prob: {probabilidad:.2f}%"
                    )

            indice = opciones_disponibles.index(producto_elegido)
            peso_elegido = pesos_productos[indice]
            prob_elegido = peso_elegido / total_pesos * 100

            print(f"\nProducto elegido: {nombre}")
            print(f"Peso: {peso_elegido}")
            print(f"Probabilidad: {prob_elegido:.2f}%")
            print(f"Descuento elegido: {descuento}%")

    # ----------------------------------
        # GUARDAR FILA EN LA MATRIZ
        # ----------------------------------

        TablaDatos.append([
            ID_Venta,
            ID_Detalle,
            fecha.isoformat(),
            sucursal,
            ID_Producto,
            nombre,
            categoria,
            plataforma,
            cantidad,
            precio_unitario,
            costo_unitario,
            descuento,
            metodo_pago
        ])


# ==========================================
# TABLA FINAL
# ==========================================

columnas = [
    "ID_Venta",
    "ID_Detalle",
    "Fecha",
    "Sucursal",
    "ID_Producto",
    "Producto",
    "Categoria",
    "Plataforma",
    "Cantidad",
    "Precio_Unitario",
    "Costo_Unitario",
    "Descuento",
    "Metodo_Pago"
]

print("\n========== TABLA FINAL ==========\n")

print("\t".join(columnas))

for fila in TablaDatos:
    print("\t".join(str(dato) for dato in fila))

print(f"\nTotal de ventas: {Venta}")
print(f"Total de detalles: {Detalle}")
print(f"Total de registros: {len(TablaDatos)}")


# ==========================================
# EXPORTAR A EXCEL (OPCIONAL)
# ==========================================

respuesta = input("\n¿Exportar datos a Excel? (S/N): ").strip().lower()

if respuesta == "s":

    # Crear libro de Excel
    libro = Workbook()

    # --------------------------------------
    # HOJA 1: VENTAS
    # --------------------------------------

    hoja_ventas = libro.active
    hoja_ventas.title = "Ventas"

    # Encabezados
    hoja_ventas.append(columnas)

    # Agregar todos los registros de la matriz
    for fila in TablaDatos:
        hoja_ventas.append(fila)

    # --------------------------------------
    # HOJA 2: PRODUCTOS
    # --------------------------------------

    hoja_productos = libro.create_sheet("Productos")

    # Encabezados del catálogo
    columnas_productos = [
        "ID_Producto",
        "Producto",
        "Categoria",
        "Plataforma",
        "Fecha_Lanzamiento",
        "Precio",
        "Costo",
        "Popularidad"
    ]

    hoja_productos.append(columnas_productos)

    # Agregar los productos del catálogo
    for p in productos:

        hoja_productos.append([
            p["id"],
            p["nombre"],
            p["categoria"],
            p["plataforma"],
            p["fecha_lanzamiento"],
            p["precio"],
            p["costo"],
            p["popularidad"]
        ])

    # --------------------------------------
    # GUARDAR ARCHIVO
    # --------------------------------------

    nombre_archivo = "PixelStore.xlsx"

    libro.save(nombre_archivo)

    print(f"\nArchivo exportado: {nombre_archivo}")
    print(f"Ventas: {len(TablaDatos)} registros")
    print(f"Productos: {len(productos)} registros")

else:
    print("\nNo se exportaron los datos.")

