from django.urls import path
from . import views

urlpatterns = [
    path('', views.interface, name='home'),
    path('usuarios/', views.listar_usuarios, name='listar_usuarios'),
    path('usuarios/remover/<int:id>/', views.remover_usuarios, name='remover_usuarios'),
    path('usuarios/cadastrar/', views.cadastrar_usuario, name='cadastrar_usuario'),
    path('escala/', views.escala, name='escala'),
    path('usuarios/alterar-ativo/<int:id>/', views.alterar_ativo, name='alterar_ativo'),
    path('usuarios/editar/<int:id>/', views.editar_usuario, name='editar_usuario'),
    path('usuarios/editar/<int:id>/', views.editar_usuario, name='editar_usuario'),
    path('salvar_marcacao/', views.salvar_marcacao, name='salvar_marcacao'),
]