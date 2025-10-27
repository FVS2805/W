from django.urls import path
from . import views
from contact import views


urlpatterns = [
    path('', views.contact, name='contact')
]
