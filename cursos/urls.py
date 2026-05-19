urlpatterns=[
    path(
        "aluno-path/<int: id",
        views.aluno_view,
        name = "aluno"
    )
    path("novo-curso/",
         views.novo_curso,
          name="novo-curso")
    path("edita-curso/<id>", views.edita_curso, name="edita-curso")
]