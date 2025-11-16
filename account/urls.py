from django.urls import path

from . import views

urlpatterns = [
    path('api-registar/' , views.registar , name = 'registar'),
    
    path('api-login/' , views.login , name = 'login'),
        
    path('api-forget/' , views.forget_password, name = 'forget'),


]
