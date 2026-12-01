from django.urls import path

from .views import AddDoctorView, ListDoctorView, detailDoctor, home

urlpatterns = [
    path("home/<str:name>/", home, name="homePage"),
    path("doctors/", ListDoctorView.as_view(), name="listedoctors"),
    path("doctors/create/", AddDoctorView.as_view(), name="createdoctor"),
    path("doctors/<int:id>/", detailDoctor, name="detaildoctor"),
]