from django import forms
from .models import Task

# creando formulario con django a partir del modelo Task


class TaskForm(forms.ModelForm):
    class Meta:
        # primero colocamos importamos el modelo y decimos de donde viene
        model = Task
        # se anotan los campos del modelo a utilizar en el formulario
        fields = ['title', 'descripcion', 'important']
        # especificando datos de los imputs que se generan
        # estilizando los elementos que se generaron desde django forms
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Coloca el Titulo'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Coloca una descripción'}),
            'important': forms.CheckboxInput(attrs={'class': 'form-check-input m-auto'}),
        }
