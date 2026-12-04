from django.shortcuts import render

from . import service as sc

def index_lp(request): 
    context = dict(
        data=sc.lp_data_service()
    )

    return render(request, "index.html", context)

def estudantes(request, id=None):

    if id:
        context = dict(
            e=sc.estudante_detalhe_service(id)
        )
        return render(request, "detalhe.estudate.html", context)

    context = dict(
        list_areas=sc.areas_list_service(),
        list_cursos=sc.curso_list_service(),
        list_estudantes=sc.estudaten_list_service(),
        list_professores=sc.professor_list_service(),
    )
    return render(request, "estudantes.html", context)



