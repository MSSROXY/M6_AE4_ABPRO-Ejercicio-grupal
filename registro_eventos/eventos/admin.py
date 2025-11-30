from django.contrib import admin
from .models import Evento, Participante

class ParticipanteInline(admin.TabularInline):
    model = Participante
    extra = 1  # Número de filas extra en el admin

class EventoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'fecha', 'ubicacion')
    inlines = [ParticipanteInline]

admin.site.register(Evento, EventoAdmin)
