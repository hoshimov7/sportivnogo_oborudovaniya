from django.urls import path
from . import views


urlpatterns = [
    path('sklad/', views.sklad, name='warehouse'),
    path('upload/', views.upload_file, name='upload_file')
]