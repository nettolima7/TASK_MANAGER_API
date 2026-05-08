from django.db import models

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