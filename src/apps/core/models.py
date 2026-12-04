from server.db import BaseModel, models
from django.contrib.auth.models import User

class Area(BaseModel):
    nome = models.CharField(max_length=60, unique=True)
    class Meta:
        ordering = ["-created"]

    def __str__(self):
        return self.nome

class Curso(BaseModel):
    nome = models.CharField(max_length=60, unique=True)

    class Meta:
        ordering = ["-created"]

    def __str__(self):
        return self.nome

class Professor(BaseModel):
    user        = models.OneToOneField(User, on_delete=models.CASCADE, related_name="professor", null=True, blank=True)
    nome        = models.CharField(max_length=120, unique=True, verbose_name="Nome do professor")
    titulo      = models.CharField("Título", max_length=120, help_text="Ex.: Engenheiro Civil, Estruturas Offshore")
    organizacao = models.CharField("Instituição / empresa", max_length=120, blank=True)
    registo     = models.CharField("N.º de registo profissional", max_length=40, blank=True, unique=True)
    sobre       = models.TextField(blank=True)
    foto        = models.ImageField(upload_to="professores/", blank=True)
    email       = models.EmailField("Email de contacto", unique=True)
    publicado   = models.BooleanField(default=True)

    class Meta:
        ordering = ["nome"]
        verbose_name_plural = "professores"

    def __str__(self):
        return self.nome


