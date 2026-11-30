from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from AppointmentApp.models import Appointment

from .models import Doctor, Patient, Specialty, User


class AppointmentStacked(admin.StackedInline):
    model = Appointment
    extra = 0
    fields = ('appointment_date', 'duration_minutes', 'status', 'patient', 'reason')


@admin.register(User)
class UserAdminPers(UserAdmin):
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Informations utilisateur', {'fields': ('email', 'first_name', 'last_name')}),
    )


@admin.register(Specialty)
class SpecialtyAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)


@admin.register(Doctor)
class DoctorAdmin(UserAdmin):
    list_display = ('username', 'first_name', 'last_name', 'license_number', 'phone')
    search_fields = ('username', 'first_name', 'last_name', 'license_number')
    filter_horizontal = ('groups', 'user_permissions', 'specialties')
    inlines = [AppointmentStacked]

    fieldsets = UserAdmin.fieldsets + (
        ('Informations médecin', {'fields': ('license_number', 'phone', 'specialties')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Informations médecin', {'fields': ('license_number', 'phone', 'specialties')}),
    )

    def get_readonly_fields(self, request, obj=None):
        readonly = super().get_readonly_fields(request, obj)
        if obj:
            return (*readonly, 'license_number')
        return readonly


@admin.register(Patient)
class PatientAdmin(UserAdmin):
    list_display = ('username', 'first_name', 'last_name', 'national_id', 'phone', 'birth_date')
    search_fields = ('username', 'first_name', 'last_name', 'national_id')

    fieldsets = UserAdmin.fieldsets + (
        ('Informations patient', {'fields': ('national_id', 'phone', 'birth_date')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Informations patient', {'fields': ('national_id', 'phone', 'birth_date')}),
    )

    def get_readonly_fields(self, request, obj=None):
        readonly = super().get_readonly_fields(request, obj)
        if obj:
            return (*readonly, 'national_id')
        return readonly
        
        class ListDoctorView(listView):
            model = Doctor
            template_name = 'AccountApp/liste.html'
            context_object_name = 'doctors'
            