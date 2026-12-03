
from django.contrib import admin
from django.utils import timezone
from .models import Appointment


class DateAppointmentFilter(admin.SimpleListFilter):

    title = 'Date de rendez-vous'
    parameter_name = 'appointment_period'

    def lookups(self, request, model_admin):
        return (
            ('today', 'Today'),
            ('upcoming', 'Upcoming'),
            ('past', 'Past'),
        )

    def queryset(self, request, queryset):
        today = timezone.localdate()

        if self.value() == 'today':
            return queryset.filter(appointment_date__date=today)

        elif self.value() == 'upcoming':
            return queryset.filter(appointment_date__date__gt=today)

        elif self.value() == 'past':
            return queryset.filter(appointment_date__date__lt=today)

        return queryset


@admin.action(description='Confirmer')
def confirmed_appointment(modeladmin, request, queryset):
    queryset.update(status='CONFIRMED')


@admin.register(Appointment)
class AppointmentAdminPerso(admin.ModelAdmin):

    list_display = (
        'id',
        'reason',
        'status',
        'duration_minutes',
        'appointment_date',
        'doctor',
        'patient',
    )

    list_filter = (
        'status',
        'appointment_date',
        DateAppointmentFilter,
    )

    list_editable = ('status',)

    search_fields = ('duration_minutes', 'doctor__username',)

    list_per_page = 2

    ordering = ('appointment_date',)

    actions = [confirmed_appointment]
