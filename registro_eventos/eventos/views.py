from django.shortcuts import render, redirect
from .forms import EventoForm, ParticipanteForm
from django.forms import formset_factory

def home(request):
    return render(request, 'eventos/home.html')


def registrar_evento(request):
    ParticipanteFormSet = formset_factory(ParticipanteForm, extra=1)
    
    if request.method == 'POST':
        evento_form = EventoForm(request.POST)
        formset = ParticipanteFormSet(request.POST)

        if evento_form.is_valid() and formset.is_valid():
            evento = evento_form.save()
            for participante_form in formset:
                if participante_form.cleaned_data:
                    participante = participante_form.save(commit=False)
                    participante.evento = evento
                    participante.save()
            return render(request, 'eventos/confirmacion.html', {'evento': evento})
    else:
        evento_form = EventoForm()
        formset = ParticipanteFormSet()
    
    return render(request, 'eventos/registrar_evento.html', {
        'evento_form': evento_form,
        'formset': formset
    })
