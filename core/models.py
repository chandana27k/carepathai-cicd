
from django.db import models
from django.conf import settings


class StaffProfile(models.Model):

    ROLE_CHOICES = [
        ('receptionist', 'Receptionist'),
        ('doctor', 'Doctor'),
        ('admin', 'Administrator'),
    ]

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES
    )

    department = models.CharField(
        max_length=100,
        blank=True
    )

    def __str__(self):
        return f"{self.user.username} - {self.role}"


class OPDVisit(models.Model):

    STATUS_CHOICES = [
        ('waiting', 'Waiting'),
        ('in_consultation', 'In Consultation'),
        ('completed', 'Completed'),
    ]

    patient = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='opd_visits'
    )

    symptom_summary = models.TextField(blank=True)

    suggested_department = models.CharField(
        max_length=100,
        blank=True
    )

    assigned_department = models.CharField(
        max_length=100,
        blank=True
    )

    assigned_doctor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='assigned_visits'
    )

    status = models.CharField(
        max_length=30,
        choices=STATUS_CHOICES,
        default='waiting'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Visit {self.id} - {self.patient.username}"


class ConsultationRecord(models.Model):

    visit = models.OneToOneField(
        OPDVisit,
        on_delete=models.CASCADE,
        related_name='consultation'
    )

    consultation_notes = models.TextField(blank=True)

    follow_up_instructions = models.TextField(blank=True)

    follow_up_date = models.DateField(
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Consultation for Visit {self.visit.id}"
