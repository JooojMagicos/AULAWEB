from django.shortcuts import render, redirect
from .models import *
from forms import cursoForm


# Create your views here.

def cursos_views(request):
    cursos=Curso.objects.all()
    context={'cursos':cursos}
    return render(request,'cursos/cursos.html',context)


def aluno_view(request,id):
    aluno=Aluno.objects.get(id=id)
    context={'aluno':aluno}
    return render(request,'cursos/aluno.html',context)


def edita_curso(request, id):
    curso = Curso.object.get(id=id)
    form = cursoForm(request.POST or None)
    

    if request.POST:
        if form.is_valid():
            form.save()   
            return redirect("cursos")
    context = {'form': form, 'id':id}
    return render(request, "cursos/novo-curso.html",context) 

def novo_curso(request):
    form = cursoForm(request.POST or None)
    context = {'form': form}

    if request.POST:
        if form.is_valid():
            form.save()   
            return redirect("cursos")

    return render(request, "cursos/novo-curso.html",context) 

    