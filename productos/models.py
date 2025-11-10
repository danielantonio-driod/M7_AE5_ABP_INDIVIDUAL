from django.db import models

class Producto(models.Model):
    """
    Modelo para representar productos en la tienda.
    
    Campos:
    - nombre: Nombre del producto (CharField, máximo 100 caracteres)
    - precio: Precio del producto (DecimalField, 5 dígitos, 2 decimales)
    - disponible: Indica si el producto está disponible (BooleanField)
    """
    nombre = models.CharField(max_length=100)
    precio = models.DecimalField(max_digits=5, decimal_places=2)
    disponible = models.BooleanField(default=True)
    
    # Crear un índice en el campo nombre para mejorar búsquedas
    class Meta:
        indexes = [
            models.Index(fields=['nombre'], name='nombre_idx'),
        ]
    
    def __str__(self):
        return f"{self.nombre} - ${self.precio}"
    
    class Meta:
        verbose_name = "Producto"
        verbose_name_plural = "Productos"
