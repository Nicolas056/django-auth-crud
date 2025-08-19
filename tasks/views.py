from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from django.http import HttpResponse
# crea la cookie en el navegador por nosotros
from django.contrib.auth import login, logout, authenticate
# para ver informacion unica que exista en la db y se cree mas veces
from django.db import IntegrityError
from .form import TaskForm
from .models import Task
from django.utils import timezone
# decorador que sirve para proteger las rutas referidas a la funcion
# permitiendo que el usuario no pueda ingresar a esa ruta si es que no esta logeado
from django.contrib.auth.decorators import login_required

# Create your views here.

# request es un parametro que tiene django para obtener informacion del cliente que haya visitado la pagina


def home(request):
    return render(request, 'home.html')


def signup(request):
    if request.method == 'GET':
        return render(request, 'signup.html', {
            'form': UserCreationForm
        })
    else:
        if request.POST['password1'] == request.POST['password2']:
            try:
                # si las contraseñas coinciden guardamos el usuario
                # como hacemos directamente la consulta a la base de datos, podria arrojarnos un error, por ende lo tenemos que manejar
                user = User.objects.create_user(
                    username=request.POST['username'], password=request.POST['password1'])
                user.save()  # lo guarda en la base de datos
                login(request, user)
                return redirect('tasks')
            except IntegrityError:
                return render(request, 'signup.html', {
                    'form': UserCreationForm,
                    'error': 'El usuario ya existe'
                })
        return render(request, 'signup.html', {
            'form': UserCreationForm,
            'error': 'Contraseñas no Coinciden'
        })


@login_required
def tasks(request):
    # haremos la consulta de todas las tareas del usuario actual en la base de datos que esten pendientes
    tasks = Task.objects.filter(user=request.user, dateCompleted__isnull=True)
    return render(request, 'tasks.html', {
        'tasks': tasks
    })


@login_required
def task_completed(request):
    # haremos la consulta de todas las tareas del usuario actual en la base de datos que esten completadas
    tasks = Task.objects.filter(
        user=request.user, dateCompleted__isnull=False).order_by('-dateCompleted')
    return render(request, 'tasks.html', {
        'tasks': tasks
    })


@login_required
def task_detail(request, task_id):
    if request.method == 'GET':
        task = get_object_or_404(Task, pk=task_id, user=request.user)
    # creamos esto para poder modificar la tarea
        form = TaskForm(instance=task)
        return render(request, 'task_detail.html', {
            'task': task,
            'form': form
        })
    else:
        try:
            # obteniendo la tarea para guardarla en la db
            # obteniendo la tarea que sean mis tareas
            task = get_object_or_404(Task, pk=task_id, user=request.user)
            # ahora cambiaremos lo que hay en la variable
            # tomamos todas las tareas y generamos un nuevo formualario
            form = TaskForm(request.POST, instance=task)
            form.save()
            return redirect('tasks')
        except ValueError:
            return render(request, 'task_detail.html', {
                'task': task,
                'form': form,
                'error': 'Error al actualizar la tarea'
            })


@login_required
def complete_task(request, task_id):
    # recibiremos la tarea
    task = get_object_or_404(Task, pk=task_id, user=request.user)
    if request.method == 'POST':
        task.dateCompleted = timezone.now()
        task.save()
        return redirect('tasks')


@login_required
def delete_task(request, task_id):
    # recibiremos la tarea
    task = get_object_or_404(Task, pk=task_id, user=request.user)
    if request.method == 'POST':
        task.delete()
        return redirect('tasks')


@login_required
def create_task(request):
    if request.method == 'GET':
        return render(request, 'create_task.html', {
            'form': TaskForm
        })
    else:
        # guardando la informacion desde el formulario
        try:
            form = TaskForm(request.POST)
            new_task = form.save(commit=False)
            new_task.user = request.user
            new_task.save()
            return redirect('tasks')
        # para cuando tenemos un error
        except ValueError:
            return render(request, 'create_task.html', {
                'form': TaskForm,
                'error': 'Please, proveeme con un dato válido'
            })


@login_required
def cerrar(request):
    logout(request)
    # redireccionando al cliente mientras quitamos la cookie de cesion
    return redirect('home')


def entrar(request):
    if request.method == 'GET':
        return render(request, 'signin.html', {
            'form': AuthenticationForm
        })
    else:
        user = authenticate(
            request, username=request.POST['username'], password=request.POST['password'])
        if user is None:  # si no encuentra al usuario
            return render(request, 'signin.html', {
                'form': AuthenticationForm,
                'error': 'Nombre de usuario o contraseña es incorrecto'
            })
        else:  # si encuentra al usuario
            login(request, user)  # guardo la cesion del usuario
            return redirect('tasks')  # le muestro la vista de la pagina task
