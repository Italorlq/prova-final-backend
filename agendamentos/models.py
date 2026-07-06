# Autor: Italo Silva Coutinho
from django.db import models
from servicos.models import Servico

class Agendamento(models.Model):
    STATUS_CHOICES = [
        ('pendente', 'Pendente'),
        ('concluido', 'Concluído'),
        ('cancelado', 'Cancelado'),
    ]

    nome_cliente = models.CharField(max_length=100)
    placa_veiculo = models.CharField(max_length=10)
    servico = models.ForeignKey(Servico, on_delete=models.CASCADE, related_name='agendamentos')
    data_hora = models.DateTimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pendente')

    def __str__(self):
        return f"{self.nome_cliente} - {self.placa_veiculo}"