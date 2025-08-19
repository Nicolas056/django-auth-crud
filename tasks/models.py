from django.db import models
from django.contrib.auth.models import User

# Create your models here.
# creando las tablas de la db


class Task(models.Model):
    title = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True)
    # guardamos fecha y hora en que la tarea fue guardada
    created = models.DateTimeField(auto_now_add=True)
    # guardamos la fecha y hora en la que fue completada manualmente
    # con blank es opcional escribirlo para el administrador
    # pero para la base de datos es obligatorio ponen null
    dateCompleted = models.DateTimeField(null=True, blank=True)
    important = models.BooleanField(default=False)
    # tabla user ya viene creada desde django, hay que importarla
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    # referenciando el nombre de la tarea y de usuario
    def __str__(self):
        return self.title + ' - by ' + self.user.username
