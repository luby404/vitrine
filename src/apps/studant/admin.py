from django.contrib import admin

from .models import Estudante, Professor


@admin.register(Estudante)
class EstudanteAdmin(admin.ModelAdmin):
    list_display = [
        "nome", "ano", "curso", "estagio", "contrato",
        "freelancer", "visivel", 
    ]

    list_editable = ["estagio", "contrato",
        "freelancer", "visivel"]

    list_filter = [
        "curso", "professor__nome", "areas"
    ]


