from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.db.models import Count

from AppointmentApp.models import Appointment

from .models import Doctor, Patient, Specialty, User

# Titres de l'interface d'administration
admin.site.site_header = "CabinetPlus - Administration"
admin.site.site_title = "CabinetPlus"
admin.site.index_title = "Gestion du cabinet médical"


class AppointmentStacked(admin.StackedInline):
    model = Appointment
    extra = 0
    fields = ('appointment_date', 'duration_minutes', 'status', 'patient', 'reason')
    verbose_name = "Rendez-vous"
    verbose_name_plural = "Rendez-vous du médecin"


class AppointmentPatientInline(admin.TabularInline):
    model = Appointment
    extra = 0
    fields = ('appointment_date', 'duration_minutes', 'status', 'doctor', 'reason')
    verbose_name = "Rendez-vous"
    verbose_name_plural = "Rendez-vous du patient"


@admin.register(User)
class UserAdminPers(UserAdmin):
    list_display = ('username', 'first_name', 'last_name', 'email', 'is_staff', 'is_active')
    list_filter = ('is_staff', 'is_superuser', 'is_active')
    search_fields = ('username', 'first_name', 'last_name', 'email')
    ordering = ('username',)
    list_per_page = 20

    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Informations utilisateur', {'fields': ('email', 'first_name', 'last_name')}),
    )


@admin.register(Specialty)
class SpecialtyAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)
    ordering = ('name',)
    list_per_page = 20


@admin.register(Doctor)
class DoctorAdmin(UserAdmin):
    list_display = (
        'username', 'nom_complet', 'email', 'license_number', 'phone',
        'afficher_specialites', 'nb_rendez_vous', 'is_active',
    )
    list_filter = ('specialties', 'is_active')
    search_fields = ('username', 'first_name', 'last_name', 'license_number', 'email')
    ordering = ('last_name', 'first_name')
    list_per_page = 20
    filter_horizontal = ('groups', 'user_permissions', 'specialties')
    inlines = [AppointmentStacked]

    fieldsets = UserAdmin.fieldsets + (
        ('Informations médecin', {'fields': ('license_number', 'phone', 'specialties')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Informations médecin', {
            'fields': ('first_name', 'last_name', 'email', 'license_number', 'phone', 'specialties'),
        }),
    )

    def get_queryset(self, request):
        queryset = super().get_queryset(request)
        return queryset.annotate(nb_rdv=Count('appointments', distinct=True))

    def get_readonly_fields(self, request, obj=None):
        readonly = super().get_readonly_fields(request, obj)
        if obj:
            return (*readonly, 'license_number')
        return readonly

    @admin.display(description="Nom complet", ordering='last_name')
    def nom_complet(self, obj):
        return f"{obj.first_name} {obj.last_name}".strip() or "-"

    @admin.display(description="Spécialités")
    def afficher_specialites(self, obj):
        return ", ".join(s.name for s in obj.specialties.all()) or "-"

    @admin.display(description="Rendez-vous", ordering='nb_rdv')
    def nb_rendez_vous(self, obj):
        return obj.nb_rdv


@admin.register(Patient)
class PatientAdmin(UserAdmin):
    list_display = (
        'username', 'nom_complet', 'email', 'national_id', 'phone',
        'birth_date', 'is_active',
    )
    list_filter = ('is_active', 'birth_date')
    search_fields = ('username', 'first_name', 'last_name', 'national_id', 'email')
    ordering = ('last_name', 'first_name')
    list_per_page = 20
    inlines = [AppointmentPatientInline]

    fieldsets = UserAdmin.fieldsets + (
        ('Informations patient', {'fields': ('national_id', 'phone', 'birth_date')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Informations patient', {
            'fields': ('first_name', 'last_name', 'email', 'national_id', 'phone', 'birth_date'),
        }),
    )

    def get_readonly_fields(self, request, obj=None):
        readonly = super().get_readonly_fields(request, obj)
        if obj:
            return (*readonly, 'national_id')
        return readonly

    @admin.display(description="Nom complet", ordering='last_name')
    def nom_complet(self, obj):
        return f"{obj.first_name} {obj.last_name}".strip() or "-"