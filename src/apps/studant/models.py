from server.db import models, BaseModel
from apps.core.models import Professor, Area, Curso



class Estudante(models.Model):
    ANOS = [(i, f"{i}.º ano") for i in range(1, 6)]

    professor = models.ForeignKey(Professor, on_delete=models.CASCADE, related_name="estudantes")
    curso     = models.ForeignKey(Curso, related_name="estudantes", on_delete=models.CASCADE)
    areas     = models.ManyToManyField(Area, related_name="estudantes")

    nome  = models.CharField(max_length=120)
    ano   = models.PositiveSmallIntegerField(choices=ANOS, default=3)
    sobre = models.TextField(max_length=400)
    foto  = models.ImageField(upload_to="estudantes/", blank=True)

    estagio    = models.BooleanField("Estágio", default=True)
    contrato   = models.BooleanField("Contrato", default=False)
    freelancer = models.BooleanField("Freelancer", default=False)
    visivel    = models.BooleanField("Visível ao público", default=True)

    def __str__(self):
        return self.nome

    @property
    def iniciais(self):
        p = self.nome.split()
        return (p[0][0] + (p[-1][0] if len(p) > 1 else "")).upper()

    @property
    def disponibilidade(self):
        return [r for r, ativo in (("Estágio", self.estagio), ("Contrato", self.contrato), ("Freelancer", self.freelancer)) if ativo]

class Menssagens(BaseModel):
    estudante = models.ForeignKey(Estudante, on_delete=models.PROTECT, related_name="mensagens")
    empresa   = ... 
