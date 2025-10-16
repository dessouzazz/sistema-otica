from decimal import Decimal
from django.db import models
from django.utils import timezone

class Cliente(models.Model):
    nome = models.CharField(max_length=100)
    sobrenome = models.CharField(max_length=100)
    telefone = models.CharField(max_length=20)
    email = models.EmailField()
    data_nascimento = models.DateField()
    cpf = models.CharField(max_length=14, unique=True)
    cep = models.CharField(max_length=9)
    endereco = models.CharField(max_length=200)
    cidade = models.CharField(max_length=100)
    estado = models.CharField(max_length=2)

class OrdemServico(models.Model):

    STATUS_CHOICES = [
        ('Em Produção', 'Em Produção'),
        ('Pronta', 'Pronta'),
        ('Entregue', 'Entregue'),
    ]

    numero_os = models.CharField(max_length=50)
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    tipo_servico = models.CharField(max_length=50)
    data_prevista = models.DateField(null=False, blank=False)

    # Prescrição
    od_esferico = models.CharField(max_length=10, blank=True, null=True)
    od_cilindrico = models.CharField(max_length=10, blank=True, null=True)
    od_eixo = models.CharField(max_length=10, blank=True, null=True)
    od_adicao = models.CharField(max_length=10, blank=True, null=True)
    oe_esferico = models.CharField(max_length=10, blank=True, null=True)
    oe_cilindrico = models.CharField(max_length=10, blank=True, null=True)
    oe_eixo = models.CharField(max_length=10, blank=True, null=True)
    oe_adicao = models.CharField(max_length=10, blank=True, null=True)

    # Armação
    armacao_marca = models.CharField(max_length=50, blank=True, null=True)
    armacao_modelo = models.CharField(max_length=50, blank=True, null=True)
    armacao_valor = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    # Lente
    lente_marca = models.CharField(max_length=50, blank=True, null=True)
    lente_valor = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    # Pagamento
    forma_pagamento = models.CharField(max_length=20, blank=True, null=True)
    valor_total = models.FloatField(default=0)


    # Observações
    observacoes = models.TextField(blank=True, null=True)

    data_criacao = models.DateTimeField(default=timezone.now)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Em Produção'
    )

    def __str__(self):
        return f"OS {self.numero_os} - {self.cliente.nome}"
