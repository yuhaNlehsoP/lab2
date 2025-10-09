from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('playlist/<int:playlist_id>/', views.playlist_detail, name='playlist_detail'),
    path('set-theme/<str:theme_name>/', views.set_theme, name='set_theme'),
    path('set-language/<str:lang_code>/', views.set_language, name='set_language'),
]