from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [

    path('', views.portfolio_views, name='portfolio_views'),
    path('contact/', views.contact, name='contact'),

]
