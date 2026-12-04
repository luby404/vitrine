from django.contrib import admin

from .models import Area, Curso, Professor


@admin.register(Area)
class AreaAdmin(admin.ModelAdmin):
    list_display  = ["nome", "created"]
    search_fields = ["nome"] 


@admin.register(Curso)
class CursoAdmin(admin.ModelAdmin):
    list_display  = ["nome", "created"]
    search_fields = ["nome"]

    
@admin.register(Professor)
class ProfessorAdmin(admin.ModelAdmin):
    list_display  = ["nome", "organizacao", "registo", "publicado", "created"]
    search_fields = ["nome", "organizacao", "registro", "publicado"]
    list_editable = ["publicado"]



