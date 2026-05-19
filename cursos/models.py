from django.db import models

# Create your models here.
class Professor(models.Model):
    nome=models.CharField(255)

    def __srt__(self):
        return self.nome

class Aluno(models.Model):
    nome=models.CharField(255)
    numero=models.IntegerField()
    fotografia=models.ImageField()

    def __srt__(self):
        return self.nome


class Curso(models.Model):
    nome=models.CharField(255)
    professor=models.ForeinKey(Professor,on_delete=models.CASCADE,related_name='cursos')
    alunos=models.ManyToManyField(Aluno,related_name='cursos')

    def __srt__(self):
        return self.nome
