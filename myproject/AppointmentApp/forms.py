from django import forms

from .models import Appointment


class AppointmentUpdateForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ["appointment_date", "status"]
        labels = {
            "appointment_date": "Date et heure du rendez-vous",
            "status": "Statut",
        }
        widgets = {
            "appointment_date": forms.DateTimeInput(
                attrs={"type": "datetime-local"},
                format="%Y-%m-%dT%H:%M",
            ),
        }