from django.urls import path
from . import views
urlpatterns = [
    path('', views.home, name='home' ),
    path('about/', views.about, name='about'),
    path('services/', views.services, name='services'),
    path('mywork/', views.mywork, name='mywork'),
    path('myproject/<id>/', views.myproject, name='myproject'),
    path('contact/', views.contact, name='contact'),
    path('switch/', views.change_theme, name='change'),

]
