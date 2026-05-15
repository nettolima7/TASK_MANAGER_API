from django.db import models

<<<<<<< HEAD
class Task(models.Model):
    PRIORITY_CHOICES = [
        ('LOW', 'Baixa'),
        ('MED', 'Média'),
        ('HIGH', 'Alta'),
]
    title = models.CharField(max_length=120)
    description = models.TextField(blank=True)
    priority = models.CharField(max_length=4, choices=PRIORITY_CHOICES, default='MED')
    is_done = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
def __str__(self):
    return self.title
=======
# Create your models here.

class Task(models.Model):
    # 1. Defina as opções primeiro
PRIORITY_CHOICES = [
    ('HIGH', 'High'),
    ('MED', 'Medium'),
    ('LOW', 'Low'),
]

class Task(models.Model):
    title = models.CharField(max_length=120)
    # 2. Agora o Django vai encontrar a variável 'PRIORITY_CHOICES'
    priority = models.CharField(
        max_length=4, 
        choices=PRIORITY_CHOICES, 
        default='MED'
    )

    def __str__(self):
        return self.title
>>>>>>> 227726422db64827bcd7b6bceaf2aa956f25326a
