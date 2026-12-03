from django.contrib import admin

# Register your models here.

from django.contrib import admin
from .models import Specialty, User, Doctor, Patient

admin.site.register(User)
admin.site.register(Specialty)


@admin.register(Doctor)
class DoctorAdminPerso(admin.ModelAdmin):

    list_display = (
        'id',
        'username',
        'last_name',
        'first_name',
        'license_number',
        'phone',
    )

    list_filter = ('specialties',)

    list_editable = ('phone',)

    search_fields = (
        'username',
        'last_name',
        'first_name',
        'license_number',
    )

    list_per_page = 2

    ordering = ('last_name',) 
    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_password(obj.password)
        super().save_model(request, obj, form, change)

@admin.register(Patient)
class PatientAdminPerso(admin.ModelAdmin):

    list_display = (
        'id',
        'username',
        'last_name',
        'first_name',
        'national_id',
        'phone',
        'birth_date',
    )

    list_filter = ('birth_date',)

    list_editable = ('phone',)

    search_fields = (
        'username',
        'last_name',
        'first_name',
        'national_id',
    )

    list_per_page = 2

    ordering = ('last_name',)

