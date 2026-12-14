from django.urls import path
from . import views


urlpatterns = [
    path('sklad/', views.sklad, name='sklad')
]