from django.db import models

class Usuarios(models.Model):
    id_usuario = models.AutoField(primary_key=True)
    nome = models.CharField(max_length=255)
    email = models.EmailField(max_length=255, unique=True)
    turno = models.CharField(max_length=100)
    horario = models.CharField(max_length=100, null=True, blank=True)
    ativo = models.BooleanField(default=True)

    # Campo padrão com escolhas
    PADRAO_CHOICES = [
        ('diurna_sabado', 'Diurna - Sábado'),
        ('diurna_domingo', 'Diurna - Domingo'),
        ('noturno_sabado', 'Noturno - Sábado'),
        ('noturno_domingo', 'Noturno - Domingo'),
    ]
    padrao = models.CharField(
        max_length=20,
        choices=PADRAO_CHOICES,
        null=True,
        blank=True
    )

    def __str__(self):
        return self.nome


class EscalaMarcacao(models.Model):
    usuario = models.ForeignKey(Usuarios, on_delete=models.CASCADE)
    data = models.DateField()
    status = models.CharField(
        max_length=1,
        choices=[
            ('T', 'Trabalho'),
            ('F', 'Folga')
        ]
    )

    class Meta:
        unique_together = ('usuario', 'data')
        ordering = ['data']  # opcional, útil para listar datas em ordem

    def __str__(self):
        return f'{self.usuario.nome} - {self.data} : {self.status}'
