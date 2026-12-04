from apps.studant.models import Estudante
from apps.core.models import Professor, Area, Curso

from .schema import LpResume


def lp_data_service():

    resume = LpResume(
        estudantes=Estudante.objects.filter(is_active=True).count(),
        professores=Professor.objects.filter(is_active=True).count(),
    )

    return resume

def areas_list_service():
    return Area.objects.filter(is_active=True)

def professor_list_service():
    return Professor.objects.filter(is_active=True, publicado=True)

def curso_list_service():
    return Curso.objects.filter(is_active=True)

def estudaten_list_service():
    return Estudante.objects.filter(is_active=True, visivel=True)


def estudante_detalhe_service(id):
    data = []
    e = Estudante.objects.get(id=id)
    e.areas_lista = e.areas.all()
    if e.freelancer: data.append("Freelancer")
    if e.estagio: data.append("Estagio")
    if e.contrato: data.append("Contrado")

    e.areas_atuacao_lista = data
    return e



