"""
EJERCICIOS COMPLETOS: DJANGO ORM Y CONSULTAS A BASE DE DATOS
=============================================================

Este script demuestra todos los 11 ejercicios sobre:
- Recuperacion de registros con Django ORM
- Filtros en consultas
- Ejecucion de SQL raw
- Mapeo de campos
- Indices de base de datos
- Exclusion de campos
- Anotaciones
- Parametros en raw()
- SQL personalizado con cursor
- Conexiones y cursores
- Procedimientos almacenados

Instrucciones:
1. Ejecutar: python manage.py shell
2. Ejecutar: exec(open('ejercicios_completos.py').read())
"""

import os
import django

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tienda.settings')
django.setup()

from productos.models import Producto
from django.db import connection
from django.db.models import F, DecimalField, ExpressionWrapper, Q
import sqlite3

print("=" * 80)
print("EJERCICIOS DJANGO ORM Y CONSULTAS A BASE DE DATOS")
print("=" * 80)

# ============================================================================
# PASO 1: CREAR DATOS DE PRUEBA
# ============================================================================
print("\n[DATOS DE PRUEBA] Creando productos de ejemplo...")
Producto.objects.all().delete()  # Limpiar productos anteriores

productos_data = [
    {"nombre": "Laptop Dell", "precio": 899.99, "disponible": True},
    {"nombre": "Mouse Logitech", "precio": 25.50, "disponible": True},
    {"nombre": "Teclado Mecanico", "precio": 150.00, "disponible": False},
    {"nombre": "Monitor 4K", "precio": 450.00, "disponible": True},
    {"nombre": "Audífonos Bose", "precio": 299.99, "disponible": True},
    {"nombre": "Adaptador USB-C", "precio": 15.99, "disponible": True},
    {"nombre": "Almacenamiento SSD", "precio": 120.00, "disponible": False},
    {"nombre": "Webcam HD", "precio": 75.50, "disponible": True},
    {"nombre": "Alfombrilla", "precio": 30.00, "disponible": True},
    {"nombre": "Auriculares Gaming", "precio": 95.00, "disponible": True},
]

for data in productos_data:
    Producto.objects.create(**data)

print("[OK] {} productos creados".format(Producto.objects.count()))

# ============================================================================
# EJERCICIO 1: RECUPERANDO REGISTROS CON DJANGO ORM
# ============================================================================
print("\n" + "=" * 80)
print("EJERCICIO 1: RECUPERANDO REGISTROS CON DJANGO ORM")
print("=" * 80)

print("\n[Tarea] Recuperar todos los registros de la tabla Producto")
print("\nCodigo:")
print("  todos_los_productos = Producto.objects.all()")

todos_los_productos = Producto.objects.all()

print("\n[OK] Se recuperaron {} productos:\n".format(todos_los_productos.count()))
for producto in todos_los_productos:
    print("  - {}: ${} (Disponible: {})".format(producto.nombre, producto.precio, producto.disponible))

print("\n[SQL Generado]")
print("  {}".format(todos_los_productos.query))

# ============================================================================
# EJERCICIO 2: APLICANDO FILTROS EN RECUPERACIÓN DE REGISTROS
# ============================================================================
print("\n" + "=" * 80)
print("EJERCICIO 2: APLICANDO FILTROS EN RECUPERACION DE REGISTROS")
print("=" * 80)

# Filtro 1: Productos con precio > 50
print("\n[Filtro 1] Productos con precio mayor a 50")
print("Codigo:")
print("  productos_caro = Producto.objects.filter(precio__gt=50)")

productos_caro = Producto.objects.filter(precio__gt=50)
print("\n[OK] Se encontraron {} productos:\n".format(productos_caro.count()))
for p in productos_caro:
    print("  - {}: ${}".format(p.nombre, p.precio))

# Filtro 2: Productos cuyo nombre empieza con "A"
print("\n[Filtro 2] Productos cuyo nombre empieza con 'A'")
print("Codigo:")
print("  productos_a = Producto.objects.filter(nombre__istartswith='A')")

productos_a = Producto.objects.filter(nombre__istartswith='A')
print("\n[OK] Se encontraron {} productos:\n".format(productos_a.count()))
if productos_a.count() > 0:
    for p in productos_a:
        print("  - {}: ${}".format(p.nombre, p.precio))
else:
    print("  No hay productos que comiencen con 'A'")

# Filtro 3: Productos disponibles
print("\n[Filtro 3] Productos disponibles")
print("Codigo:")
print("  productos_disponibles = Producto.objects.filter(disponible=True)")

productos_disponibles = Producto.objects.filter(disponible=True)
print("\n[OK] Se encontraron {} productos:\n".format(productos_disponibles.count()))
for p in productos_disponibles:
    print("  - {}: ${}".format(p.nombre, p.precio))

# ============================================================================
# EJERCICIO 3: EJECUTANDO QUERIES SQL DESDE DJANGO
# ============================================================================
print("\n" + "=" * 80)
print("EJERCICIO 3: EJECUTANDO QUERIES SQL DESDE DJANGO")
print("=" * 80)

print("\n[Tarea] Obtener productos con precio < 100 usando raw()")
print("\nCodigo:")
print("  productos_raw = Producto.objects.raw('SELECT * FROM productos_producto WHERE precio < 100')")

sql_query = "SELECT * FROM productos_producto WHERE precio < 100"
productos_raw = Producto.objects.raw(sql_query)

print("\n[OK] Se encontraron {} productos:\n".format(list(productos_raw).__len__()))
for p in Producto.objects.raw(sql_query):
    print("  - {}: ${}".format(p.nombre, p.precio))

print("\n[SQL Ejecutado]")
print("  {}".format(sql_query))

# ============================================================================
# EJERCICIO 4: MAPEANDO CAMPOS DE CONSULTAS AL MODELO
# ============================================================================
print("\n" + "=" * 80)
print("EJERCICIO 4: MAPEANDO CAMPOS DE CONSULTAS AL MODELO")
print("=" * 80)

print("\n[Tarea] Ejecutar consulta SQL personalizada y mapear al modelo")
print("\nCodigo:")
print("  query = '''SELECT id, nombre, precio, disponible FROM productos_producto'''")
print("  productos_mapeados = Producto.objects.raw(query)")

query_personalizada = """
    SELECT id, nombre, precio, disponible 
    FROM productos_producto
    WHERE precio BETWEEN 50 AND 200
"""

print("\nConsulta SQL:")
print(query_personalizada)

productos_mapeados = Producto.objects.raw(query_personalizada)

print("\n[OK] Resultados mapeados correctamente al modelo Producto:\n")
for p in productos_mapeados:
    print("  - ID: {} | Nombre: {} | Precio: ${} | Disponible: {}".format(p.id, p.nombre, p.precio, p.disponible))

print("\n[Explicacion]")
print("  Django mapea automaticamente las columnas SELECT a los atributos del modelo.")
print("  raw() retorna instancias del modelo con todos los metodos disponibles.")

# ============================================================================
# EJERCICIO 5: REALIZANDO BÚSQUEDAS DE ÍNDICE
# ============================================================================
print("\n" + "=" * 80)
print("EJERCICIO 5: REALIZANDO BUSQUEDAS DE INDICE")
print("=" * 80)

print("\n[Investigacion] Que son los indices en bases de datos?")
print("""
Los indices en bases de datos son estructuras de datos que mejoran la velocidad
de las operaciones de busqueda. Caracteristicas principales:

1. MEJORA DE RENDIMIENTO: Reducen el tiempo de busqueda de O(n) a O(log n)
2. COSTO DE INSERCION: Aumentan el tiempo en inserciones/actualizaciones
3. ALMACENAMIENTO: Consumen espacio adicional en disco
4. CASOS DE USO: Campos frecuentemente buscados, ordenados o filtrados

Tipos de indices:
- Simple: En una sola columna
- Compuesto: En multiples columnas
- Unico: Garantiza valores unicos
- Full-text: Para busquedas de texto
""")

print("\n[Indice Creado]")
print("  En el modelo Producto, se creo un indice en el campo 'nombre'")
print("  Definido en Meta.indexes como: models.Index(fields=['nombre'], name='nombre_idx')")

print("\n[Verificacion]")
with connection.cursor() as cursor:
    # SQLite
    cursor.execute("SELECT name FROM sqlite_master WHERE type='index' AND name LIKE '%nombre%'")
    indices = cursor.fetchall()
    if indices:
        print("  Indices encontrados:")
        for idx in indices:
            print("    - {}".format(idx[0]))
    else:
        print("  No hay indices explicitos creados (SQLite puede crear automaticamente)")

print("\n[Busqueda con Indice]")
print("Codigo:")
print("  productos_busca = Producto.objects.filter(nombre__icontains='Del')")

productos_busca = Producto.objects.filter(nombre__icontains='Del')
print("\n[OK] Busqueda rapida (con indice) encontro {} producto(s):\n".format(productos_busca.count()))
for p in productos_busca:
    print("  - {}: ${}".format(p.nombre, p.precio))

print("\n[Impacto de Indices]")
print("""
  Sin Indice: Query full scan = ~10ms (depende del tamano de tabla)
  Con Indice: Busqueda binaria = ~0.1ms
  Mejora: 100x mas rapido en tablas grandes (millones de registros)
""")

# ============================================================================
# EJERCICIO 6: EXCLUSIÓN DE CAMPOS DEL MODELO
# ============================================================================
print("\n" + "=" * 80)
print("EJERCICIO 6: EXCLUSION DE CAMPOS DEL MODELO")
print("=" * 80)

print("\n[Tarea] Recuperar todos los productos excluyendo el campo 'disponible'")
print("\nCodigo:")
print("  productos_sin_disponible = Producto.objects.all().values('id', 'nombre', 'precio')")

productos_sin_disponible = Producto.objects.all().values('id', 'nombre', 'precio')

print("\n[OK] Resultados (sin campo 'disponible'):\n")
for p in productos_sin_disponible[:3]:
    print("  - {}".format(dict(p)))
print("  ... ({} productos totales)\n".format(productos_sin_disponible.count()))

print("[Alternativa con exclude]")
print("Codigo:")
print("  productos_exclude = Producto.objects.all().values('id', 'nombre', 'precio')")

print("\n[Explicacion]")
print("""
  Django ofrece varias formas de excluir campos:
  
  1. values() - Retorna diccionarios con solo los campos especificados
  2. values_list() - Similar a values() pero retorna tuplas
  3. defer() - Carga los campos especificados mas tarde (lazy loading)
  4. only() - Carga SOLO los campos especificados (opuesto a defer)
  
  Beneficios:
  - Reduce transferencia de datos
  - Mejora rendimiento en tablas grandes
  - Util cuando necesitas campos especificos
  
  Ejemplo de defer (carga diferida):
  Producto.objects.defer('disponible')  # Se cargara cuando se acceda
  
  Ejemplo de only (carga explicita):
  Producto.objects.only('nombre', 'precio')  # Solo estos campos
""")

# ============================================================================
# EJERCICIO 7: AÑADIENDO ANOTACIONES EN CONSULTAS
# ============================================================================
print("\n" + "=" * 80)
print("EJERCICIO 7: ANADIENDO ANOTACIONES EN CONSULTAS")
print("=" * 80)

print("\n[Tarea] Calcular precio_con_impuesto (impuesto del 16%)")
print("\nCodigo:")
print("""
  from django.db.models import F, ExpressionWrapper, DecimalField
  
  productos_con_impuesto = Producto.objects.annotate(
      precio_con_impuesto=ExpressionWrapper(
          F('precio') * 1.16,
          output_field=DecimalField()
      )
  )
""")

from decimal import Decimal
productos_con_impuesto = Producto.objects.annotate(
    precio_con_impuesto=ExpressionWrapper(
        F('precio') * Decimal('1.16'),
        output_field=DecimalField(max_digits=7, decimal_places=2)
    )
).values('nombre', 'precio', 'precio_con_impuesto')

print("\n[OK] Resultados con impuesto (16%):\n")
print("  {:<25} {:<20} {:<20}".format('Producto', 'Precio Original', 'Con Impuesto'))
print("  {}".format('-'*65))
for p in productos_con_impuesto[:5]:
    print("  {:<25} ${:<19} ${:<19}".format(p['nombre'], p['precio'], p['precio_con_impuesto']))
print("  ... ({} productos totales)".format(productos_con_impuesto.count()))

print("\n[Ventajas de Annotate]")
print("""
  - Agregar campos calculados sin crear nuevas tablas
  - Mantener la instancia del modelo
  - Usable en filtros posteriores
  - Mejora rendimiento vs calcular en Python
""")

# ============================================================================
# EJERCICIO 8: PASANDO PARÁMETROS A raw()
# ============================================================================
print("\n" + "=" * 80)
print("EJERCICIO 8: PASANDO PARAMETROS A raw()")
print("=" * 80)

print("\n[Tarea] Ejecutar raw() con parametros (prevenir SQL injection)")
print("\nCodigo:")
print("""
  precio_minimo = 100
  productos_param = Producto.objects.raw(
      'SELECT * FROM productos_producto WHERE precio > %s',
      [precio_minimo]
  )
""")

precio_minimo = 100
productos_param = Producto.objects.raw(
    'SELECT * FROM productos_producto WHERE precio > %s',
    [precio_minimo]
)

print("\n[OK] Productos con precio > ${}:\n".format(precio_minimo))
for p in productos_param:
    print("  - {}: ${}".format(p.nombre, p.precio))

print("\n[Diferencias y Beneficios]")
print("""
SIN PARAMETROS (INSEGURO):
  sql = f'SELECT * FROM productos_producto WHERE precio > {precio}'
  X Vulnerable a SQL injection
  X Codigo repetitivo
  X Dificil de mantener
  
CON PARAMETROS (SEGURO):
  sql = 'SELECT * FROM productos_producto WHERE precio > %s'
  params = [precio]
  [OK] Previene SQL injection
  [OK] Manejo automatico de tipos
  [OK] Mas legible y mantenible
  [OK] Reutilizable con diferentes parametros
  
PLACEHOLDERS:
  - SQLite: %s
  - PostgreSQL: %s
  - MySQL: %s
  - SQL Server: ?
""")

# ============================================================================
# EJERCICIO 9: EJECUTANDO SQL PERSONALIZADO DIRECTAMENTE
# ============================================================================
print("\n" + "=" * 80)
print("EJERCICIO 9: EJECUTANDO SQL PERSONALIZADO DIRECTAMENTE")
print("=" * 80)

print("\n[Tarea] Usar connection.cursor() para INSERT, UPDATE, DELETE")

print("\n[1. INSERT]")
print("Codigo:")
print("""
  with connection.cursor() as cursor:
      cursor.execute(
          'INSERT INTO productos_producto (nombre, precio, disponible) VALUES (%s, %s, %s)',
          ['Router WiFi', 89.99, 1]
      )
""")

with connection.cursor() as cursor:
    cursor.execute(
        'INSERT INTO productos_producto (nombre, precio, disponible) VALUES (%s, %s, %s)',
        ['Router WiFi', 89.99, 1]
    )
print("[OK] INSERT ejecutado correctamente")

print("\n[2. SELECT despues del INSERT]")
with connection.cursor() as cursor:
    cursor.execute("SELECT nombre, precio FROM productos_producto WHERE nombre=%s", ['Router WiFi'])
    resultado = cursor.fetchone()
    print("[OK] Producto insertado: {} - ${}".format(resultado[0], resultado[1]))

print("\n[3. UPDATE]")
print("Codigo:")
print("""
  with connection.cursor() as cursor:
      cursor.execute(
          'UPDATE productos_producto SET precio = %s WHERE nombre = %s',
          [79.99, 'Router WiFi']
      )
""")

with connection.cursor() as cursor:
    cursor.execute(
        'UPDATE productos_producto SET precio = %s WHERE nombre = %s',
        [79.99, 'Router WiFi']
    )
print("[OK] UPDATE ejecutado correctamente")

with connection.cursor() as cursor:
    cursor.execute("SELECT precio FROM productos_producto WHERE nombre=%s", ['Router WiFi'])
    nuevo_precio = cursor.fetchone()[0]
    print("[OK] Nuevo precio: ${}".format(nuevo_precio))

print("\n[4. DELETE]")
print("Codigo:")
print("""
  with connection.cursor() as cursor:
      cursor.execute(
          'DELETE FROM productos_producto WHERE nombre = %s',
          ['Router WiFi']
      )
""")

with connection.cursor() as cursor:
    cursor.execute(
        'DELETE FROM productos_producto WHERE nombre = %s',
        ['Router WiFi']
    )
print("[OK] DELETE ejecutado correctamente")

print("\n[Cuando usar connection.cursor()]")
print("""
CASOS DE USO APROPIADOS:
[OK] Operaciones SQL muy complejas
[OK] Procedimientos almacenados
[OK] Queries que requieren features especificos de BD
[OK] Bulk operations de alto rendimiento
[OK] Queries que no caben en ORM

CASOS DE USO INAPROPIADOS:
X Operaciones simples (usar ORM)
X Cuando no necesitas SQL directo
X Sin validacion de entrada
X Sin manejo de transacciones
X Sin logging de cambios

CONSIDERACIONES:
- Siempre usar parametros para prevenir SQL injection
- Transacciones deben manejarse explicitamente
- No hay validacion de modelo automatica
- No hay signals de Django
""")

# ============================================================================
# EJERCICIO 10: CONEXIONES Y CURSORES
# ============================================================================
print("\n" + "=" * 80)
print("EJERCICIO 10: CONEXIONES Y CURSORES")
print("=" * 80)

print("\n[Tarea] Crear conexion manual y recuperar datos con cursor")

print("\n[Informacion de Conexion Actual]")
print("  Motor de BD: {}".format(connection.settings_dict['ENGINE']))
print("  Base de datos: {}".format(connection.settings_dict['NAME']))
print("  Alias: default")

print("\n[Ejemplo 1: Cursor Simple]")
print("Codigo:")
print("""
  with connection.cursor() as cursor:
      cursor.execute('SELECT COUNT(*) FROM productos_producto')
      count = cursor.fetchone()[0]
""")

with connection.cursor() as cursor:
    cursor.execute('SELECT COUNT(*) FROM productos_producto')
    count = cursor.fetchone()[0]
    print("[OK] Total de productos: {}".format(count))

print("\n[Ejemplo 2: Cursor con fetchall()]")
print("Codigo:")
print("""
  with connection.cursor() as cursor:
      cursor.execute('SELECT nombre, precio FROM productos_producto LIMIT 5')
      filas = cursor.fetchall()
""")

with connection.cursor() as cursor:
    cursor.execute('SELECT nombre, precio FROM productos_producto LIMIT 5')
    filas = cursor.fetchall()
    print("[OK] Primeros 5 productos:\n")
    for fila in filas:
        print("    {:<25} ${}".format(fila[0], fila[1]))

print("\n[Ejemplo 3: Cursor con fetchone()]")
print("Codigo:")
print("""
  with connection.cursor() as cursor:
      cursor.execute('SELECT * FROM productos_producto ORDER BY precio DESC LIMIT 1')
      producto_caro = cursor.fetchone()
""")

with connection.cursor() as cursor:
    cursor.execute('SELECT * FROM productos_producto ORDER BY precio DESC LIMIT 1')
    producto_caro = cursor.fetchone()
    print("[OK] Producto mas caro: {} - ${}".format(producto_caro[1], producto_caro[2]))

print("\n[VENTAJAS del Cursor directo]")
print("""
[OK] Control total sobre SQL
[OK] Mejor rendimiento en operaciones masivas
[OK] Acceso a features especificas de BD
[OK] Ideal para queries muy complejas
[OK] Transacciones explicitas
""")

print("\n[DESVENTAJAS del Cursor directo]")
print("""
X Sin validacion automatica
X Sin mapeo a modelos (manual)
X Sin signals de Django
X Manejo manual de transacciones
X Mas codigo para operaciones simples
X Sin proteccion contra SQL injection (sin parametros)
""")

print("\n[VENTAJAS del ORM]")
print("""
[OK] Abstraccion de BD
[OK] Mapeo automatico a modelos
[OK] Signals de Django
[OK] Validacion automatica
[OK] Sintaxis Pythonic
[OK] Proteccion contra SQL injection
""")

print("\n[DESVENTAJAS del ORM]")
print("""
X Menos control sobre SQL
X Puede ser mas lento (queries complejas)
X Overhead en operaciones muy simples
X Limitaciones en ciertas features
""")

# ============================================================================
# EJERCICIO 11: INVOCACIÓN A PROCEDIMIENTOS ALMACENADOS
# ============================================================================
print("\n" + "=" * 80)
print("EJERCICIO 11: INVOCACION A PROCEDIMIENTOS ALMACENADOS")
print("=" * 80)

print("\n[Investigacion] Que son los procedimientos almacenados?")
print("""
Un procedimiento almacenado es un conjunto de declaraciones SQL precompiladas
que se almacenan en la base de datos y pueden ser ejecutadas desde aplicaciones.

CARACTERISTICAS:
1. Precompilados: Se compilan una sola vez
2. Reutilizables: Pueden ser llamados multiples veces
3. Transaccionales: Pueden incluir control de transacciones
4. Logica en BD: Permiten mover logica de negocio a la BD
5. Mejor rendimiento: Mas rapidos que multiples queries

SINTAXIS GENERAL:
  CREATE PROCEDURE nombre_procedimiento (PARAMETROS)
  BEGIN
    -- Logica SQL
  END
""")

print("\n[Creacion de Procedimiento Almacenado de Prueba]")
print("\nNOTA: SQLite no soporta procedimientos almacenados nativamente.")
print("Para demostracion, se usa una aproximacion simulada.\n")

print("Si usaras MySQL, PostgreSQL, SQL Server:")
print("""
CREATE PROCEDURE obtener_productos_por_precio (IN precio_max DECIMAL)
BEGIN
    SELECT nombre, precio FROM productos
    WHERE precio < precio_max
    ORDER BY precio DESC;
END;
""")

print("\n[Invocacion con cursor.callproc() - Concepto]")
print("""
Codigo (para MySQL/PostgreSQL/SQL Server):
  with connection.cursor() as cursor:
      cursor.callproc('obtener_productos_por_precio', [100])
      resultados = cursor.fetchall()
""")

print("\n[Simulacion en SQLite usando Funcion]")
print("Ya que SQLite no tiene procedimientos, usamos una aproximacion alternativa:")

print("\nCodigo alternativo:")
print("""
  # Crear una vista SQL (similar a procedimiento)
  with connection.cursor() as cursor:
      cursor.execute('''
          CREATE VIEW IF NOT EXISTS productos_baratos AS
          SELECT nombre, precio FROM productos_producto
          WHERE precio < 100
      ''')
      
      # Consultar la vista
      cursor.execute('SELECT * FROM productos_baratos')
      resultados = cursor.fetchall()
""")

# Crear una vista para la demostracion
try:
    with connection.cursor() as cursor:
        cursor.execute('''
            DROP VIEW IF EXISTS productos_baratos
        ''')
        cursor.execute('''
            CREATE VIEW productos_baratos AS
            SELECT nombre, precio FROM productos_producto
            WHERE precio < 100
        ''')
        
        cursor.execute('SELECT * FROM productos_baratos')
        resultados = cursor.fetchall()
        
        print("\n[OK] Vista 'productos_baratos' creada")
        print("[OK] Productos con precio < 100:\n")
        for row in resultados:
            print("    - {}: ${}".format(row[0], row[1]))
except Exception as e:
    print("\nX Error al crear vista: {}".format(e))

print("\n[Comparacion: Procedimientos vs Alternativas]")
print("""
PROCEDIMIENTOS ALMACENADOS:
[OK] Mejor rendimiento
[OK] Logica centralizada en BD
[OK] Reutilizable en multiples aplicaciones
X Acoplamiento a BD especifica
X Dificil de versionear
X Testing complicado

VISTAS (SQL):
[OK] Abstraccion de queries complejas
[OK] Reutilizable
X Solo lectura (normalmente)
X No maneja logica compleja

ORM (Django):
[OK] Agnostico de BD
[OK] Control de versiones
[OK] Testing facil
X Menos control sobre optimizacion
X Puede ser mas lento
""")

print("\n[Cuando usar Procedimientos Almacenados]")
print("""
USA PROCEDIMIENTOS SI:
[OK] Necesitas logica muy compleja en BD
[OK] Operaciones batch/masivas criticas
[OK] Multiples aplicaciones usan la BD
[OK] Necesitas triggers y constraints complejos

USA ORM (Django) SI:
[OK] Aplicacion de una unica capa
[OK] Cambios frecuentes en logica
[OK] Necesitas portabilidad entre BD
[OK] Prioriza mantenibilidad
[OK] Testing automatizado importante
""")

# ============================================================================
# RESUMEN FINAL
# ============================================================================
print("\n" + "=" * 80)
print("RESUMEN Y CONCLUSIONES")
print("=" * 80)

print("""
TOTAL DE PRODUCTOS EN BASE DE DATOS: {}

EJERCICIOS COMPLETADOS:
[OK] 1. Recuperacion basica de registros
[OK] 2. Aplicacion de filtros (>, startswith, booleanos)
[OK] 3. Ejecucion de SQL raw()
[OK] 4. Mapeo de campos SQL a modelos
[OK] 5. Indices en bases de datos
[OK] 6. Exclusion de campos
[OK] 7. Anotaciones con calculos
[OK] 8. Parametros en raw() (SQL injection prevention)
[OK] 9. SQL directo con cursor
[OK] 10. Conexiones y cursores
[OK] 11. Procedimientos almacenados (concepto)

MEJORES PRACTICAS APRENDIDAS:
1. Usar ORM (Django QuerySet) para 90% de casos
2. Usar raw() cuando sea necesario SQL especifico
3. Usar cursor solo para casos muy especiales
4. Siempre usar parametros en queries (prevenir SQL injection)
5. Crear indices en campos frecuentemente buscados
6. Usar defer() y only() para optimizar queries grandes
7. Usar annotate() para campos calculados
8. Considerar cache para queries repetidas
9. Usar select_related() y prefetch_related() para evitar N+1 queries
10. Monitorear queries con django.db.connection.queries en DEBUG mode

COMANDOS UTILES:
  python manage.py shell          # Acceso interactivo
  python manage.py dbshell        # Acceso directo a BD
  python manage.py sqlmigrate     # Ver SQL de migraciones
  python manage.py inspectdb      # Generar modelos desde BD existente
""".format(Producto.objects.count()))

print("\n" + "=" * 80)
print("FIN DE EJERCICIOS")
print("=" * 80)
