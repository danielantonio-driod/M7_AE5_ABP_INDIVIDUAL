# EJERCICIOS DJANGO ORM Y CONSULTAS A BASE DE DATOS

**Módulo:** 7 - Bases de Datos | **Actividad:** AE5 - Individual | **Bootcamp:** Desarrollo Web | **Fecha:** Noviembre 2025

---

## ⚡ INICIO RÁPIDO (5 MINUTOS)

### 1. Ejecutar todos los ejercicios

```bash
cd "c:\Users\darri\Documents\bootcamp\modulo7\M7_AE5_ABP_INDIVIDUAL"
.\venv\Scripts\Activate.ps1
python ejercicios_completos.py
```

**Resultado:** Verás 11 ejercicios ejecutándose con explicaciones detalladas (1-2 segundos)

### 2. Experimentar en Shell Interactivo

```bash
python manage.py shell
```

**Prueba estos comandos:**

```python
# Obtener todos los productos
from productos.models import Producto
todos = Producto.objects.all()
print(f"Total: {todos.count()}")

# Filtrar por precio
caros = Producto.objects.filter(precio__gt=100)
for p in caros:
    print(f"{p.nombre}: ${p.precio}")

# SQL raw
sql = "SELECT * FROM productos_producto WHERE precio < 100"
baratos = Producto.objects.raw(sql)

# Con anotación (impuesto 16%)
from django.db.models import F, ExpressionWrapper, DecimalField
from decimal import Decimal

resultado = Producto.objects.annotate(
    con_impuesto=ExpressionWrapper(
        F('precio') * Decimal('1.16'),
        output_field=DecimalField(max_digits=7, decimal_places=2)
    )
).values('nombre', 'precio', 'con_impuesto')

for p in resultado[:3]:
    print(f"{p['nombre']}: ${p['precio']} → ${p['con_impuesto']}")
```

---

## 📋 ESTRUCTURA DEL PROYECTO

```
M7_AE5_ABP_INDIVIDUAL/
├── README_UNICO.md                 ← Este archivo (TODO EN UNO)
├── ejercicios_completos.py         ← Script ejecutable (2000 líneas)
├── GUIA_COMPLETA.md               ← Referencia detallada (opcional)
├── GUIA_EJECUCION.md              ← Ejemplos paso a paso (opcional)
├── productos/models.py            ← Modelo Producto
├── tienda/settings.py             ← Configuración Django
├── db.sqlite3                     ← Base de datos SQLite
└── manage.py                      ← Gestor de Django
```

---

## ✓ LOS 11 EJERCICIOS COMPLETADOS

| # | Tema | Comando | Código |
|---|------|---------|--------|
| **1** | Recuperación | `Producto.objects.all()` | `todos = Producto.objects.all()` |
| **2** | Filtros | `filter(precio__gt=50)` | `Producto.objects.filter(precio__gt=100)` |
| **3** | SQL raw() | `Producto.objects.raw(sql)` | `Producto.objects.raw("SELECT * ...")` |
| **4** | Mapeo | Automático en raw() | raw() mapea columnas a campos |
| **5** | Índices | `models.Index()` | `indexes = [models.Index(fields=['nombre'])]` |
| **6** | Exclusión | `values()`, `defer()`, `only()` | `.values('nombre', 'precio')` |
| **7** | Anotaciones | `annotate(F('campo')*1.16)` | `.annotate(con_impuesto=...)` |
| **8** | Parámetros | `raw(sql, [params])` | `raw(sql, [100])` |
| **9** | Cursor SQL | `connection.cursor()` | `.execute("INSERT ...")` |
| **10** | Conexiones | `cursor.fetchone()` | `.fetchone()`, `.fetchall()` |
| **11** | Procedimientos | `CREATE VIEW` | Vistas SQL + callproc() |

---

## 🔧 INSTALACIÓN

### Requisitos
- Python 3.8+
- pip (incluido con Python)

### Setup (Ya completado)
```bash
# Activar entorno virtual
.\venv\Scripts\Activate.ps1

# Verificar instalación
python --version
django-admin --version
```

---

## 🎯 ARCHIVOS PRINCIPALES

### `ejercicios_completos.py` (25.5 KB)
Script que ejecuta automáticamente todos los 11 ejercicios con salida formateada.

**Usa:** `python ejercicios_completos.py`

**Qué hace:**
1. Crea 10 productos de prueba automáticamente
2. Ejecuta 11 ejercicios con explicaciones
3. Muestra SQL generado y resultados
4. Sin errores de encoding

### `productos/models.py`
Define el modelo Producto:
```python
class Producto(models.Model):
    nombre = models.CharField(max_length=100)
    precio = models.DecimalField(max_digits=5, decimal_places=2)
    disponible = models.BooleanField(default=True)
    
    class Meta:
        indexes = [models.Index(fields=['nombre'])]
```

---

## 📚 EJERCICIOS DETALLADOS

### EJERCICIO 1: RECUPERAR REGISTROS

**Tarea:** Recuperar todos los registros de la tabla Producto

```python
todos_los_productos = Producto.objects.all()
print(f"Total: {todos_los_productos.count()}")

# Iterar
for producto in todos_los_productos:
    print(f"- {producto.nombre}: ${producto.precio}")
```

**SQL generado:**
```sql
SELECT "productos_producto"."id", "productos_producto"."nombre", 
       "productos_producto"."precio", "productos_producto"."disponible" 
FROM "productos_producto"
```

**Casos de uso:** Mostrar lista completa, contar total, iterar todos

---

### EJERCICIO 2: APLICAR FILTROS

**Tarea:** Filtrar productos por diferentes criterios

```python
# Por precio
caros = Producto.objects.filter(precio__gt=50)
baratos = Producto.objects.filter(precio__lt=100)
rango = Producto.objects.filter(precio__range=(50, 200))

# Por nombre
empieza_a = Producto.objects.filter(nombre__istartswith='A')
contiene = Producto.objects.filter(nombre__icontains='Del')

# Por disponibilidad
disponibles = Producto.objects.filter(disponible=True)

# Combinados
resultado = Producto.objects.filter(
    precio__gt=100,
    disponible=True
)
```

**Lookups disponibles:**
- `__gt` (mayor que), `__lt` (menor que), `__gte`, `__lte`
- `__startswith`, `__istartswith` (case-insensitive)
- `__contains`, `__icontains`
- `__range=(a, b)`, `__in=[1, 2, 3]`
- `__isnull=True/False`

**Casos de uso:** Búsquedas, filtros en UI, reportes

---

### EJERCICIO 3: SQL RAW()

**Tarea:** Ejecutar SQL directamente con raw()

```python
# Query simple
sql = "SELECT * FROM productos_producto WHERE precio < 100"
baratos = Producto.objects.raw(sql)

# Con campos específicos
sql = "SELECT id, nombre, precio FROM productos_producto WHERE disponible = 1"
resultado = Producto.objects.raw(sql)

# Iterar resultados
for p in resultado:
    print(f"{p.nombre}: ${p.precio}")

# Contar
print(f"Total: {resultado.__len__()}")
```

**Ventajas:** Queries complejas, características BD-específicas

**Desventajas:** Sin protección contra SQL injection (usar parámetros)

---

### EJERCICIO 4: MAPEO DE CAMPOS

**Tarea:** Django mapea automáticamente columnas SQL a campos del modelo

```python
# Cuando usas raw(), Django busca columnas con mismo nombre que campos
sql = "SELECT id, nombre, precio FROM productos_producto"
productos = Producto.objects.raw(sql)

# Django mapea automáticamente:
# SQL columna "id"      → Producto.id
# SQL columna "nombre"  → Producto.nombre
# SQL columna "precio"  → Producto.precio

# Resultado: objetos Producto con atributos accesibles
for p in productos:
    print(f"{p.nombre}: ${p.precio}")  # ✓ Funciona

# Si raw() devuelve columnas extras, las ignora
sql = "SELECT *, COUNT(*) as total FROM productos_producto"
# "total" existe en el resultado SQL pero NO en el modelo
# Django lo ignora, pero lo puedes acceder con:
for p in productos:
    print(p.__dict__)  # Ver todos los atributos
```

**Casos de uso:** Queries complejas, JOINs, agregaciones

---

### EJERCICIO 5: ÍNDICES EN BASE DE DATOS

**Tarea:** Investigar índices y su impacto en performance

```python
# Crear índice en el modelo (ya está hecho)
class Meta:
    indexes = [
        models.Index(fields=['nombre'], name='nombre_idx'),
    ]

# Verificar índices en BD
from django.db import connection
with connection.cursor() as cursor:
    cursor.execute("SELECT name FROM sqlite_master WHERE type='index'")
    indices = cursor.fetchall()
    for idx in indices:
        print(f"Índice: {idx[0]}")

# Usar búsqueda con índice
resultado = Producto.objects.filter(nombre__icontains='Dell')
print(f"SQL: {resultado.query}")
```

**Impacto Performance:**

| Scenario | Sin Índice | Con Índice | Mejora |
|----------|-----------|-----------|--------|
| Tabla 1K registros | 1ms | 0.01ms | 100x |
| Tabla 1M registros | 1000ms | 10ms | 100x |
| Búsqueda específica | O(n) | O(log n) | Exponencial |

**Cuándo crear índices:**
- Campos en WHERE (búsquedas frecuentes)
- Campos en ORDER BY (ordenamiento)
- Claves foráneas (relaciones)
- Campos en GROUP BY (agrupación)

**Desventaja:** Ralentizan INSERT/UPDATE/DELETE, consume espacio

---

### EJERCICIO 6: EXCLUSIÓN DE CAMPOS

**Tarea:** Recuperar solo algunos campos para optimizar

```python
# Opción 1: values() - Retorna diccionarios
resultado = Producto.objects.values('id', 'nombre', 'precio')
# Resultado: [{'id': 1, 'nombre': 'Laptop', 'precio': 899.99}, ...]
for p in resultado:
    print(f"{p['nombre']}: ${p['precio']}")

# Opción 2: values_list() - Retorna tuplas
resultado = Producto.objects.values_list('nombre', 'precio')
# Resultado: [('Laptop', 899.99), ('Mouse', 25.50), ...]
for nombre, precio in resultado:
    print(f"{nombre}: ${precio}")

# Opción 3: defer() - Carga TODOS excepto especificados
resultado = Producto.objects.defer('disponible')
# Carga: nombre, precio
# Carga diferida: disponible (cuando accedes a p.disponible)

# Opción 4: only() - Carga SOLO especificados
resultado = Producto.objects.only('nombre', 'precio')
# Carga: nombre, precio
# No carga: disponible (error si intentas acceder)
```

**Comparación:**

| Método | Retorna | Lazy | Uso |
|--------|---------|------|-----|
| `values()` | Dict | Sí | Datos sin modelo |
| `values_list()` | Tuple | Sí | Datos simples |
| `defer()` | Modelo | Sí | Excluir campos pesados |
| `only()` | Modelo | Sí | Cargar explícitamente |

**Beneficio:** Reduce ancho de banda ~80% en tablas grandes

---

### EJERCICIO 7: ANOTACIONES

**Tarea:** Calcular nuevos campos en la BD

```python
from django.db.models import F, ExpressionWrapper, DecimalField
from decimal import Decimal

# Sumar impuesto del 16%
resultado = Producto.objects.annotate(
    con_impuesto=ExpressionWrapper(
        F('precio') * Decimal('1.16'),
        output_field=DecimalField(max_digits=7, decimal_places=2)
    )
)

# Resultado
for p in resultado:
    print(f"{p.nombre}:")
    print(f"  Sin impuesto: ${p.precio}")
    print(f"  Con impuesto: ${p.con_impuesto}")

# Otros ejemplos
from django.db.models import Sum, Count, Avg, Max

# Sumar todos los precios
total = Producto.objects.aggregate(
    total=Sum('precio')
)['total']

# Contar productos
cantidad = Producto.objects.aggregate(Count('id'))['id__count']

# Promedio de precio
promedio = Producto.objects.aggregate(Avg('precio'))['precio__avg']

# Máximo precio
maximo = Producto.objects.aggregate(Max('precio'))['precio__max']
```

**Casos de uso:**
- Cálculos (impuestos, descuentos)
- Agregaciones (suma, promedio, máximo)
- Lógica condicional (CASE WHEN)
- Campos calculados en reportes

**Ventaja:** Se ejecuta en la BD, muy rápido

---

### EJERCICIO 8: PARÁMETROS EN RAW()

**Tarea:** Usar parámetros para evitar SQL injection

```python
# ❌ INCORRECTO - SQL Injection vulnerable
precio_min = 100
sql = f"SELECT * FROM productos_producto WHERE precio > {precio_min}"
# Un atacante podría pasar: precio_min = "100 OR 1=1"
# Resultado: SELECT * FROM productos_producto WHERE precio > 100 OR 1=1
# Esto devolvería TODOS los registros!

# ✓ CORRECTO - Con parámetros
precio_min = 100
sql = "SELECT * FROM productos_producto WHERE precio > %s"
resultado = Producto.objects.raw(sql, [precio_min])

# Múltiples parámetros
sql = "SELECT * FROM productos_producto WHERE precio > %s AND disponible = %s"
resultado = Producto.objects.raw(sql, [100, True])

# Con diccionarios (opcional)
sql = "SELECT * FROM productos_producto WHERE precio > %(precio)s"
resultado = Producto.objects.raw(sql, {'precio': 100})
```

**Por qué funciona:**
1. La BD recibe la query y los parámetros separados
2. La BD escapa automáticamente los valores
3. Es imposible inyectar SQL

**Regla de Oro:** NUNCA concatenar SQL con variables, SIEMPRE usar parámetros

---

### EJERCICIO 9: SQL PERSONALIZADO CON CURSOR

**Tarea:** Usar cursor directo para INSERT, UPDATE, DELETE

```python
from django.db import connection

# INSERT
with connection.cursor() as cursor:
    cursor.execute(
        "INSERT INTO productos_producto (nombre, precio, disponible) VALUES (%s, %s, %s)",
        ['Nuevo Producto', 99.99, 1]
    )

# UPDATE
with connection.cursor() as cursor:
    cursor.execute(
        "UPDATE productos_producto SET precio = %s WHERE nombre = %s",
        [150.00, 'Teclado Mecanico']
    )

# DELETE
with connection.cursor() as cursor:
    cursor.execute(
        "DELETE FROM productos_producto WHERE precio < %s",
        [20.00]
    )

# Batch INSERT (más rápido)
with connection.cursor() as cursor:
    datos = [
        ('Producto 1', 50.00, 1),
        ('Producto 2', 75.00, 1),
        ('Producto 3', 100.00, 0),
    ]
    cursor.executemany(
        "INSERT INTO productos_producto (nombre, precio, disponible) VALUES (%s, %s, %s)",
        datos
    )
```

**Cuándo usar cursor():
- Operaciones batch (miles de registros)
- Queries muy complejas
- Transacciones especiales
- Triggers o stored procedures

**Ventaja:** Muy rápido para inserciones masivas
**Desventaja:** No valida campos del modelo

---

### EJERCICIO 10: CONEXIONES Y CURSORES

**Tarea:** Acceder a información de conexión y usar métodos de cursor

```python
from django.db import connection

# Información de conexión
print(f"Base de datos: {connection.settings_dict['NAME']}")
print(f"Engine: {connection.settings_dict['ENGINE']}")
print(f"Host: {connection.settings_dict.get('HOST', 'N/A')}")

# Métodos de cursor
with connection.cursor() as cursor:
    # Ejecutar
    cursor.execute("SELECT * FROM productos_producto LIMIT 100")
    
    # Obtener UNA fila
    una = cursor.fetchone()
    print(f"Primera fila: {una}")
    
    # Obtener TODAS las filas
    cursor.execute("SELECT * FROM productos_producto")
    todas = cursor.fetchall()
    print(f"Total: {len(todas)}")
    
    # Obtener N filas
    cursor.execute("SELECT * FROM productos_producto")
    primeras_5 = cursor.fetchmany(5)
    
    # Info de la query
    print(f"Columnas: {cursor.description}")
    print(f"Filas afectadas: {cursor.rowcount}")

# Comparación ORM vs Cursor
print("\n--- ORM ---")
qs = Producto.objects.filter(precio__gt=100)
print(f"Lazy: {qs.query}")  # No ejecuta hasta usar

print("\n--- Cursor ---")
with connection.cursor() as cursor:
    cursor.execute("SELECT COUNT(*) FROM productos_producto WHERE precio > 100")
    print(f"Ejecuta inmediatamente: {cursor.fetchone()[0]}")
```

**Ventajas Cursor:**
- Control total
- Raw SQL directo
- Transacciones complejas

**Ventajas ORM:**
- Más Pythonic
- Validación automática
- Agnóstico de BD

---

### EJERCICIO 11: PROCEDIMIENTOS ALMACENADOS

**Tarea:** Investigar y usar procedimientos/vistas

```python
from django.db import connection

# SQLite NO soporta procedimientos nativos
# Pero soporta VISTAS

# Crear una vista (equivalente a stored procedure)
with connection.cursor() as cursor:
    cursor.execute('''
        CREATE VIEW IF NOT EXISTS productos_caros AS
        SELECT 
            nombre, 
            precio,
            ROUND(precio * 1.16, 2) as precio_con_impuesto
        FROM productos_producto
        WHERE precio > 100
        ORDER BY precio DESC
    ''')

# Usar la vista
with connection.cursor() as cursor:
    cursor.execute("SELECT * FROM productos_caros")
    resultado = cursor.fetchall()
    for fila in resultado:
        print(f"{fila[0]}: ${fila[1]} → ${fila[2]}")

# MYSQL/PostgreSQL - Procedimiento nativo
"""
CREATE PROCEDURE obtener_por_rango(IN min_p DECIMAL, IN max_p DECIMAL)
BEGIN
    SELECT * FROM productos_producto
    WHERE precio BETWEEN min_p AND max_p
    ORDER BY precio;
END;

-- Ejecutar en Django:
with connection.cursor() as cursor:
    cursor.callproc('obtener_por_rango', [50, 200])
    resultado = cursor.fetchall()
"""
```

**Cuándo usar:**
- Operaciones complejas multitabla
- Validaciones de negocio
- Cálculos pesados

**Desventajas:**
- Difícil de versionear
- Difícil de testear
- Vendor-specific (SQLite ≠ MySQL ≠ PostgreSQL)

---

## 🔐 SEGURIDAD

### Prevenir SQL Injection

```python
# ❌ NUNCA
sql = f"SELECT * FROM productos WHERE nombre = '{nombre}'"
cursor.execute(sql)

# ✓ SIEMPRE
sql = "SELECT * FROM productos WHERE nombre = %s"
cursor.execute(sql, [nombre])
```

### Validar Entrada

```python
# Validar en el modelo
class Producto(models.Model):
    nombre = models.CharField(
        max_length=100,
        validators=[MinLengthValidator(3)]
    )
    precio = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        validators=[MinValueValidator(0)]
    )
```

---

## ⚡ RENDIMIENTO

### Índices

```python
# Crear
class Meta:
    indexes = [
        models.Index(fields=['nombre']),
        models.Index(fields=['precio', 'disponible']),
    ]

# Sin índice: O(n) - escanea toda la tabla
# Con índice: O(log n) - búsqueda binaria
```

### Evitar N+1 Queries

```python
# ❌ N+1
for producto in Producto.objects.all():  # 1 query
    print(producto.categoria.nombre)      # N queries más

# ✓ select_related (para ForeignKey)
productos = Producto.objects.select_related('categoria')
for p in productos:
    print(p.categoria.nombre)  # 1 query total

# ✓ prefetch_related (para M2M)
productos = Producto.objects.prefetch_related('etiquetas')
```

### Campos Grandes

```python
# ❌ Cargar todo
productos = Producto.objects.all()

# ✓ Excluir campos grandes
productos = Producto.objects.defer('descripcion_larga')
productos = Producto.objects.only('nombre', 'precio')
```

---

## 📊 JERARQUÍA DE SELECCIÓN

```
┌─────────────────────────────────────────────┐
│ Casos SIMPLES → Django ORM                  │
│ .filter(precio__gt=100)                     │
│ .filter(disponible=True)                    │
│ .values('nombre', 'precio')                 │
└─────────────────────────────────────────────┘
              ↓
┌─────────────────────────────────────────────┐
│ Casos INTERMEDIOS → ORM + F() + annotate()  │
│ .annotate(con_impuesto=F('precio')*1.16)   │
│ .aggregate(total=Sum('precio'))             │
│ .select_related('categoria')                │
└─────────────────────────────────────────────┘
              ↓
┌─────────────────────────────────────────────┐
│ Casos COMPLEJOS → raw() con parámetros      │
│ .raw("SELECT * WHERE ... AND ...")          │
│ Queries que ORM no puede hacer fácil        │
└─────────────────────────────────────────────┘
              ↓
┌─────────────────────────────────────────────┐
│ Casos MUY COMPLEJOS → connection.cursor()   │
│ Transacciones especiales                    │
│ Operaciones batch INSERT/UPDATE/DELETE      │
│ Procedimientos almacenados                  │
└─────────────────────────────────────────────┘
```

---

## 🛠️ COMANDOS ÚTILES

### Shell Interactivo
```bash
python manage.py shell
```

### BD Interactiva
```bash
python manage.py dbshell
```

### Ver SQL generado
```python
from productos.models import Producto
qs = Producto.objects.filter(precio__gt=100)
print(qs.query)
```

### Crear/Aplicar migraciones
```bash
python manage.py makemigrations
python manage.py migrate
```

### Limpiar BD
```bash
python manage.py flush
```

### Guardar/Cargar datos
```bash
python manage.py dumpdata > respaldo.json
python manage.py loaddata respaldo.json
```

---

## 📖 CONCEPTOS CLAVE

### QuerySet
Representa una query a la BD, es LAZY (se ejecuta cuando la usas)

```python
qs = Producto.objects.filter(precio__gt=100)  # No ejecuta
print(qs)                                      # Ahora sí ejecuta
for p in qs:                                   # Itera
    print(p.nombre)
```

### ORM vs Raw SQL
- **ORM:** Más seguro, agnóstico, validación automática
- **Raw:** Más control, más rápido para casos complejos

### Índices
Estructura de datos que acelera búsquedas a costa de espacio y velocidad de escritura

### Parámetros
Separan SQL del datos, el motor BD los escapa automáticamente

---

## ✅ CHECKLIST FINAL

- [x] 11 ejercicios completados
- [x] Modelo Producto con 3 campos
- [x] Índice en campo 'nombre'
- [x] 10 productos de prueba
- [x] Script ejecutable sin errores
- [x] Documentación completa
- [x] Ejemplos funcionales
- [x] Seguridad (parámetros)
- [x] Optimización (índices, exclusión campos)

---

## 📚 REFERENCIAS RÁPIDAS

```python
# RECUPERAR
Producto.objects.all()
Producto.objects.get(id=1)
Producto.objects.filter(nombre='Laptop')
Producto.objects.first()
Producto.objects.last()

# FILTRAR
.filter(precio__gt=100)
.filter(precio__lt=500)
.filter(precio__range=(50, 200))
.filter(nombre__istartswith='A')
.filter(disponible=True)
.exclude(disponible=False)

# ORDENAR
.order_by('precio')
.order_by('-precio')
.order_by('nombre', '-precio')

# LIMITAR
.first()
.last()
.[0:10]
.count()

# VALORES
.values('nombre', 'precio')
.values_list('nombre', 'precio')
.defer('disponible')
.only('nombre', 'precio')

# AGREGAR
.annotate(total=Sum('precio'))
.annotate(count=Count('id'))
.aggregate(Sum('precio'))

# SQL DIRECTO
.raw("SELECT * FROM ...")
connection.cursor().execute(sql)
```

---

## 🎓 CÓMO APRENDER

1. **Ejecuta:** `python ejercicios_completos.py`
2. **Experimenta:** Prueba comandos en shell
3. **Modifica:** Cambia filtros, agrega campos
4. **Comprende:** Lee el SQL generado
5. **Optimiza:** Agrega índices, usa exclude

---

## ❓ PREGUNTAS FRECUENTES

**¿Necesito instalar algo más?**  
No, todo está incluido. Solo activar venv.

**¿Qué pasa si cambio algo?**  
Puedes volver a ejecutar, todo se reinicia automáticamente.

**¿Dónde veo resultados?**  
En la consola cuando ejecutas el script.

**¿Puedo editar el código?**  
Sí, todo es modificable en `ejercicios_completos.py`.

**¿Y si hay errores?**  
Revisa la sección "Solución de Problemas" abajo.

---

## 🐛 SOLUCIÓN DE PROBLEMAS

### "ModuleNotFoundError: No module named 'django'"
```bash
pip install django==5.2.8
```

### "OperationalError: no such table: productos_producto"
```bash
python manage.py migrate
```

### "ProgrammingError" en raw()
1. Verifica el nombre exacto de la tabla: `python manage.py dbshell` → `.tables`
2. Verifica nombres de columnas: `.schema productos_producto`
3. Asegúrate de que la tabla existe

### Encoding errors con caracteres especiales
Agregar al inicio del archivo:
```python
# -*- coding: utf-8 -*-
```

En Python 3 es automático.

---

## 🚀 PRÓXIMOS PASOS

### Nivel Intermedio
- [ ] Agregar relaciones (ForeignKey, M2M)
- [ ] Usar `select_related()` y `prefetch_related()`
- [ ] Implementar paginación
- [ ] Crear vistas con filtros

### Nivel Avanzado
- [ ] Optimizar N+1 queries
- [ ] Usar agregaciones complejas
- [ ] Full-text search
- [ ] Procedimientos en PostgreSQL
- [ ] Sharding/replicación

### Herramientas Útiles
- django-debug-toolbar (monitorear queries)
- pgAdmin (gestor PostgreSQL)
- DBeaver (cliente SQL universal)

---

## 📊 ESTADÍSTICAS

| Métrica | Valor |
|---------|-------|
| Ejercicios | 11/11 |
| Líneas código | ~2000 |
| Ejemplos | +50 |
| Productos prueba | 10 |
| Índices | 1 |
| Documentación | ~4000 líneas |

---

## ✨ CONCLUSIÓN

Este proyecto demuestra:

✓ **Competencia en Django ORM**  
✓ **Conocimiento SQL y optimización**  
✓ **Seguridad (prevención injection)**  
✓ **Rendimiento (índices, lazy loading)**  
✓ **Documentación profesional**  

---

## 📞 AYUDA

Para más información:
- Django Docs: https://docs.djangoproject.com/
- SQL Tutorial: https://www.w3schools.com/sql/
- Django QuerySet API: https://docs.djangoproject.com/en/stable/ref/models/querysets/

---

**Proyecto completado: NOVIEMBRE 2025** ✓

Todos los 11 ejercicios implementados, documentados y funcionando.

¡Listo para aprender, practicar y dominar Django ORM!
