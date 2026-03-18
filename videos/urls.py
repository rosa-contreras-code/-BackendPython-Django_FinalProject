from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('login/', views.login, name='login'),
    path('logout/', views.logout, name='logout'),

    path('usuarios/', views.mostrar_usuarios, name='usuarios'),
    path('usuario/', views.registrar_usuario, name='usuario'),
    path('editUsuario/<str:id>', views.editUsuario, name="editUsuario"),
    path('deleteUsuario/<str:id>', views.deleteUsuario, name="deleteUsuario"),

    path('confirmarVideos/', views.confirmar_videos, name='confirmarVideos'),
    path("form-videos/", views.form_videos, name="form_videos"),
    path("guardar-videos/", views.guardar_videos, name="guardar_videos"),
    path('videos/', views.mostrar_videos, name='videos'),
    path('video/', views.subir_video, name='video'),
    path('editVideo/<int:id>', views.editVideo, name="editVideo"),
    path('deleteVideo/<int:id>', views.deleteVideo, name="deleteVideo"),
]