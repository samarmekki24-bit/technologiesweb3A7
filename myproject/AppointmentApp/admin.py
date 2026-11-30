import datetime

from django.contrib import admin
from django.utils import timezone

from .models import Appointment


class DateAppointmentFilter(admin.SimpleListFilter):
    title = 'Date de rendez-vous'
    parameter_name = 'filtre_date'

    def lookups(self, request, model_admin):
        return (
            ('today', "Aujourd'hui"),
            ('upcoming', 'À venir'),
            ('week', 'Cette semaine'),
        )

    def queryset(self, request, queryset):
        today = timezone.localdate()
        if self.value() == 'today':
            return queryset.filter(appointment_date__date=today)
        if self.value() == 'upcoming':
            return queryset.filter(appointment_date__gt=timezone.now())
        if self.value() == 'week':
            start_of_week = today - datetime.timedelta(days=today.weekday())
            end_of_week = start_of_week + datetime.timedelta(days=6)
            return queryset.filter(
                appointment_date__date__range=(start_of_week, end_of_week)
            )
        return queryset


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('appointment_date', 'doctor', 'patient', 'status', 'duration_minutes')
    list_filter = ('status', 'doctor', DateAppointmentFilter)
    search_fields = ('doctor__last_name', 'patient__last_name', 'reason')
    date_hierarchy = 'appointment_date'
    list_per_page = 2
    ordering = ('appointment_date',)
    readonly_fields = ('created_at', 'updated_at')

    fieldsets = (
        ('Description / Ordonnance', {
            'fields': ('reason', 'status', 'prescription'),
        }),
        ('Date / Durée', {
            'fields': (('appointment_date', 'duration_minutes'),),
        }),
        ('Patient / Docteurs', {
            'fields': ('doctor', 'patient'),
        }),
        ('Planification', {
            'fields': ('created_at', 'updated_at'),
        }),
    )