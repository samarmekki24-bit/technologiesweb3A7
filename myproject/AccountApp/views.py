from django import forms
from django.http import Http404, HttpResponse
from django.shortcuts import redirect, render
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView
from rest_framework import viewsets

from .models import Doctor, Patient, Specialty
from .serializers import DoctorSerializer, PatientSerializer, SpecialtySerializer


def home(request, name):
    return HttpResponse(f"hello {name}")


class ListDoctorView(ListView):
    model = Doctor
    template_name = "AccountApp/liste.html"
    context_object_name = "doctors"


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
    try:
        doctor = Doctor.objects.get(pk=id)
    except Doctor.DoesNotExist:
        raise Http404("Le docteur n'existe pas")
    liste_app = doctor.appointments.all()
    return render(
        request,
        "AccountApp/detail_doctor.html",
        {"doc": doctor, "liste": liste_app},
    )


class SpecialtyViewSet(viewsets.ModelViewSet):
    queryset = Specialty.objects.all()
    serializer_class = SpecialtySerializer


class DoctorViewSet(viewsets.ModelViewSet):
    queryset = Doctor.objects.all()
    serializer_class = DoctorSerializer


class PatientViewSet(viewsets.ModelViewSet):
    queryset = Patient.objects.all()
    serializer_class = PatientSerializer