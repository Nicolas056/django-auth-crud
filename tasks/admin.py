from django.contrib import admin
from .models import Task

# Register your models here.
# mostrando campos de solo lectura para ver en pantalla


class TaskAdmin(admin.ModelAdmin):
    readonly_fields = ("created", )


# dandole acceso a la tabla al panel de administrador
admin.site.register(Task, TaskAdmin)
