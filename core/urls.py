
from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),

    path('documents/', views.document_vault, name='document_vault'),

    path('medicines/', views.medicines_allergies, name='medicines_allergies'),

    path('post-visit/', views.post_visit_tracker, name='post_visit_tracker'),

    path('symptoms/', views.symptom_timeline, name='symptom_timeline'),

    path('visit-preparation/', views.visit_preparation, name='visit_preparation'),

    path('health/', views.health_check, name='health_check'),

    path('staff/', views.staff_dashboard, name='staff_dashboard'),

    path('staff-login/', views.staff_login, name='staff_login'),

    path('patient-register/', views.patient_register, name='patient_register'),

    path('patient-login/', views.patient_login, name='patient_login'),

    path('patient-logout/', views.patient_logout, name='patient_logout'),
]
