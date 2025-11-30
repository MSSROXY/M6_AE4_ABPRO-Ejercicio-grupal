from django.urls import path
from . import views

urlpatterns = [
    path('registrar/', views.registrar_evento, name='registrar_evento'),
]
