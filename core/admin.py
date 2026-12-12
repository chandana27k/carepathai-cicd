from django.contrib import admin
from .models import StaffProfile, OPDVisit, ConsultationRecord


@admin.register(StaffProfile)
class StaffProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'role', 'department')
    list_filter = ('role', 'department')
    search_fields = ('user__username',)


@admin.register(OPDVisit)
class OPDVisitAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'patient',
        'suggested_department',
        'assigned_department',
        'status',
        'created_at'
    )
    list_filter = ('status', 'assigned_department')
    search_fields = ('patient__username', 'symptom_summary')


@admin.register(ConsultationRecord)
class ConsultationRecordAdmin(admin.ModelAdmin):
    list_display = ('visit', 'follow_up_date', 'created_at')