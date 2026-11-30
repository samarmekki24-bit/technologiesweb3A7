from django.http import HttpResponse
from django.shortcuts import render
from rest_framework import viewsets

from .models import Doctor, Patient, Specialty
from .serializers import DoctorSerializer, PatientSerializer, SpecialtySerializer


def home(request, name):
    return HttpResponse(f"hello {name}")


def doctor_list(request):
    doctors = Doctor.objects.all()
    return render(request, "AccountApp/liste.html", {"doctors": doctors})


class SpecialtyViewSet(viewsets.ModelViewSet):
    queryset = Specialty.objects.all()
    serializer_class = SpecialtySerializer


class DoctorViewSet(viewsets.ModelViewSet):
    queryset = Doctor.objects.all()
    serializer_class = DoctorSerializer


class PatientViewSet(viewsets.ModelViewSet):
    queryset = Patient.objects.all()
    serializer_class = PatientSerializer