from django.urls import path

from . import views

urlpatterns = [
    path("home/<str:name>/", views.home, name="home"),
    path("doctors/", views.doctor_list, name="doctor_list"),
]