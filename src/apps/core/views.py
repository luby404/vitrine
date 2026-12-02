from django.shortcuts import render


def index_lp(request): 
    context = dict()

    return render(request, "index.html", context)

def estudantes(request, id=None):

    if id:
        context = dict()
        return render(request, "detalhe.estudate.html", context)

    context = dict()
    return render(request, "estudantes.html", context)



