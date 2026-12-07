from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path

from .views import (
    AddDoctorView,
    DeleteRdv,
    ListDoctorView,
    ListPatient,
    MesRdv,
    UpdateRdv,
    annuler_rdv,
    detailDoctor,
    home,
)

urlpatterns = [
    path("home/<str:name>/", home, name="homePage"),

    # Médecins
    path("doctors/", ListDoctorView.as_view(), name="listedoctors"),
    path("doctors/create/", AddDoctorView.as_view(), name="createdoctor"),
    path("doctors/<int:id>/", detailDoctor, name="detaildoctor"),

    # Patients et rendez-vous
    path("patients/", ListPatient.as_view(), name="liste_patients"),
    path("patients/<int:patient_id>/rdv/", MesRdv, name="mes_rdv"),
    path("patients/<int:patient_id>/rdv/<int:rdv_id>/annuler/", annuler_rdv, name="annuler_rdv"),
    path("rdv/<int:rdv_id>/modifier/", UpdateRdv.as_view(), name="update_rdv"),
    path("rdv/<int:rdv_id>/supprimer/", DeleteRdv.as_view(), name="delete_rdv"),

    # Authentification
    path("login/", LoginView.as_view(template_name="registration/login.html"), name="login"),
    path("logout/", LogoutView.as_view(), name="logout"),
]