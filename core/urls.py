from django.urls import path
from . import views


urlpatterns = [
    path('', views.index, name='index'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('cadastrar-cliente/', views.cadastrar_cliente, name='cadastrar_cliente'),
    path('cadastrar-os/', views.cadastrar_os, name='cadastrar_os'),
    path('editar-os/<int:os_id>/', views.editar_os, name='editar_os'),
    path('todas-os/', views.todas_os, name='todas_os'),
    path('todos-clientes/', views.todos_clientes, name='todos_clientes'),

    #rotas de busca
    path('clientes/buscar/', views.buscar_clientes, name='buscar_clientes'), 
    path('os/buscar/', views.buscar_os, name='buscar_os'),

    # rota de exclusão de os 
    path('excluir-os/<int:os_id>/', views.excluir_os, name='excluir_os'),
    path("alterar-status/<int:os_id>/<str:novo_status>/", views.alterar_status, name="alterar_status"),

    #editar e excluir cliente
    path("clientes/editar/<int:cliente_id>/", views.editar_cliente, name="editar_cliente"),
    path("clientes/excluir/<int:cliente_id>/", views.excluir_cliente, name="excluir_cliente"),


]
