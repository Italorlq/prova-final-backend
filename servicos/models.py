# Autor: Italo Silva Coutinho
from django.db import models

class Servico(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField()
    preco = models.DecimalField(max_digits=8, decimal_places=2)
    tempo_estimado_minutos = models.IntegerField()

    def __str__(self):
        return self.nome