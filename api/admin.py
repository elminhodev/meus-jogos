from django.contrib import admin
from .models import Jogo


@admin.register(Jogo)
class JogoAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'plataforma', 'nota', 'zerado')
