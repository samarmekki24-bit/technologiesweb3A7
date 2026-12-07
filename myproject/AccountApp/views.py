from django import forms
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse, reverse_lazy
from django.views.decorators.http import require_POST
from django.views.generic import CreateView, DeleteView, ListView, UpdateView
from rest_framework import viewsets

from AppointmentApp.forms import AppointmentUpdateForm
from AppointmentApp.models import Appointment

from .models import Doctor, Patient, Specialty
from .serializers import DoctorSerializer, PatientSerializer, SpecialtySerializer


def home(request, name):
    return HttpResponse(f"hello {name}")


# ---------- Médecins ----------

class ListDoctorView(ListView):
    model = Doctor
    template_name = "AccountApp/liste.html"
    context_object_name = "doctors"
    ordering = ["username"]

    def get_queryset(self):
        return super().get_queryset().prefetch_related("specialties")


class AddDoctorView(CreateView):
    model = Doctor
    template_name = "AccountApp/form.html"
    fields = [
        "username",
        "password",
        "first_name",
        "last_name",
        "email",
        "license_number",
        "phone",
        "specialties",
    ]
    success_url = reverse_lazy("listedoctors")

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.fields["password"].widget = forms.PasswordInput()
        for field in form.fields.values():
            field.help_text = ""
        return form

    def form_valid(self, form):
        doctor = form.save(commit=False)
        doctor.set_password(form.cleaned_data["password"])
        doctor.save()
        form.save_m2m()
        return redirect(self.success_url)


def detailDoctor(request, id):
    doctor = get_object_or_404(Doctor, pk=id)
    rdvs = doctor.appointments.select_related("patient").order_by("appointment_date")
    patients = Patient.objects.filter(appointments__doctor=doctor).distinct()
    return render(
        request,
        "AccountApp/detail_doctor.html",
        {
            "doc": doctor,
            "specialties": doctor.specialties.all(),
            "rdvs": rdvs,
            "patients": patients,
        },
    )


# ---------- Patients et rendez-vous ----------

class ListPatient(ListView):
    model = Patient
    template_name = "AccountApp/liste_patients.html"
    context_object_name = "patients"
    ordering = ["last_name", "first_name"]


def MesRdv(request, patient_id):
    patient = get_object_or_404(Patient, pk=patient_id)
    rdvs = (
        Appointment.objects.filter(patient=patient)
        .select_related("doctor")
        .order_by("appointment_date")
    )
    return render(
        request,
        "AccountApp/mes_rdv.html",
        {"patient": patient, "rdvs": rdvs},
    )


class UpdateRdv(UpdateView):
    model = Appointment
    form_class = AppointmentUpdateForm
    template_name = "AccountApp/update_rdv.html"
    pk_url_kwarg = "rdv_id"
    context_object_name = "rdv"

    def get_queryset(self):
        return Appointment.objects.filter(status=Appointment.Status.PENDING)

    def get_success_url(self):
        return reverse("mes_rdv", args=[self.object.patient_id])


@require_POST
def annuler_rdv(request, patient_id, rdv_id):
    rdv = get_object_or_404(Appointment, pk=rdv_id, patient_id=patient_id)
    rdv.status = Appointment.Status.CANCELLED
    rdv.save(update_fields=["status", "updated_at"])
    return redirect("mes_rdv", patient_id=patient_id)


class DeleteRdv(DeleteView):
    model = Appointment
    template_name = "AccountApp/delete_rdv.html"
    pk_url_kwarg = "rdv_id"
    context_object_name = "rdv"
    success_url = reverse_lazy("liste_patients")


# ---------- API REST ----------

class SpecialtyViewSet(viewsets.ModelViewSet):
    queryset = Specialty.objects.all()
    serializer_class = SpecialtySerializer


class DoctorViewSet(viewsets.ModelViewSet):
    queryset = Doctor.objects.all()
    serializer_class = DoctorSerializer


class PatientViewSet(viewsets.ModelViewSet):
    queryset = Patient.objects.all()
    serializer_class = PatientSerializer