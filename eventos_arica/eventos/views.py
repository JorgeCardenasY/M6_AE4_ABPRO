from django.shortcuts import render , redirect
from .models import Eventos
from .forms import EventosForm


def index(request):
    eventos = Eventos.objects.all()
    return render(request, 'index.html', {'eventos': eventos})

def crear_evento(request):
    if request.method == 'POST':
        form = EventosForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_eventos')
    else:
        form = EventosForm()
    return render(request, 'crear_evento.html', {'form': form})

def editar_evento(request, evento_id):
    evento = Eventos.objects.get(id=evento_id)
    if request.method == 'POST':
        form = EventosForm(request.POST, instance=evento)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = EventosForm(instance=evento)
    return render(request, 'editar_evento.html', {'form': form})

def eliminar_evento(request, evento_id):
    evento = Eventos.objects.get(id=evento_id)
    if request.method == 'POST':
        evento.delete()
        return redirect('index')
    return render(request, 'eliminar_evento.html', {'evento': evento})

def lista_eventos(request):
    eventos = Eventos.objects.all()
    return render(request, 'lista_eventos.html', {'eventos': eventos})
