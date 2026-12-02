from django.urls import path

from . import views as v

urlpatterns = [
    path("", v.index_lp, name="index_lp"),
    path("estudantes/", v.estudantes, name="estudantes_lp"),
    path("estudantes/<id>", v.estudantes, name="estudante_lp"),


]