from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Count, Q
from django.utils import timezone
from .models import Evento, Usuario, RegistroEvento
from .forms import EventoForm, RegistroEventoForm, UsuarioForm

def lista_eventos(request):
    ahora = timezone.now()
    busqueda = request.GET.get('q', '')

    if busqueda:
        eventos = Evento.objects.filter(
            Q(titulo__icontains=busqueda) | Q(ubicacion__icontains=busqueda)
        ).annotate(num_inscritos=Count('registros'))
    else:
        eventos = Evento.objects.annotate(num_inscritos=Count('registros')).order_by('fecha')

    eventos_este_mes = Evento.objects.filter(fecha__year=ahora.year, fecha__month=ahora.month).count()
    usuarios_activos = Usuario.objects.annotate(
        total_participaciones=Count('registros'),
        total_organizados=Count('eventos_organizados')
    ).order_by('-total_participaciones')

    return render(request, 'eventos/lista_eventos.html', {
        'eventos': eventos,
        'eventos_este_mes': eventos_este_mes,
        'usuarios_activos': usuarios_activos,
        'busqueda': busqueda,
    })

def detalle_evento(request, pk):
    evento = get_object_or_404(Evento, pk=pk)
    registros = RegistroEvento.objects.filter(evento=evento)
    return render(request, 'eventos/detalle_evento.html', {
        'evento': evento,
        'registros': registros,
        'total_registrados': registros.count()
    })

def crear_evento(request):
    form = EventoForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('lista_eventos')
    return render(request, 'eventos/formulario.html', {'form': form, 'titulo': 'Crear Nuevo Evento'})

def editar_evento(request, pk):
    evento = get_object_or_404(Evento, pk=pk)
    form = EventoForm(request.POST or None, instance=evento)
    if form.is_valid():
        form.save()
        return redirect('lista_eventos')
    return render(request, 'eventos/formulario.html', {'form': form, 'titulo': 'Editar Evento'})

def eliminar_evento(request, pk):
    evento = get_object_or_404(Evento, pk=pk)
    if request.method == 'POST':
        evento.delete()
        return redirect('lista_eventos')
    return render(request, 'eventos/confirmar_eliminar.html', {'objeto': evento})

def registrar_en_evento(request):
    form = RegistroEventoForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('lista_eventos')
    return render(request, 'eventos/formulario.html', {'form': form, 'titulo': 'Registrar Usuario en Evento'})

def eliminar_registro(request, pk):
    registro = get_object_or_404(RegistroEvento, pk=pk)
    evento_id = registro.evento.pk
    registro.delete()
    return redirect('detalle_evento', pk=evento_id)

def crear_usuario(request):
    form = UsuarioForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('lista_eventos')
    return render(request, 'eventos/formulario.html', {'form': form, 'titulo': 'Nuevo Usuario'})